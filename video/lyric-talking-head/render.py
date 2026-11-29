#!/usr/bin/env python3
"""Lyric talking-head renderer.

Turns a landscape (16:9) recording of someone singing into a vertical 9:16
lyric video (TikTok / Reels / Shorts):

* face-tracked virtual camera (wide / punch-in on a chosen person)
* warm cinematic grade, bloom and vignette
* karaoke subtitles with a word-by-word wipe and a next-line preview
* lyric-driven effects: kinetic keywords, light rays, sparkle bursts,
  floating pearls, hearts, mountain line art, waves, embers, light leaks

Everything specific to one video (lyrics, timings, shots, effects, titles)
lives in a JSON config so this script holds no personal data.

Usage:
    python3 render.py config.json out.mp4 [--start S] [--end E] [--crf 25]

Needs: ffmpeg, numpy, opencv-python-headless, Pillow (with raqm for Arabic).
Face tracks come from faces.py (OpenCV YuNet).
"""
import argparse
import json
import math
import os
import subprocess

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H, FPS = 1080, 1920, 30
CY0, CW, CH = 250, 1080, 1320          # video card: full width, y 250..1570
SW, SH = 1920, 1080                    # source size
BASE_CROP_W = SH * CW / CH             # crop width at zoom 1 (full source height)


# ---------------------------------------------------------------- helpers
def clamp(x, a=0.0, b=1.0):
    return a if x < a else b if x > b else x


def smooth(x):
    x = clamp(x)
    return x * x * (3 - 2 * x)


def ease_out_cubic(x):
    x = clamp(x)
    return 1 - (1 - x) ** 3


def ease_out_back(x, s=1.7):
    x = clamp(x) - 1
    return 1 + x * x * ((s + 1) * x + s)


def envelope(t, t0, t1, fi=0.4, fo=0.5):
    if t < t0 or t > t1:
        return 0.0
    a = smooth((t - t0) / fi) if fi > 0 else 1.0
    b = smooth((t1 - t) / fo) if fo > 0 else 1.0
    return min(a, b)


def blit(dst, spr, x, y, alpha=1.0, add=False):
    """Composite a BGRA uint8 sprite onto a BGR uint8 image (in place)."""
    if alpha <= 0.004:
        return
    h, w = spr.shape[:2]
    x, y = int(round(x)), int(round(y))
    x0, y0 = max(x, 0), max(y, 0)
    x1, y1 = min(x + w, dst.shape[1]), min(y + h, dst.shape[0])
    if x1 <= x0 or y1 <= y0:
        return
    s = spr[y0 - y:y1 - y, x0 - x:x1 - x]
    d = dst[y0:y1, x0:x1]
    a = s[..., 3:4].astype(np.float32) * (alpha / 255.0)
    if add:
        d[:] = np.clip(d + s[..., :3] * a, 0, 255).astype(np.uint8)
    else:
        d[:] = (d * (1 - a) + s[..., :3] * a).astype(np.uint8)


def pil_to_bgra(im):
    a = np.asarray(im.convert("RGBA"))
    return np.ascontiguousarray(a[..., [2, 1, 0, 3]])


def hexrgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


class Fonts:
    def __init__(self, cfg):
        self.paths = cfg["fonts"]
        self.cache = {}

    def get(self, name, size, var=None):
        key = (name, size, var)
        if key not in self.cache:
            f = ImageFont.truetype(self.paths[name], size)
            if var:
                names = [n.decode() if isinstance(n, bytes) else n for n in f.get_variation_names()]
                for cand in (var, var + " Italic"):
                    if cand in names:
                        f.set_variation_by_name(cand)
                        break
            self.cache[key] = f
        return self.cache[key]


def text_sprite(text, font, fill="#FFFFFF", grad=None, glow=None, glow_r=14, glow_a=0.85,
                shadow_a=0.6, shadow_r=12, pad=48, spacing=0, align="center"):
    """Render text (single or multi line) into a BGRA sprite with shadow and glow."""
    lines = text.split("\n")
    asc, desc = font.getmetrics()
    lh = asc + desc + spacing
    widths = [font.getlength(l) for l in lines]
    tw = int(max(widths)) + 2
    th = lh * len(lines)
    size = (tw + 2 * pad, th + 2 * pad)
    mask = Image.new("L", size, 0)
    d = ImageDraw.Draw(mask)
    for i, l in enumerate(lines):
        if align == "center":
            x = pad + (tw - widths[i]) / 2
        else:
            x = pad
        d.text((x, pad + i * lh), l, font=font, fill=255)
    out = Image.new("RGBA", size, (0, 0, 0, 0))
    if shadow_a > 0:
        sh = mask.filter(ImageFilter.GaussianBlur(shadow_r)).point(lambda v: int(v * shadow_a))
        out.paste(Image.new("RGBA", size, (0, 0, 0, 255)), (0, 0), sh)
    if glow:
        gl = mask.filter(ImageFilter.GaussianBlur(glow_r)).point(lambda v: min(255, int(v * glow_a * 1.6)))
        layer = Image.new("RGBA", size, hexrgb(glow) + (0,))
        layer.putalpha(gl)
        out = Image.alpha_composite(out, layer)
    if grad:
        top, bot = np.array(hexrgb(grad[0]), np.float32), np.array(hexrgb(grad[1]), np.float32)
        ramp = np.linspace(0, 1, size[1], dtype=np.float32)[:, None, None]
        g = (top * (1 - ramp) + bot * ramp).astype(np.uint8)
        g = np.repeat(g, size[0], axis=1)
        fill_img = Image.fromarray(g, "RGB").convert("RGBA")
    else:
        fill_img = Image.new("RGBA", size, hexrgb(fill) + (255,))
    fill_img.putalpha(mask)
    out = Image.alpha_composite(out, fill_img)
    return pil_to_bgra(out), pad, (tw, th)


