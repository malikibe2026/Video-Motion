#!/usr/bin/env python3
"""v3 generator: motion-graphic scenes (live WhatsApp typing, call, notifications, polaroid,
planner, hourglass) + full-screen photos with continuous camera, big word-by-word type.

Run from anywhere:  python3 tools/gen_scenes.py
Then:               bash tools/grade.sh
"""
import json, os, re, sys
from PIL import Image, ImageFont
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mg

P = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONT = os.path.join(P, "tools", "oswald700.woff")
Y = "#FFD21F"
W, H = 1080, 1920
TOP_Y = 330          # first row of the top slot
LOW_BOTTOM = 1206    # last row of the low slot ends here (TikTok/Shorts safe bottom)
TOP_W, LOW_W = 730, 626   # safe widths above / below y=840 (Shorts right edge 888, TikTok 780 below 840)


def measure(text, size):
    return ImageFont.truetype(FONT, size).getlength(text)


def plain(s):
    return s.replace("[", "").replace("]", "")


def fit(rows, base, maxw):
    widest = max(measure(plain(r), 100) for r in rows) / 100.0
    return int(min(base, maxw / widest))


def words_html(row):
    out, hl = [], False
    for tok in row.split(" "):
        start = tok.startswith("[")
        end = tok.endswith("]") or tok.endswith("],") or tok.endswith("].")
        hl = hl or start
        t = tok.replace("[", "").replace("]", "")
        out.append(f'<span class="w{" hl" if hl else ""}">{t}</span>')
        if end:
            hl = False
    return " ".join(out)


# ---------------------------------------------------------------- scenes
# beat: (t0, t1, label or None, [rows], slot)
SC = [
 dict(id="s1", dur=9.2, kind="chat", img="s1", pan=(0.15, 0.6), grade="warm",
      hook=(0, 2.4, ["JANGAN", "TERLALU YAKIN", "DENGAN", "[USIA MUDAMU]"]),
      beats=[(2.95, 9.2, ["Dia masih membalas", "mesej [WhatsApp.]"], "cap")]),
 dict(id="s2", dur=4.0, kind="polaroid", snap=0.55, grade="warm", label=("PAGI TADI", 0.75, "top"),
      beats=[(0.9, 4.0, ["Masih ketawa", "bersama [keluarga.]"], "top")]),
 dict(id="s3", dur=4.8, img="s3", pan=(0.2, 0.7), grade="warm", label=("BEBERAPA JAM SEBELUMNYA", 0.1, "low"),
      notifs=[(0.45, "#2f6fed", "K", "KALENDAR", "Temuduga naik pangkat", "Isnin, 10:00 pagi"),
              (1.35, "#00a884", "B", "BOS", "Tolong siapkan ini ASAP", "Laporan untuk klien"),
              (2.55, "#f29d0c", "N", "NOTA", "Impian 2030", "Rumah sendiri. Bawa mak umrah.")],
      beats=[(0.35, 2.4, ["Dia masih berbicara", "tentang impian,"], "low"),
             (2.4, 4.8, ["kerjaya dan", "[masa depan.]"], "low")]),
 dict(id="s4", dur=6.4, kind="call", flip=2.9, grade="cool",
      label=("HARI INI", 0.1, "top"), label_style="w",
      beats=[(0.35, 2.7, ["Namun, telefonnya"], "cap"),
             (2.7, 6.4, ["[tidak lagi berjawab.]"], "cap")]),
 dict(id="s5", dur=4.4, img="s5", pan=(0.25, 0.75), grade="cool",
      beats=[(0.15, 2.2, ["Pakaian masih", "tersusun", "di almari,"], "top"),
             (2.2, 4.4, ["kasut masih", "berada di", "tempatnya,"], "top")]),
 dict(id="s6", dur=4.4, kind="portrait", img="s6", grade="cool",
      beats=[(0.3, 1.9, ["tetapi", "pemiliknya"], "low"),
             (1.9, 4.4, ["[sudah pergi buat]", "[selama-lamanya.]"], "low")]),
 dict(id="s7", dur=3.8, img="s7", pan=(0.2, 0.55), grade="cool",
      beats=[(0.15, 1.9, ["Begitulah", "hakikat kehidupan"], "top"),
             (1.9, 3.8, ["yang [sering]", "[kita lupakan.]"], "top")]),
 dict(id="s8", dur=7.0, kind="planner", imgB="s7", cut=2.6, panB=(0.1, 0.4), grade="cool",
      plan=[(0.45, "2027", "Naik pangkat", False), (0.8, "2028", "Beli rumah", False),
            (1.15, "2030", "Bawa mak umrah", False), (1.6, "Nanti", "Bertaubat", True)],
      beats=[(0.15, 2.6, ["Kita terlalu sibuk", "merancang", "masa depan,"], "low"),
             (2.75, 4.7, ["sehingga terlupa", "usia muda"], "top"),
             (4.7, 7.0, ["[bukan jaminan]", "[panjang umur.]"], "top")]),
 dict(id="s9", dur=8.4, kind="hourglass", grade="deep", header=("Kematian", 0.2),
      beats=[(1.3, 2.8, ["tidak pernah", "bertanya"], "under"),
             (2.8, 4.3, ["berapa [usia]", "seseorang,"], "under"),
             (4.3, 5.9, ["setinggi mana", "[pendidikannya,]"], "under"),
             (5.9, 8.4, ["atau sebanyak mana", "[harta] yang dimiliki."], "under")]),
 dict(id="s10", dur=3.8, img="s10", pan=(0.0, 0.45), grade="cool",
      beats=[(0.15, 1.8, ["Kita perlu", "bersedia"], "top"),
             (1.8, 3.8, ["untuk menghadapi", "[pengakhiran.]"], "top")]),
 dict(id="s11", dur=8.0, img="s11", pan=(0.5, 0.5), grade="hope",
      beats=[(0.3, 2.3, ["Oleh itu,", "marilah kita"], "top"),
             (2.3, 4.2, ["[lebih dekat]", "[dengan Allah,]"], "top"),
             (4.2, 5.9, ["[perbanyakan]", "[amal soleh]"], "top"),
             (5.9, 8.0, ["dan bersedia", "menghadapi ajal", "yang pasti."], "top")]),
 dict(id="s12", dur=5.8, kind="end", img="s11", grade="hope"),
]


CSS = """
#root{position:absolute;inset:0;overflow:hidden;background:#0b0a09;font-family:'Oswald',sans-serif;color:#fff}
.ID-cam{position:absolute;inset:0;overflow:hidden}
.ID-shk{position:absolute;inset:0}
.ID-shade-top{position:absolute;left:0;top:0;width:1080px;height:1060px;
  background:linear-gradient(to bottom,rgba(6,5,4,.66) 0%,rgba(6,5,4,.5) 45%,rgba(6,5,4,0) 100%)}
.ID-shade-low{position:absolute;left:0;top:640px;width:1080px;height:1280px;
  background:linear-gradient(to bottom,rgba(6,5,4,0) 0%,rgba(6,5,4,.55) 38%,rgba(6,5,4,.66) 100%)}
.ID-row{position:absolute;left:136px;white-space:nowrap;font-weight:700;
  text-shadow:0 4px 0 rgba(0,0,0,.28),0 6px 26px rgba(0,0,0,.6)}
.ID-row .w{display:inline-block;transform-origin:50% 70%}
.ID-row .hl{color:""" + Y + """}
.ID-lab{position:absolute;left:136px;height:80px}
.ID-lab > span{display:inline-block;transform-origin:0 50%;font-weight:700;font-size:50px;line-height:74px;letter-spacing:.06em;
  padding:0 22px;background:""" + Y + """;color:#141210;box-shadow:0 8px 24px rgba(0,0,0,.35)}
.ID-lab.w > span{background:#fff}
"""


def photo_layer(sid, name, img, pan, dur, start=0.0, window=None):
    """Full-bleed photo: cam (punch-in) > shk (shake) > img (pan)."""
    w, h = Image.open(os.path.join(P, "assets", "img", f"{img}.jpg")).size
    s = max(W / w, H / h)
    rw, rh = round(w * s), round(h * s)
    slack = rw - W
    top = -(rh - H) // 2
    x0, x1 = -slack * pan[0], -slack * pan[1]
    clip = ""
    if window:
        clip = f' class="clip {sid}-cam" data-start="{window[0]}" data-duration="{round(window[1] - window[0], 3)}"'
    else:
        clip = f' class="{sid}-cam"'
    html = (f'    <div id="{sid}-{name}cam"{clip}><div class="{sid}-shk" id="{sid}-{name}shk">'
            f'<img id="{sid}-{name}" src="assets/img/{img}.jpg" alt="" '
            f'style="position:absolute;left:0;top:{top}px;width:{rw}px;height:{rh}px;max-width:none" /></div></div>\n')
    js = (f'  tl.fromTo("#{sid}-{name}",{{x:{x0:.1f}}},{{x:{x1:.1f},duration:{round(dur, 3)},ease:"sine.inOut"}},{start});\n'
          f'  tl.fromTo("#{sid}-{name}shk",{{scale:1}},{{scale:1.07,duration:{round(dur, 3)},ease:"none"}},{start});\n'
          f'  tl.fromTo("#{sid}-{name}cam",{{scale:1.12}},{{scale:1,duration:0.75,ease:"expo.out"}},{start});\n')
    return html, js