# ---------------------------------------------------------------- sprites
def pearl_sprite(r):
    s = int(r * 4)
    yy, xx = np.mgrid[0:s, 0:s].astype(np.float32)
    c = s / 2
    d = np.sqrt((xx - c) ** 2 + (yy - c) ** 2) / r
    hl = np.sqrt((xx - c + 0.35 * r) ** 2 + (yy - c + 0.38 * r) ** 2) / r
    core = np.clip((1.0 - d) * r * 0.9, 0, 1)                      # anti-aliased disc
    shade = 0.78 + 0.22 * np.clip(1 - d, 0, 1) ** 0.5
    spec = np.exp(-(hl / 0.28) ** 2)
    base = np.array([226, 236, 248], np.float32)                  # BGR cream
    col = base[None, None] * shade[..., None]
    col = col * (1 - spec[..., None]) + 255 * spec[..., None]
    col[..., 0] += 10 * (1 - d.clip(0, 1))                         # pearly blue-pink sheen
    col[..., 2] += 8 * d.clip(0, 1)
    glow = np.exp(-np.clip(d - 1, 0, None) * 2.2) * 0.35 * (d > 1)
    a = np.clip(core + glow, 0, 1)
    out = np.dstack([np.clip(col, 0, 255), a * 255]).astype(np.uint8)
    return out


def glow_dot(r, bgr):
    s = int(r * 6)
    yy, xx = np.mgrid[0:s, 0:s].astype(np.float32)
    c = s / 2
    d = np.sqrt((xx - c) ** 2 + (yy - c) ** 2) / r
    a = np.exp(-d * d * 0.9) + 0.25 * np.exp(-d * 0.9)
    a = np.clip(a, 0, 1)
    col = np.ones((s, s, 3), np.float32) * np.array(bgr, np.float32)
    col = col * (1 - np.exp(-d * d * 3)[..., None]) + 255 * np.exp(-d * d * 3)[..., None]
    return np.dstack([col, a * 255]).astype(np.uint8)


def sparkle_sprite(s, bgr=(170, 225, 255)):
    yy, xx = np.mgrid[0:s, 0:s].astype(np.float32)
    c = s / 2
    dx, dy = (xx - c) / (s / 2), (yy - c) / (s / 2)
    star = np.exp(-(dx / 0.05) ** 2) * np.exp(-(dy / 0.9) ** 2) + np.exp(-(dy / 0.05) ** 2) * np.exp(-(dx / 0.9) ** 2)
    core = np.exp(-(dx * dx + dy * dy) / 0.02)
    a = np.clip(star * 0.9 + core, 0, 1)
    col = np.ones((s, s, 3), np.float32) * np.array(bgr, np.float32)
    col = col * (1 - core[..., None]) + 255 * core[..., None]
    return np.dstack([col, a * 255]).astype(np.uint8)


def heart_sprite(s, rgb=(255, 150, 170)):
    im = Image.new("RGBA", (s * 2, s * 2), (0, 0, 0, 0))
    t = np.linspace(0, 2 * math.pi, 200)
    x = 16 * np.sin(t) ** 3
    y = -(13 * np.cos(t) - 5 * np.cos(2 * t) - 2 * np.cos(3 * t) - np.cos(4 * t))
    pts = [(s + xi * s / 40, s + yi * s / 40) for xi, yi in zip(x, y)]
    m = Image.new("L", im.size, 0)
    ImageDraw.Draw(m).polygon(pts, fill=255)
    glow = m.filter(ImageFilter.GaussianBlur(s / 6))
    layer = Image.new("RGBA", im.size, (255, 200, 120, 0))
    layer.putalpha(glow.point(lambda v: int(v * 0.7)))
    im = Image.alpha_composite(im, layer)
    body = Image.new("RGBA", im.size, rgb + (0,))
    body.putalpha(m)
    im = Image.alpha_composite(im, body)
    return pil_to_bgra(im)


# ---------------------------------------------------------------- faces / camera
def load_tracks(path, times):
    data = json.load(open(path))
    ts = np.array([e["t"] for e in data])
    left = np.full((len(data), 3), np.nan)
    right = np.full((len(data), 3), np.nan)
    for i, e in enumerate(data):
        fs = [f for f in e["f"] if f[2] < 340 and f[1] < 560 and f[4] >= 0.75]
        fs = sorted([(f[0] + f[2] / 2, f[1] + f[3] / 2, f[3]) for f in fs])
        if len(fs) >= 2:
            left[i], right[i] = fs[0], fs[-1]
        elif len(fs) == 1:
            pd = left[:i][~np.isnan(left[:i, 0])]
            ph = right[:i][~np.isnan(right[:i, 0])]
            ld = pd[-1, 0] if len(pd) else 650
            lh = ph[-1, 0] if len(ph) else 1050
            (left if abs(fs[0][0] - ld) < abs(fs[0][0] - lh) else right)[i] = fs[0]

    def resample(a):
        out = np.zeros((len(times), 3))
        for k in range(3):
            ok = ~np.isnan(a[:, k])
            out[:, k] = np.interp(times, ts[ok], a[ok, k])
        sig = 0.35 * FPS
        half = int(3 * sig)
        ker = np.exp(-0.5 * (np.arange(-half, half + 1) / sig) ** 2)
        ker /= ker.sum()
        pad = len(ker) // 2
        for k in range(3):
            p = np.pad(out[:, k], pad, mode="edge")
            out[:, k] = np.convolve(p, ker, mode="valid")
        return out

    return {"left": resample(left), "right": resample(right)}