def rows_block(sid, key, rows, t0, t1, slot, size=None):
    """Rows for one beat. Returns html, js. Words pop one by one."""
    if slot == "low":
        sz = size or fit(rows, 112, LOW_W)
    elif slot == "under":
        sz = size or fit(rows, 104, TOP_W)
    elif slot == "cap":
        sz = size or fit(rows, 92, TOP_W)
    else:
        sz = size or fit(rows, 124, TOP_W)
    lh = round(sz * 1.12)
    n = len(rows)
    if slot == "low":
        y0 = LOW_BOTTOM - n * lh
    elif slot == "under":
        y0 = 560
    elif slot == "cap":
        y0 = 312
    else:
        y0 = TOP_Y
    html, js, t = "", "", t0 + 0.12
    for i, r in enumerate(rows):
        rid = f"{sid}-{key}{i}"
        html += (f'    <div id="{rid}" class="clip {sid}-row" data-start="{round(t0, 3)}" data-duration="{round(t1 - t0, 3)}" '
                 f'style="top:{y0 + i * lh}px;font-size:{sz}px;line-height:{lh}px;height:{lh}px">{words_html(r)}</div>\n')
        js += (f'  tl.fromTo("#{rid} .w",{{opacity:0,scale:0.55}},{{opacity:1,scale:1,duration:0.3,ease:"back.out(2.2)",stagger:0.07}},{round(t, 3)});\n')
        t += 0.07 * len(r.split(" ")) + 0.05
    return html, js, y0


def scene(sc):
    sid, dur = sc["id"], sc["dur"]
    kind = sc.get("kind", "photo")
    css = CSS.replace("ID", sid)
    html, js = "", ""
    slots = {b[3] for b in sc.get("beats", [])}

    if kind == "photo":
        if sc.get("imgB"):
            c = sc["cut"]
            h1, j1 = photo_layer(sid, "pa", sc["img"], sc["pan"], c, 0, (0, c))
            h2, j2 = photo_layer(sid, "pb", sc["imgB"], sc["panB"], dur - c, c, (c, dur))
            html += h1 + h2
            js += j1 + j2
        else:
            h1, j1 = photo_layer(sid, "p", sc["img"], sc["pan"], dur)
            html += h1
            js += j1
    def blur_bg(img, z0=1.0, z1=1.1, start=0.0, fade=None):
        h_ = f'    <img id="{sid}-bgb" src="assets/img/{img}-blur.jpg" alt="" style="position:absolute;left:0;top:0;width:1080px;height:1920px" />\n'
        j_ = f'  tl.fromTo("#{sid}-bgb",{{scale:{z0}}},{{scale:{z1},duration:{dur},ease:"none"}},0);\n'
        if fade is not None:
            j_ += f'  tl.fromTo("#{sid}-bgb",{{opacity:0}},{{opacity:1,duration:0.4,ease:"sine.inOut"}},{fade});\n'
        return h_, j_

    sc["_t"] = {}
    tail_html = ""          # MG layers that must sit above the shades
    if kind == "chat":
        h1, j1 = photo_layer(sid, "p", sc["img"], sc["pan"], dur)
        hb, jb = blur_bg("s1", 1.0, 1.06, fade=2.15)
        c_, h_, j_, t_ = mg.chat_scene(sid, 2.3)
        css += c_; html += h1 + hb; js += j1 + jb + j_; tail_html = h_; sc["_t"] = t_
    if kind == "call":
        hb, jb = blur_bg("s4", 1.12, 1.0)
        c_, h_, j_, t_ = mg.call_scene(sid, 0.05, sc["flip"])
        css += c_; html += hb; js += jb + j_; tail_html = h_; sc["_t"] = t_
    if kind == "polaroid":
        h1, j1 = photo_layer(sid, "p", "s2", (0.0, 0.2), sc["snap"] + 0.1, 0, (0, sc["snap"] + 0.1))
        c_, h_, j_ = mg.polaroid_scene(sid, sc["snap"])
        css += c_; html += h1; tail_html = h_; js += j1 + j_
    if kind == "planner":
        hb, jb = blur_bg("s3", 1.0, 1.08)
        c_, h_, j_ = mg.planner(sid, 0.05, sc["plan"], sc["cut"])
        h2, j2 = photo_layer(sid, "pb", sc["imgB"], sc["panB"], dur - sc["cut"], sc["cut"], (sc["cut"], dur))
        css += c_; html += hb + h2; tail_html = h_; js += jb + j_ + j2
        sc["_t"] = {f"it{i}": it[0] for i, it in enumerate(sc["plan"])}
    if kind == "hourglass":
        hb, jb = blur_bg("s9", 1.15, 1.0)
        c_, h_, j_ = mg.hourglass(sid, 0.0, dur)
        css += c_; html += hb; js += jb + j_; tail_html = h_
    if kind == "photo" and sc.get("notifs"):
        c_, h_, j_ = mg.notif_stack(sid, sc["notifs"])
        css += c_; tail_html = h_; js += j_
        sc["_t"] = {f"n{i}": n[0] for i, n in enumerate(sc["notifs"])}

    if kind == "portrait":
        css += f"""
#{sid}-bg{{position:absolute;left:-60px;top:-60px;width:1200px;height:2040px;object-fit:cover}}
.{sid}-frame{{position:absolute;left:190px;top:300px;width:700px;height:654px;background:#efe9df;padding:22px;
  box-shadow:0 30px 70px rgba(0,0,0,.6)}}
.{sid}-frame img{{position:absolute;left:22px;top:22px;width:656px;height:610px;object-fit:cover}}
"""
        html += (f'    <img id="{sid}-bg" src="assets/img/s5.jpg" alt="" />\n'
                 f'    <div style="position:absolute;inset:0;background:rgba(6,5,4,.62)"></div>\n'
                 f'    <div class="{sid}-frame" id="{sid}-frame"><img id="{sid}-col" src="assets/img/s6.jpg" alt="" />'
                 f'<img id="{sid}-grey" src="assets/img/s6-grey.jpg" alt="" /></div>\n')
        js += (f'  tl.fromTo("#{sid}-bg",{{x:0}},{{x:50,duration:{dur},ease:"none"}},0);\n'
               f'  tl.fromTo("#{sid}-frame",{{scale:1.08}},{{scale:1,duration:{dur},ease:"power2.out"}},0);\n'
               f'  tl.fromTo("#{sid}-grey",{{opacity:0}},{{opacity:1,duration:1.6,ease:"sine.inOut"}},0.9);\n')
    if kind == "end":
        h1, j1 = photo_layer(sid, "p", sc["img"], (0.5, 0.5), dur)
        html += h1
        js += j1.replace("scale:1.12", "scale:1.06")
        css += f"""
#{sid}-dim{{position:absolute;left:0;top:0;width:1080px;height:1300px;
  background:linear-gradient(to bottom,rgba(6,5,4,.75) 0%,rgba(6,5,4,.6) 60%,rgba(6,5,4,0) 100%)}}
.{sid}-ing{{position:absolute;left:124px;top:330px;font-family:'Playfair Display',serif;font-style:italic;font-weight:900;font-size:130px;line-height:150px;
  text-shadow:0 6px 26px rgba(0,0,0,.5)}}
.{sid}-stripe{{position:absolute;left:84px;top:520px;width:860px;height:400px;transform:rotate(-2.5deg)}}
.{sid}-paint{{position:absolute;inset:0;z-index:1;background:{Y};transform-origin:0 50%;
  clip-path:polygon(1% 8%,12% 3%,30% 6%,52% 1%,74% 5%,96% 0,100% 14%,98% 40%,100% 70%,97% 96%,78% 92%,55% 99%,33% 94%,14% 100%,0 92%,2% 62%,0 34%)}}
.{sid}-st{{position:absolute;z-index:2;left:44px;width:820px;font-weight:700;color:#141210;white-space:nowrap}}
.{sid}-st > span{{display:inline-block}}
.{sid}-cred{{position:absolute;left:124px;top:980px;width:650px;font-weight:400;font-size:32px;line-height:44px;color:rgba(255,255,255,.85);
  text-shadow:0 2px 10px rgba(0,0,0,.6)}}
"""
        st = ["Dunia ini tempat", "persinggahan.", "Akhirat ialah destinasi", "yang kekal."]
        sz = fit(st, 74, 730)
        lh = round(sz * 1.2)
        html += (f'    <div id="{sid}-dim"></div>\n'
                 f'    <div id="{sid}-ing" class="clip {sid}-ing" data-start="0.15" data-duration="{dur - 0.15}"><span style="display:inline-block">Ingatlah,</span></div>\n'
                 f'    <div class="{sid}-stripe" data-layout-allow-occlusion="true">\n'
                 f'      <div id="{sid}-paint" class="{sid}-paint" data-layout-allow-occlusion="true"></div>\n')
        for i, line in enumerate(st):
            t = 0.95 + i * 0.3
            html += (f'      <div id="{sid}-st{i}" class="clip {sid}-st" data-layout-allow-occlusion="true" data-start="{t}" data-duration="{round(dur - t, 3)}" '
                     f'style="top:{(400 - 4 * lh) // 2 + i * lh}px;font-size:{sz}px;line-height:{lh}px;height:{lh}px"><span>{line}</span></div>\n')
            js += (f'  tl.fromTo("#{sid}-st{i} > span",{{clipPath:"inset(-20% 100% -20% 0)"}},'
                   f'{{clipPath:"inset(-20% 0% -20% 0)",duration:0.55,ease:"power3.out"}},{t});\n')
        html += (f'    </div>\n'
                 f'    <div id="{sid}-cred" class="clip {sid}-cred" data-start="2.0" data-duration="{dur - 2.0}"><span style="display:inline-block">Petikan: Dr Mohd Afifuddin Mohamad<br>ruangan Addin</span></div>\n')
        js += (f'  tl.fromTo("#{sid}-ing > span",{{clipPath:"inset(-20% 100% -20% 0)"}},{{clipPath:"inset(-20% 0% -20% 0)",duration:0.6,ease:"power3.out"}},0.15);\n'
               f'  tl.fromTo("#{sid}-paint",{{scaleX:0}},{{scaleX:1,duration:0.45,ease:"power4.out"}},0.6);\n'
               f'  tl.fromTo("#{sid}-cred > span",{{opacity:0}},{{opacity:1,duration:0.6,ease:"sine.out"}},2.0);\n')

    # readability shades (only where text sits)
    if slots & {"top", "under", "cap"} or sc.get("header"):
        html += f'    <div class="{sid}-shade-top"></div>\n'
    if sc.get("extra_shade"):
        html += (f'    <div style="position:absolute;left:0;top:0;width:1080px;height:980px;'
                 f'background:linear-gradient(to bottom,rgba(6,5,4,{sc["extra_shade"]}) 0%,rgba(6,5,4,{sc["extra_shade"]}) 60%,rgba(6,5,4,0) 100%)"></div>\n')
    if "low" in slots:
        html += f'    <div class="{sid}-shade-low"></div>\n'
    elif sc.get("hook"):
        html += f'    <div id="{sid}-hookshade" class="clip {sid}-shade-low" data-start="0" data-duration="2.45"></div>\n'

    html += tail_html

    if sc.get("hook"):
        t0, t1, rows = sc["hook"]
        sz = fit(rows, 124, LOW_W)
        lh = round(sz * 1.02)
        y0 = LOW_BOTTOM - len(rows) * lh
        for i, r in enumerate(rows):
            html += (f'    <div id="{sid}-h{i}" class="clip {sid}-row" data-start="{t0}" data-duration="{t1 - t0}" '
                     f'style="top:{y0 + i * lh}px;font-size:{sz}px;line-height:{lh}px;height:{lh}px">{words_html(r)}</div>\n')

    if sc.get("header"):
        w, t = sc["header"]
        css += (f".{sid}-head{{position:absolute;left:120px;top:318px;font-family:'Playfair Display',serif;font-style:italic;font-weight:900;"
                f"font-size:165px;line-height:200px;color:{Y};text-shadow:0 8px 30px rgba(0,0,0,.6)}}\n")
        html += f'    <div id="{sid}-head" class="clip {sid}-head" data-start="{t}" data-duration="{dur - t}"><span style="display:inline-block">{w}</span></div>\n'
        js += f'  tl.fromTo("#{sid}-head > span",{{scale:1.35,opacity:0}},{{scale:1,opacity:1,duration:0.4,ease:"expo.out"}},{t});\n'

    low_tops = []
    for bi, (t0, t1, rows, slot) in enumerate(sc.get("beats", [])):
        hb, jb, y0 = rows_block(sid, f"b{bi}r", rows, t0, t1, slot)
        if sc.get("label") and sc["label"][2] == "top" and slot in ("top", "cap"):
            hb = re.sub(r'style="top:(\d+)px', lambda m: f'style="top:{int(m.group(1)) + 100}px', hb)
        if slot == "low":
            low_tops.append(y0)
        html += hb
        js += jb
    if sc.get("label"):
        label, lt0, lslot = sc["label"]
        ly = (min(low_tops) - 96) if lslot == "low" else TOP_Y
        style = sc.get("label_style", "")
        maxw = LOW_W if lslot == "low" else TOP_W
        lsz = int(min(56, (maxw - 50) / (measure(label, 100) / 100 * 1.08)))
        html += (f'    <div id="{sid}-lab" class="clip {sid}-lab {style}" data-start="{lt0}" data-duration="{round(dur - lt0, 3)}" '
                 f'style="top:{ly}px"><span style="font-size:{lsz}px;line-height:80px">{label}</span></div>\n')
        js += f'  tl.fromTo("#{sid}-lab > span",{{scaleX:0}},{{scaleX:1,duration:0.32,ease:"power4.out"}},{lt0});\n'

    if sc.get("shake"):
        js += f'  tl.set("#{sid}-pshk",{{x:0,rotation:0}},0);\n'
    for t in sc.get("shake", []):
        js += (f'  tl.to("#{sid}-pshk",{{x:10,rotation:0.4,duration:0.035,ease:"none",repeat:11,yoyo:true}},{t});\n'
               f'  tl.set("#{sid}-pshk",{{x:0,rotation:0}},{t + 0.46});\n')

    return f"""<template>
  <style>{css}  </style>
  <div id="root" data-composition-id="{sid}" data-width="1080" data-height="1920">
{html}  </div>
  <script>
  const tl = gsap.timeline({{ paused: true }});
{js}  window.__timelines["{sid}"] = tl;
  </script>
</template>
"""