def build_camera(cfg, times, tracks):
    shots = sorted(cfg["shots"], key=lambda s: s["t"])
    n = len(times)
    tgt = np.zeros((n, 3))
    for i, t in enumerate(times):
        sh = shots[0]
        for s in shots:
            if s["t"] <= t:
                sh = s
        z = sh.get("z", 1.0)
        ch = SH / z
        if sh["mode"] == "both":
            cx = (tracks["left"][i, 0] + tracks["right"][i, 0]) / 2 + sh.get("dx", 0)
            cy = (tracks["left"][i, 1] + tracks["right"][i, 1]) / 2 + 0.12 * ch
        else:
            f = tracks[sh["mode"]][i]
            cx, cy = f[0] + sh.get("dx", 0), f[1] + 0.12 * ch + sh.get("dy", 0)
        tgt[i] = (cx, cy, z)
    # zero-phase exponential smoothing -> eased camera moves
    a = 1 - math.exp(-1 / (0.42 * FPS))
    for _ in range(2):
        for i in range(1, n):
            tgt[i] = tgt[i - 1] + a * (tgt[i] - tgt[i - 1])
        for i in range(n - 2, -1, -1):
            tgt[i] = tgt[i + 1] + a * (tgt[i] - tgt[i + 1])
    # zoom bumps on accents + slow breathing
    for i, t in enumerate(times):
        b = 0.0
        for tb in cfg.get("bumps", []):
            dt = t - tb
            if -0.08 < dt < 1.2:
                b += (smooth((dt + 0.08) / 0.08) if dt < 0 else math.exp(-dt / 0.28))
        tgt[i, 2] *= (1 + 0.045 * min(b, 1.2)) * (1 + 0.012 * math.sin(t * 0.55))
    return tgt


def crop_matrix(cx, cy, z):
    cw, ch = BASE_CROP_W / z, SH / z
    cx = clamp(cx, cw / 2, SW - cw / 2)
    cy = clamp(cy, ch / 2, SH - ch / 2)
    s = CW / cw
    x0, y0 = cx - cw / 2, cy - ch / 2
    return np.float32([[s, 0, -x0 * s], [0, s, -y0 * s]])


def src_to_frame(M, x, y):
    return M[0, 0] * x + M[0, 2], M[1, 1] * y + M[1, 2] + CY0