GRADES = {
    "warm": {"preset": "warm-daylight", "intensity": 0.55, "details": {"vignette": 0.12, "grain": 0.06}},
    "cool": {"preset": "muted-editorial", "intensity": 0.4, "details": {"vignette": 0.16, "grain": 0.06}},
    "deep": {"preset": "deep-contrast", "intensity": 0.35, "details": {"vignette": 0.2, "grain": 0.06}},
    "hope": {"preset": "warm-daylight", "intensity": 0.45, "details": {"vignette": 0.12, "grain": 0.05}},
}

os.makedirs(f"{P}/compositions", exist_ok=True)
t = 0.0
hosts, grade_jobs = "", []
for sc in SC:
    open(f"{P}/compositions/{sc['id']}.html", "w").write(scene(sc))
    hosts += (f'      <div id="{sc["id"]}" data-composition-id="{sc["id"]}" data-composition-src="compositions/{sc["id"]}.html" '
              f'data-start="{round(t, 3)}" data-duration="{sc["dur"]}" data-track-index="1" data-track-kind="graphics" '
              f'data-width="1080" data-height="1920"></div>\n')
    sc["start"] = round(t, 3)
    sels = {"photo": ["p"], "end": ["p"], "portrait": ["col", "grey"], "chat": ["p"], "call": [],
            "polaroid": ["p", "pimg"], "planner": ["pb"], "hourglass": []}[sc.get("kind", "photo")]
    if sc.get("imgB") and sc.get("kind", "photo") == "photo":
        sels = ["pa", "pb"]
    for s_ in sels:
        grade_jobs.append((sc["id"], f'{sc["id"]}-{s_}', GRADES[sc["grade"]]))
    t += sc["dur"]
TOTAL = round(t, 3)
starts = {sc["id"]: sc["start"] for sc in SC}

# light leaks on the memory cuts and the turn to hope
LEAKS = [("leak1", starts["s2"] - 0.7, 1.6), ("leak2", starts["s3"] - 0.7, 1.6), ("leak3", starts["s11"] - 0.6, 2.0)]
src = open(os.path.join(P, "tools", "light-leak-template.html")).read()
leak_hosts = ""
for lid, s, d in LEAKS:
    open(f"{P}/compositions/{lid}.html", "w").write(src.replace("LEAKID", lid))
    leak_hosts += (f'      <div id="{lid}" data-composition-id="{lid}" data-composition-src="compositions/{lid}.html" '
                   f'data-start="{round(s, 3)}" data-duration="{d}" data-track-index="2" data-track-kind="graphics" '
                   f'data-width="1080" data-height="1920" style="z-index:5"></div>\n')

# sound: (id, file, peak time on the timeline, peak offset in file, duration, volume)
T = {sc["id"]: sc["_t"] for sc in SC}
SFX = [
    # s1 chat
    ("sfx-pop1", "pop.mp3", starts["s1"] + T["s1"]["m1"] + 0.1, 0.12, 0.6, 0.45),
    ("sfx-type", "typing.mp3", starts["s1"] + T["s1"]["type0"], 0.454, 1.5, 0.55),
    ("sfx-send", "click.mp3", starts["s1"] + T["s1"]["send"], 0.073, 0.37, 0.6),
    ("sfx-pop2", "pop.mp3", starts["s1"] + T["s1"]["send"] + 0.2, 0.12, 0.6, 0.45),
    ("sfx-in", "notification.mp3", starts["s1"] + T["s1"]["m3"] + 0.1, 0.229, 1.4, 0.5),
    # s2 shutter
    ("sfx-snap", "click.mp3", starts["s2"] + 0.53, 0.073, 0.37, 0.9),
    ("sfx-w1", "whoosh-short.mp3", starts["s2"] + 0.62, 0.162, 0.57, 0.35),
    # s3 notifications
    ("sfx-w2", "whoosh.mp3", starts["s3"], 0.162, 0.57, 0.4),
] + [(f"sfx-n{i}", "ping.mp3", starts["s3"] + T["s3"][f"n{i}"] + 0.2, 0.324, 1.0, 0.32) for i in range(3)] + [
    # s4 the turn
    ("sfx-turn", "whoosh-cinematic.mp3", starts["s4"], 2.503, 3.9, 0.55),
    ("sfx-fail", "error.mp3", starts["s4"] + T["s4"]["fail"], 0.745, 0.9, 0.3),
] + [(f"sfx-o{i}", "pop.mp3", starts["s4"] + T["s4"][f"o{i}"] + 0.1, 0.12, 0.6, 0.35) for i in (1, 2, 3)] + [
    # s8 planner -> grave
] + [(f"sfx-it{i}", "click.mp3", starts["s8"] + T["s8"][f"it{i}"] + 0.1, 0.073, 0.37, 0.35) for i in range(4)] + [
    ("sfx-w3", "whoosh-short.mp3", starts["s8"] + 2.6, 0.162, 0.57, 0.4),
    ("sfx-rise", "riser.mp3", starts["s9"] + 0.2, 3.472, 3.6, 0.55),
    ("sfx-hit", "impact-bass-1.mp3", starts["s9"] + 0.2, 0.073, 2.1, 0.85),
    ("sfx-w4", "whoosh.mp3", starts["s10"], 0.162, 0.57, 0.45),
    ("sfx-w5", "whoosh-short.mp3", starts["s12"], 0.162, 0.57, 0.45),
]
audio = "".join(
    f'      <audio id="{i}" src="assets/sfx/{f}" data-start="{round(p + 0.033 - off, 3)}" data-duration="{d}" data-volume="{v}" data-track-index="{5 + n}"></audio>\n'
    for n, (i, f, p, off, d, v) in enumerate(SFX))

index = f"""<!doctype html>
<html lang="ms" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="assets/vendor/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: 1080px; height: 1920px; overflow: hidden; background: #0b0a09; }}
      #root {{ width: 100%; height: 100%; position: relative; font-family: 'Oswald', sans-serif; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920">
{hosts}{leak_hosts}{audio}    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      window.__timelines["main"] = gsap.timeline({{ paused: true }});
    </script>
  </body>
</html>
"""
open(f"{P}/index.html", "w").write(index)
json.dump(grade_jobs, open(f"{P}/tools/grade_jobs.json", "w"), indent=1)
print("total", TOTAL)
for sc in SC:
    print(sc["id"], sc["start"], sc["dur"])