# ---------------------------------------------------------------- karaoke
class KaraokeLine:
    def __init__(self, line, font, maxw, hi_grad, glow):
        self.line = line
        words = [w["w"] for w in line["words"]]
        sp = font.getlength(" ")
        wl = [font.getlength(w) for w in words]
        tot = sum(wl) + sp * (len(words) - 1)
        if tot <= maxw or len(words) < 2:
            rows = [list(range(len(words)))]
        else:
            best = None
            for k in range(1, len(words)):
                a = sum(wl[:k]) + sp * (k - 1)
                b = sum(wl[k:]) + sp * (len(words) - k - 1)
                if best is None or max(a, b) < best[0]:
                    best = (max(a, b), k)
            k = best[1]
            rows = [list(range(k)), list(range(k, len(words)))]
        asc, desc = font.getmetrics()
        rh = int((asc + desc) * 1.08)
        pad = 44
        rw = [sum(wl[i] for i in r) + sp * (len(r) - 1) for r in rows]
        width = int(max(rw)) + 2 * pad
        height = rh * len(rows) + 2 * pad
        self.boxes = [None] * len(words)
        mask = Image.new("L", (width, height), 0)
        d = ImageDraw.Draw(mask)
        for ri, r in enumerate(rows):
            x = pad + (width - 2 * pad - rw[ri]) / 2
            y = pad + ri * rh
            for i in r:
                d.text((x, y), words[i], font=font, fill=255)
                self.boxes[i] = (x, x + wl[i], y, y + rh)
                x += wl[i] + sp
        size = (width, height)
        shadow = mask.filter(ImageFilter.GaussianBlur(9)).point(lambda v: int(v * 0.75))
        base = Image.new("RGBA", size, (0, 0, 0, 0))
        base.paste(Image.new("RGBA", size, (0, 0, 0, 255)), (0, 0), shadow)
        dim = base.copy()
        white = Image.new("RGBA", size, (255, 255, 255, 0))
        white.putalpha(mask.point(lambda v: int(v * 0.96)))
        dim = Image.alpha_composite(dim, white)
        hi = base.copy()
        g = mask.filter(ImageFilter.GaussianBlur(12)).point(lambda v: min(255, int(v * 1.3)))
        gl = Image.new("RGBA", size, hexrgb(glow) + (0,))
        gl.putalpha(g)
        hi = Image.alpha_composite(hi, gl)
        top, bot = np.array(hexrgb(hi_grad[0]), np.float32), np.array(hexrgb(hi_grad[1]), np.float32)
        gimg = np.zeros((height, width, 3), np.float32)
        for ri in range(len(rows)):
            y0 = pad + ri * rh
            ramp = np.clip((np.arange(height) - y0) / rh, 0, 1)[:, None]
            sel = (np.arange(height) >= y0 - pad // 2) & (np.arange(height) < y0 + rh + pad // 2)
            gimg[sel] = (top * (1 - ramp) + bot * ramp)[sel][:, None, :]
        fill = Image.fromarray(gimg.astype(np.uint8), "RGB").convert("RGBA")
        fill.putalpha(mask)
        hi = Image.alpha_composite(hi, fill)
        self.dim, self.hi = pil_to_bgra(dim), pil_to_bgra(hi)
        self.pad, self.rh = pad, rh

    def frame(self, t):
        out = self.dim.copy()
        ws = self.line["words"]
        for i, w in enumerate(ws):
            s, e = w["s"], max(w["e"], w["s"] + 0.2)
            f = clamp((t - s) / (e - s))
            if f <= 0:
                continue
            x0, x1, y0, y1 = self.boxes[i]
            xa = int(x0 - 10)
            xb = int(x0 + (x1 - x0) * f + (10 if f >= 1 else 0))
            ya, yb = int(y0 - self.pad // 2), int(y1 + self.pad // 2)
            out[ya:yb, xa:xb] = self.hi[ya:yb, xa:xb]
        return out


# ---------------------------------------------------------------- renderer
class Renderer:
    def __init__(self, cfg, start, end):
        self.cfg = cfg
        self.fonts = Fonts(cfg)
        self.start, self.end = start, end
        self.times_all = np.arange(0, cfg["duration"], 1 / FPS)
        self.tracks = load_tracks(cfg["faces"], self.times_all)
        self.cam = build_camera(cfg, self.times_all, self.tracks)
        self.rng = np.random.default_rng(7)
        self._prep_static()
        self._prep_text()
        self._prep_particles()
        self.lut_cache = {}

    # ---- static layers
    def _prep_static(self):
        yy = np.linspace(-1, 1, CH)[:, None]
        xx = np.linspace(-1, 1, CW)[None, :]
        vig = 1 - 0.30 * np.clip((xx ** 2 * 0.8 + yy ** 2) - 0.25, 0, None) ** 1.2
        bottom = np.clip((np.arange(CH) - (CH - 470)) / 470, 0, 1)[:, None] ** 1.4
        mul = vig * (1 - 0.62 * bottom)
        self.card_mul = np.repeat(mul[..., None], 3, axis=2).astype(np.float32)
        a = np.ones(CH, np.float32)
        a[:60] = smooth_arr(np.linspace(0, 1, 60))
        a[-90:] = smooth_arr(np.linspace(1, 0, 90))
        self.card_alpha = a[:, None, None]
        g = np.linspace(0, 1, H)[:, None, None]
        self.bg_tint = np.array([48, 22, 30], np.float32)[None, None]  # deep plum-navy
        self.bg_shade = (0.20 + 0.10 * np.sin(g * math.pi)).astype(np.float32)
        # rays geometry (half-res)
        rh, rw = CH // 2, CW // 2
        y, x = np.mgrid[0:rh, 0:rw].astype(np.float32)
        ox, oy = rw / 2, -110
        self.ray_theta = np.arctan2(x - ox, y - oy)
        dist = np.sqrt((x - ox) ** 2 + (y - oy) ** 2)
        self.ray_fall = np.clip(1.2 - dist / (rh * 1.25), 0, 1) ** 1.5
        # light leak
        s = 900
        yy2, xx2 = np.mgrid[0:s, 0:s].astype(np.float32)
        d = np.sqrt((xx2 - s / 2) ** 2 + (yy2 - s / 2) ** 2) / (s / 2)
        a2 = np.clip(1 - d, 0, 1) ** 2
        col = np.ones((s, s, 3), np.float32) * np.array([60, 150, 255], np.float32)
        self.leak = np.dstack([col, a2 * 200]).astype(np.uint8)

    def _prep_text(self):
        c = self.cfg
        F = self.fonts
        tt = c["title"]
        self.title_spr = text_sprite(tt["text"], F.get(tt["font"], tt["size"], tt.get("var")),
                                     grad=tt.get("grad"), glow=tt.get("glow"), glow_r=10, glow_a=0.5,
                                     shadow_a=0.7)
        st = c["subtitle"]
        self.sub_spr = text_sprite(st["text"], F.get(st["font"], st["size"], st.get("var")),
                                   fill=st.get("fill", "#FFFFFF"), shadow_a=0.6, glow=None)
        sg = c.get("signature")
        self.sig_spr = text_sprite(sg["text"], F.get(sg["font"], sg["size"], sg.get("var")),
                                   grad=sg.get("grad"), glow=sg.get("glow"), glow_r=10, glow_a=0.6) if sg else None
        cr = c.get("credit")
        self.credit_spr = text_sprite(cr["text"], F.get(cr["font"], cr["size"], cr.get("var")),
                                      fill="#FFFFFF", shadow_a=0.5) if cr else None
        ly = c["lyrics"]
        main_font = F.get(ly["font"], ly["size"], ly.get("var"))
        prev_font = F.get(ly["preview_font"], ly["preview_size"], ly.get("preview_var"))
        self.lines = json.load(open(ly["file"]))["lines"]
        self.klines = [KaraokeLine(l, main_font, ly["max_width"], ly["hi_grad"], ly["glow"]) for l in self.lines]
        self.previews = [text_sprite(l["text"], prev_font, fill="#FFFFFF", shadow_a=0.6, pad=30)[0]
                         for l in self.lines]
        self.keywords = []
        for k in c["keywords"]:
            spr, pad, (tw, th) = text_sprite(k["text"], F.get(k["font"], k["size"], k.get("var")),
                                             grad=k.get("grad", ["#FFF6D6", "#E6B24E"]),
                                             fill=k.get("fill", "#FFFFFF"), glow=k.get("glow", "#FFB547"),
                                             glow_r=k.get("glow_r", 18), glow_a=0.9, shadow_a=0.75,
                                             shadow_r=16, pad=60)
            self.keywords.append((k, spr, pad, tw, th))
        o = c["outro"]
        self.outro = [(it, text_sprite(it["text"], F.get(it["font"], it["size"], it.get("var")),
                                       grad=it.get("grad"), fill=it.get("fill", "#FFFFFF"),
                                       glow=it.get("glow"), glow_r=12, glow_a=0.6, shadow_a=0.7,
                                       spacing=it.get("spacing", 8))[0]) for it in o["items"]]

    def _prep_particles(self):
        r = self.rng
        n = 34
        self.pearls = dict(x=r.uniform(0, W, n), y=r.uniform(0, H + 200, n), r=r.uniform(4, 13, n),
                           v=r.uniform(18, 45, n), amp=r.uniform(8, 30, n), ph=r.uniform(0, 6.28, n),
                           a=r.uniform(0.45, 0.95, n))
        self.pearl_spr = {k: pearl_sprite(k) for k in range(3, 30)}
        m = 9
        self.bokeh = dict(x=r.uniform(0, W, m), y=r.uniform(0, H, m), r=r.uniform(18, 40, m),
                          v=r.uniform(8, 20, m), ph=r.uniform(0, 6.28, m))
        self.bokeh_spr = {}
        self.sparkle = {s: sparkle_sprite(s) for s in (24, 36, 52, 72)}
        self.ember = {k: glow_dot(k, (40, 140, 255)) for k in (2, 3, 4, 5)}
        self.hearts = {s: heart_sprite(s) for s in (26, 34, 44)}
        self.bursts = []
        for b in self.cfg.get("bursts", []):
            k = b.get("count", 34)
            ang = r.uniform(0, 2 * math.pi, k)
            sp = r.uniform(180, 520, k) * b.get("power", 1.0)
            self.bursts.append(dict(b, ang=ang, sp=sp, size=r.choice([24, 36, 52], k),
                                    life=r.uniform(0.9, 1.8, k), pearl=r.random(k) < 0.45,
                                    pr=r.integers(5, 12, k)))

    # ---- per-frame pieces
    def lut(self, warm, contrast, lift):
        key = (round(warm, 2), round(contrast, 2), round(lift, 3))
        if key not in self.lut_cache:
            x = np.arange(256) / 255.0
            s = x * (1 - contrast) + contrast * (x * x * (3 - 2 * x))
            s = lift + (1 - lift) * s
            b = np.clip(s * (1 - 0.075 * warm) + 0.01 * max(-warm, 0), 0, 1)
            g = np.clip(s * (1 + 0.005 * warm), 0, 1)
            rr = np.clip(s * (1 + 0.055 * warm), 0, 1)
            self.lut_cache[key] = (np.dstack([b, g, rr]) * 255).astype(np.uint8).reshape(1, 256, 3)
        return self.lut_cache[key]

    def fx_level(self, t, kind):
        lv = 0.0
        for e in self.cfg["effects"]:
            if e["type"] == kind:
                lv = max(lv, e.get("amount", 1.0) * envelope(t, e["t0"], e["t1"], e.get("fi", 0.6), e.get("fo", 0.8)))
        return lv

    def grade_params(self, t):
        warm, sat, contrast = 0.7, 1.12, 0.32
        for e in self.cfg["effects"]:
            if e["type"] == "grade":
                k = envelope(t, e["t0"], e["t1"], e.get("fi", 0.8), e.get("fo", 0.8))
                warm += k * e.get("warm", 0)
                sat += k * e.get("sat", 0)
                contrast += k * e.get("contrast", 0)
        return warm, sat, contrast

    def render_card(self, src, i, t):
        cx, cy, z = self.cam[i]
        M = crop_matrix(cx, cy, z)
        card = cv2.warpAffine(src, M, (CW, CH), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        warm, sat, contrast = self.grade_params(t)
        card = cv2.LUT(card, self.lut(warm, contrast, 0.035))
        gray = cv2.cvtColor(cv2.cvtColor(card, cv2.COLOR_BGR2GRAY), cv2.COLOR_GRAY2BGR)
        card = cv2.addWeighted(card, sat, gray, 1 - sat, 0)
        # bloom
        rays = self.fx_level(t, "rays")
        small = cv2.resize(card, (CW // 4, CH // 4), interpolation=cv2.INTER_AREA)
        br = cv2.subtract(small, (165, 165, 165, 0))
        br = cv2.GaussianBlur(br, (0, 0), 7)
        br = cv2.resize(br, (CW, CH), interpolation=cv2.INTER_LINEAR)
        card = cv2.addWeighted(card, 1.0, br, 0.9 + 0.9 * rays, 0)
        if rays > 0.01:
            th = self.ray_theta + 0.05 * math.sin(t * 0.7)
            inten = (0.5 + 0.5 * np.cos(th * 23 + t * 0.6)) ** 6 * 0.6 + (0.5 + 0.5 * np.cos(th * 9 - t * 0.4)) ** 4 * 0.5
            inten = (inten * self.ray_fall * rays).astype(np.float32)
            inten = cv2.resize(inten, (CW, CH), interpolation=cv2.INTER_LINEAR)
            card = np.clip(card + inten[..., None] * np.array([150, 215, 255], np.float32), 0, 255).astype(np.uint8)
        card = (card * self.card_mul).astype(np.uint8)
        return card, M

    def background(self, src, i):
        cx = (self.tracks["left"][i, 0] + self.tracks["right"][i, 0]) / 2
        cw = SH * W / H
        x0 = int(clamp(cx - cw / 2, 0, SW - cw))
        crop = src[:, x0:x0 + int(cw)]
        small = cv2.resize(crop, (W // 8, H // 8), interpolation=cv2.INTER_AREA)
        small = cv2.GaussianBlur(small, (0, 0), 5)
        bg = cv2.resize(small, (W, H), interpolation=cv2.INTER_LINEAR).astype(np.float32)
        bg = bg * self.bg_shade + self.bg_tint
        return np.clip(bg, 0, 255).astype(np.uint8)

    def draw_pearls(self, img, t, boost):
        p = self.pearls
        for k in range(len(p["x"])):
            y = (p["y"][k] - p["v"][k] * t) % (H + 200) - 100
            x = p["x"][k] + p["amp"][k] * math.sin(t * 0.6 + p["ph"][k])
            r = int(p["r"][k])
            spr = self.pearl_spr[r]
            blit(img, spr, x - spr.shape[1] / 2, y - spr.shape[0] / 2, p["a"][k] * (0.55 + 0.45 * boost))
        b = self.bokeh
        for k in range(len(b["x"])):
            r = int(b["r"][k])
            if r not in self.bokeh_spr:
                self.bokeh_spr[r] = glow_dot(r / 2.2, (200, 225, 255))
            spr = self.bokeh_spr[r]
            y = (b["y"][k] - b["v"][k] * t) % (H + 300) - 150
            x = b["x"][k] + 25 * math.sin(t * 0.3 + b["ph"][k])
            blit(img, spr, x - spr.shape[1] / 2, y - spr.shape[0] / 2, 0.16 + 0.2 * boost, add=True)

    def anchor(self, name, M, i):
        if name in ("left", "right"):
            f = self.tracks[name][i]
            return src_to_frame(M, f[0], f[1])
        if name == "center":
            return W / 2, CY0 + CH * 0.33
        return name

    def draw_bursts(self, img, t, M, i):
        for b in self.bursts:
            dt = t - b["t"]
            if dt < 0 or dt > 2.0:
                continue
            ox, oy = self.anchor(b.get("at", "center"), M, i)
            oy += b.get("oy", 0)
            for k in range(len(b["ang"])):
                life = b["life"][k]
                if dt > life:
                    continue
                q = dt / life
                d = b["sp"][k] * (1 - (1 - min(dt / 0.9, 1)) ** 3) * 0.9
                x = ox + math.cos(b["ang"][k]) * d
                y = oy + math.sin(b["ang"][k]) * d + 60 * dt * dt
                a = (1 - q) ** 1.3 * min(1, dt / 0.05)
                if b["pearl"][k]:
                    spr = self.pearl_spr[int(b["pr"][k])]
                    blit(img, spr, x - spr.shape[1] / 2, y - spr.shape[0] / 2, a)
                else:
                    spr = self.sparkle[int(b["size"][k])]
                    blit(img, spr, x - spr.shape[1] / 2, y - spr.shape[0] / 2, a, add=True)

    def draw_hearts(self, img, t, M, i):
        lv = self.fx_level(t, "hearts")
        if lv <= 0:
            return
        for e in self.cfg["effects"]:
            if e["type"] != "hearts" or not (e["t0"] <= t <= e["t1"]):
                continue
            ox, oy = self.anchor(e.get("at", "right"), M, i)
            rng = np.random.default_rng(11)
            n = 12
            for k in range(n):
                t0 = e["t0"] + k * (e["t1"] - e["t0"] - 1.5) / n
                dt = t - t0
                if dt < 0 or dt > 2.6:
                    continue
                q = dt / 2.6
                x = ox + rng.uniform(-200, 200) + 30 * math.sin(dt * 3 + k)
                y = oy + 120 - dt * rng.uniform(140, 220)
                s = [26, 34, 44][k % 3]
                spr = self.hearts[s]
                a = min(1, dt / 0.3) * (1 - q) ** 1.2 * lv
                blit(img, spr, x - spr.shape[1] / 2, y - spr.shape[0] / 2, a)

    def draw_embers(self, img, t):
        lv = self.fx_level(t, "embers")
        if lv <= 0:
            return
        rng = np.random.default_rng(3)
        n = 70
        for k in range(n):
            per = rng.uniform(1.6, 3.2)
            off = rng.uniform(0, per)
            x0 = rng.uniform(0, W)
            sz = int(rng.choice([2, 3, 4, 5]))
            ph = (t + off) % per / per
            x = x0 + 40 * math.sin(t * 1.3 + k)
            y = CY0 + CH + 40 - ph * (CH * rng.uniform(0.6, 1.0))
            spr = self.ember[sz]
            a = lv * math.sin(ph * math.pi) ** 0.7
            blit(img, spr, x - spr.shape[1] / 2, y - spr.shape[0] / 2, a, add=True)
        # warm fire glow from the bottom of the card
        glow = np.linspace(0, 1, 380, dtype=np.float32)[:, None, None] ** 2 * self.card_alpha[-380:]
        flick = 0.75 + 0.25 * math.sin(t * 9) * math.sin(t * 5.3)
        reg = img[CY0 + CH - 380:CY0 + CH]
        reg[:] = np.clip(reg + glow * np.array([10, 70, 170], np.float32) * lv * flick, 0, 255).astype(np.uint8)

    def draw_lineart(self, img, t):
        for e in self.cfg["effects"]:
            if e["type"] not in ("mountain", "waves") or not (e["t0"] <= t <= e["t1"]):
                continue
            lv = envelope(t, e["t0"], e["t1"], 0.3, 0.7)
            y0 = CY0 + e.get("y", 760)
            hh = 320
            layer = np.zeros((hh, W, 3), np.uint8)
            if e["type"] == "mountain":
                prog = ease_out_cubic((t - e["t0"]) / 1.8)
                pts = np.array(e.get("points", [[0, 300], [120, 200], [210, 240], [360, 70], [470, 170],
                                                [560, 120], [700, 230], [820, 110], [940, 210], [1080, 160]]),
                               np.float32)
                seg = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(pts, axis=0), axis=1))])
                L = seg[-1] * prog
                out = [pts[0]]
                for j in range(1, len(pts)):
                    if seg[j] <= L:
                        out.append(pts[j])
                    else:
                        f = (L - seg[j - 1]) / (seg[j] - seg[j - 1])
                        out.append(pts[j - 1] + f * (pts[j] - pts[j - 1]))
                        break
                poly = np.array(out, np.int32).reshape(-1, 1, 2)
                cv2.polylines(layer, [poly], False, (120, 210, 255), 5, cv2.LINE_AA)
                # snow caps sparkle at the peak once revealed
                if prog > 0.6:
                    pk = pts[np.argmin(pts[:, 1])]
                    cv2.circle(layer, (int(pk[0]), int(pk[1])), 7, (230, 245, 255), -1, cv2.LINE_AA)
            else:
                xs = np.arange(0, W + 8, 8, dtype=np.float32)
                for j in range(3):
                    ys = 150 + j * 52 + 22 * np.sin(xs / (120 + 30 * j) + t * (1.6 - 0.3 * j) + j)
                    poly = np.stack([xs, ys], 1).astype(np.int32).reshape(-1, 1, 2)
                    col = (255, 230, 170) if j == 0 else (240, 215, 140)
                    cv2.polylines(layer, [poly], False, col, 4 - j, cv2.LINE_AA)
            glow = cv2.GaussianBlur(layer, (0, 0), 9)
            comb = cv2.add(cv2.addWeighted(glow, 1.6, layer, 1.0, 0), 0)
            reg = img[y0:y0 + hh]
            reg[:] = np.clip(reg + comb.astype(np.float32) * lv, 0, 255).astype(np.uint8)

    def draw_leaks(self, img, t):
        for tl in self.cfg.get("leaks", []):
            dt = t - tl
            if not (-0.2 < dt < 1.4):
                continue
            q = (dt + 0.2) / 1.6
            a = math.sin(q * math.pi) * 0.9
            x = -500 + q * (W + 400)
            blit(img, self.leak, x, CY0 + 150, a, add=True)
            blit(img, self.leak, W - x - 400, CY0 + 600, a * 0.6, add=True)

    def draw_keywords(self, img, t):
        for k, spr, pad, tw, th in self.keywords:
            dur = k.get("dur", 1.9)
            dt = t - k["t"]
            if dt < 0 or dt > dur:
                continue
            ain = ease_out_back(dt / 0.42)
            a = clamp(dt / 0.18) * clamp((dur - dt) / 0.45)
            sc = 0.72 + 0.28 * ain + 0.04 * dt
            s = cv2.resize(spr, None, fx=sc, fy=sc, interpolation=cv2.INTER_LINEAR)
            y = CY0 + k.get("y", 230) - (1 - clamp((dur - dt) / 0.45)) * 25
            x = W / 2 + k.get("x", 0) - s.shape[1] / 2
            blit(img, s, x, y - s.shape[0] / 2, a)
            if k.get("strike"):
                f = ease_out_cubic((dt - 0.45) / 0.35)
                if f > 0:
                    lx0 = x + pad * sc - 10
                    lx1 = lx0 + (tw * sc + 20) * f
                    ly = y + 6
                    cv2.line(img, (int(lx0), int(ly)), (int(lx1), int(ly - 8 * f)), (60, 60, 230), 9, cv2.LINE_AA)

    def draw_lyrics(self, img, t):
        ly = self.cfg["lyrics"]
        for idx, (l, kl) in enumerate(zip(self.lines, self.klines)):
            t0, t1 = l["start"] - 0.3, l["end"]
            if not (t0 <= t <= t1):
                continue
            ain = ease_out_cubic((t - t0) / 0.35)
            aout = clamp((t1 - t) / 0.25)
            a = min(ain, aout)
            spr = kl.frame(t)
            y = ly["y"] - spr.shape[0] / 2 + (1 - ain) * 34
            blit(img, spr, W / 2 - spr.shape[1] / 2, y, a)
            if idx + 1 < len(self.lines):
                p = self.previews[idx + 1]
                blit(img, p, W / 2 - p.shape[1] / 2, ly["preview_y"] - p.shape[0] / 2, a * 0.55)

    def frame(self, src, i, t):
        cfg = self.cfg
        img = self.background(src, i)
        self.draw_pearls(img, t, self.fx_level(t, "pearls"))
        card, M = self.render_card(src, i, t)
        # intro / outro treatment of the video card
        o = cfg["outro"]
        if t > o["t"]:
            q = clamp((t - o["t"]) / 1.2)
            card = cv2.GaussianBlur(card, (0, 0), 1 + 10 * q)
            card = (card * (1 - 0.55 * q)).astype(np.uint8)
        ia = ease_out_cubic(t / 0.8)
        reg = img[CY0:CY0 + CH].astype(np.float32)
        al = self.card_alpha * ia
        img[CY0:CY0 + CH] = (reg * (1 - al) + card * al).astype(np.uint8)
        self.draw_leaks(img, t)
        self.draw_lineart(img, t)
        self.draw_embers(img, t)
        self.draw_hearts(img, t, M, i)
        self.draw_bursts(img, t, M, i)
        # flashes
        fl = 0.0
        for tf in cfg.get("flashes", []):
            dt = t - tf
            if -0.06 < dt < 0.5:
                fl = max(fl, (1 - abs(dt) / 0.5) ** 2 if dt > 0 else 1 + dt / 0.06)
        if fl > 0.01:
            img = cv2.addWeighted(img, 1, np.full_like(img, 255), 0.35 * fl, 0)
        # titles
        ta = ease_out_cubic((t - 0.2) / 0.9)
        spr = self.title_spr[0]
        blit(img, spr, W / 2 - spr.shape[1] / 2, cfg["title"]["y"] - spr.shape[0] / 2 + (1 - ta) * 20, ta)
        spr = self.sub_spr[0]
        blit(img, spr, W / 2 - spr.shape[1] / 2, cfg["subtitle"]["y"] - spr.shape[0] / 2, ta * 0.85)
        if self.sig_spr:
            sa = ease_out_cubic((t - 1.0) / 1.0)
            spr = self.sig_spr[0]
            blit(img, spr, W / 2 - spr.shape[1] / 2, cfg["signature"]["y"] - spr.shape[0] / 2, sa)
        if self.credit_spr:
            spr = self.credit_spr[0]
            blit(img, spr, W / 2 - spr.shape[1] / 2, cfg["credit"]["y"] - spr.shape[0] / 2, ta * 0.6)
        self.draw_keywords(img, t)
        self.draw_lyrics(img, t)
        # outro text
        for it, spr in self.outro:
            dt = t - it["t"]
            if dt < 0:
                continue
            a = ease_out_cubic(dt / 0.9)
            blit(img, spr, W / 2 - spr.shape[1] / 2, it["y"] - spr.shape[0] / 2 + (1 - a) * 30, a)
        # foreground bokeh on top + fade out
        fo = cfg["duration"] - t
        if fo < 0.7:
            img = (img * clamp(fo / 0.7)).astype(np.uint8)
        return img


def smooth_arr(x):
    return x * x * (3 - 2 * x)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("config")
    ap.add_argument("out")
    ap.add_argument("--start", type=float, default=0.0)
    ap.add_argument("--end", type=float, default=None)
    ap.add_argument("--crf", type=int, default=25)
    ap.add_argument("--preset", default="slow")
    ap.add_argument("--stills", default=None, help="comma separated times: write PNGs instead of video")
    args = ap.parse_args()
    cfg = json.load(open(args.config))
    end = args.end if args.end is not None else cfg["duration"]
    R = Renderer(cfg, args.start, end)
    src_path = cfg["source"]

    if args.stills:
        os.makedirs(args.out, exist_ok=True)
        for ts in args.stills.split(","):
            t = float(ts)
            raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t), "-i", src_path, "-frames:v", "1",
                                  "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], capture_output=True).stdout
            src = np.frombuffer(raw[:SW * SH * 3], np.uint8).reshape(SH, SW, 3)
            i = min(int(round(t * FPS)), len(R.times_all) - 1)
            cv2.imwrite(os.path.join(args.out, f"still_{t:06.2f}.jpg"), R.frame(src, i, t), [cv2.IMWRITE_JPEG_QUALITY, 88])
        return

    dur = end - args.start
    dec = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", str(args.start), "-t", str(dur), "-i", src_path,
                            "-vf", f"fps={FPS}", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"],
                           stdout=subprocess.PIPE, bufsize=SW * SH * 3 * 2)
    au = cfg.get("audio_filter", "anull")
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24",
                            "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                            "-ss", str(args.start), "-t", str(dur), "-i", src_path,
                            "-map", "0:v", "-map", "1:a", "-af", au,
                            "-c:v", "libx264", "-preset", args.preset, "-crf", str(args.crf),
                            "-pix_fmt", "yuv420p", "-profile:v", "high", "-level", "4.1",
                            "-x264-params", "aq-mode=3", "-movflags", "+faststart",
                            "-c:a", "aac", "-b:a", "128k", "-ar", "44100", "-shortest", args.out],
                           stdin=subprocess.PIPE)
    n = 0
    fsz = SW * SH * 3
    while True:
        buf = dec.stdout.read(fsz)
        if len(buf) < fsz:
            break
        t = args.start + n / FPS
        if t >= end:
            break
        i = min(int(round(t * FPS)), len(R.times_all) - 1)
        src = np.frombuffer(buf, np.uint8).reshape(SH, SW, 3)
        enc.stdin.write(R.frame(src, i, t).tobytes())
        n += 1
        if n % 150 == 0:
            print(f"{t:6.1f}s", flush=True)
    enc.stdin.close()
    enc.wait()
    dec.wait()
    print("frames", n)


if __name__ == "__main__":
    main()
