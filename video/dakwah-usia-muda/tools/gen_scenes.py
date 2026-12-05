#!/usr/bin/env python3
"""Generates the HyperFrames scene files for the dakwah video from one scene table."""
import json, os

P = "/home/user/Video-Motion/video/dakwah-usia-muda"
Y = "#FFD21F"

def hl(s):
    # [text] -> accent span
    out = ""
    while "[" in s:
        a, rest = s.split("[", 1)
        b, s = rest.split("]", 1)
        out += a + f'<span class="hl">{b}</span>'
    return out + s

SCENES = [
 dict(id="s1", dur=5.4, kind="photo", img="s1", cam=("scale", 1.0, 1.07, "55% 40%"),
      hook=["JANGAN TERLALU", "YAKIN DENGAN", "[USIA MUDAMU]"], hook_end=2.6,
      chip=("SEMALAM", 2.7, "y"), rows=[("Dia masih membalas", 2.8), ("mesej WhatsApp.", 2.94)],
      bubble=2.95),
 dict(id="s2", dur=3.4, kind="photo", img="s2", cam=("scale", 1.06, 1.0, "45% 40%"),
      chip=("PAGI TADI", 0.1, "y"), rows=[("Masih ketawa bersama", 0.2), ("[keluarga.]", 0.34)]),
 dict(id="s3", dur=4.4, kind="photo", img="s3", cam=("panx", 40, -40, 1.12),
      chip=("BEBERAPA JAM SEBELUMNYA", 0.1, "y"),
      rows=[("Dia masih berbicara", 0.2), ("tentang impian, kerjaya", 0.34), ("dan [masa depan.]", 0.48)]),
 dict(id="s4", dur=4.2, kind="photo", img="s4", cam=("scale", 1.0, 1.05, "60% 60%"),
      chip=("HARI INI", 0.1, "w"), rows=[("Namun, telefonnya", 0.25), ("[tidak lagi berjawab.]", 0.45)],
      shake=[0.6, 1.6, 2.6]),
 dict(id="s5", dur=4.4, kind="full", img="s5", pos="72% 50%", cam=("scale", 1.0, 1.07, "65% 88%"),
      rows=[("Pakaian masih tersusun", 0.15), ("di almari, kasut masih", 0.29), ("berada di tempatnya,", 0.43)], size=62, lh=72),
 dict(id="s6", dur=4.2, kind="portrait", img="s6",
      rows=[("tetapi pemiliknya", 0.3), ("[sudah pergi buat]", 0.44), ("[selama-lamanya.]", 0.58)]),
 dict(id="s7", dur=3.6, kind="photo", img="s7", cam=("scale", 1.0, 1.08, "40% 60%"),
      rows=[("Begitulah hakikat", 0.15), ("kehidupan yang", 0.29), ("[sering kita lupakan.]", 0.43)]),
 dict(id="s8", dur=7.0, kind="split", imgA="s3", imgB="s7", cut=3.0,
      rowsA=[("Kita terlalu sibuk", 0.15), ("merancang masa depan,", 0.29)],
      rowsB=[("sehingga terlupa bahawa", 3.15), ("usia muda bukan", 3.29), ("[jaminan panjang umur.]", 3.43)]),
 dict(id="s9", dur=8.4, kind="tall", img="s9", word=("Kematian", 0.2),
      rows=[("tidak pernah bertanya berapa", 1.4), ("usia seseorang, setinggi mana", 2.7),
            ("pendidikannya atau sebanyak", 4.0), ("mana [harta] yang dimiliki.", 5.2)]),
 dict(id="s10", dur=3.6, kind="photo", img="s10", cam=("scale", 1.05, 1.0, "40% 55%"),
      rows=[("Kita perlu bersedia", 0.15), ("untuk menghadapi", 0.29), ("[pengakhiran.]", 0.43)]),
 dict(id="s11", dur=7.8, kind="full", img="s11", cam=("scale", 1.1, 1.0, "50% 70%"),
      rows=[("Oleh itu, marilah kita", 0.3), ("[lebih dekat dengan Allah,]", 0.9), ("perbanyakan amal soleh", 2.9),
            ("dan bersedia menghadapi", 4.6), ("ajal yang pasti.", 5.2)]),
 dict(id="s12", dur=5.6, kind="end"),
]

BASE_CSS = """
#root{position:absolute;inset:0;overflow:hidden;background:#0b0a09;font-family:'Oswald',sans-serif;color:#fff}
#ID-bg{position:absolute;inset:0;width:1080px;height:1920px;object-fit:cover}
.ID-win{position:absolute;left:0;top:0;width:1080px;height:1180px;overflow:hidden;-webkit-mask-image:linear-gradient(to bottom,#000 0,#000 700px,transparent 1180px);mask-image:linear-gradient(to bottom,#000 0,#000 700px,transparent 1180px)}
.ID-win img{position:absolute;left:0;top:0;width:100%;height:100%;object-fit:cover}
.ID-fade{position:absolute;left:0;top:560px;width:1080px;height:1360px;
  background:linear-gradient(to bottom,rgba(8,7,6,0) 0%,rgba(8,7,6,.62) 30%,rgba(8,7,6,.72) 60%,rgba(8,7,6,.6) 100%)}
.ID-ln{position:absolute;left:124px;width:650px;height:72px;font-weight:600;font-size:62px;line-height:72px;white-space:nowrap;
  text-shadow:0 3px 14px rgba(0,0,0,.55)}
.ID-ln > span{display:inline-block}
.ID-ln .hl,.ID-hook .hl{color:""" + Y + """}
.ID-chip{position:absolute;left:124px;top:916px;height:56px}
.ID-chip > span{display:inline-block;transform-origin:0 50%;font-weight:700;font-size:38px;line-height:56px;letter-spacing:.08em;
  padding:0 18px;background:""" + Y + """;color:#141210}
.ID-chip.w > span{background:#fff}
"""

def row_divs(sid, rows, top, dur, size=None, lh=None, end=None):
    h = ""
    for i, (txt, t) in enumerate(rows):
        e = end if end is not None else dur
        style = f"top:{top + i * (lh or 72)}px"
        if size:
            style += f";font-size:{size}px;line-height:{lh}px;height:{lh}px"
        h += (f'    <div id="{sid}-r{i}" class="clip {sid}-ln" data-start="{t}" data-duration="{round(e - t, 3)}" '
              f'style="{style}"><span>{hl(txt)}</span></div>\n')
    return h

def row_js(sid, rows, prefix="r"):
    js = ""
    for i, (txt, t) in enumerate(rows):
        js += (f'  tl.fromTo("#{sid}-{prefix}{i} > span",{{clipPath:"inset(-20% 100% -20% 0)"}},'
               f'{{clipPath:"inset(-20% 0% -20% 0)",duration:0.55,ease:"power3.out"}},{t});\n')
    return js

def cam_js(sel, cam, dur, start=0):
    if not cam:
        return ""
    if cam[0] == "scale":
        _, a, b, origin = cam
        return (f'  tl.set("{sel}",{{transformOrigin:"{origin}"}},0);\n'
                f'  tl.fromTo("{sel}",{{scale:{a}}},{{scale:{b},duration:{dur},ease:"none"}},{start});\n')
    _, a, b, s = cam
    return f'  tl.fromTo("{sel}",{{x:{a},scale:{s}}},{{x:{b},scale:{s},duration:{dur},ease:"sine.inOut"}},{start});\n'

def scene(sc):
    sid, dur, k = sc["id"], sc["dur"], sc["kind"]
    css = BASE_CSS.replace("ID", sid)
    html, js = "", ""
    bgimg = sc.get("img") or sc.get("imgA") or "s11"
    html += f'    <img id="{sid}-bg" src="assets/img/{bgimg}-bg.jpg" alt="" />\n'

    if k == "photo":
        html += (f'    <div class="{sid}-win"><img id="{sid}-photo" src="assets/img/{sc["img"]}.jpg" alt="" /></div>\n'
                 f'    <div class="{sid}-fade"></div>\n')
        js += cam_js(f"#{sid}-photo", sc["cam"], dur)
    if k == "split":
        c = sc["cut"]
        html += (f'    <img id="{sid}-bgB" class="clip" data-start="{c}" data-duration="{dur - c}" src="assets/img/{sc["imgB"]}-bg.jpg" alt="" '
                 f'style="position:absolute;inset:0;width:1080px;height:1920px;object-fit:cover" />\n'
                 f'    <div class="{sid}-win clip" id="{sid}-winA" data-start="0" data-duration="{c}"><img id="{sid}-photoA" src="assets/img/{sc["imgA"]}.jpg" alt="" /></div>\n'
                 f'    <div class="{sid}-win clip" id="{sid}-winB" data-start="{c}" data-duration="{dur - c}"><img id="{sid}-photoB" src="assets/img/{sc["imgB"]}.jpg" alt="" /></div>\n'
                 f'    <div class="{sid}-fade"></div>\n')
        js += cam_js(f"#{sid}-photoA", ("panx", -30, 30, 1.1), c)
        js += cam_js(f"#{sid}-photoB", ("scale", 1.14, 1.24, "45% 62%"), dur - c, c)
        html += row_divs(sid, sc["rowsA"], 990, dur, end=c)
        html += row_divs(sid, [(t, s) for t, s in sc["rowsB"]], 990, dur).replace(f'id="{sid}-r', f'id="{sid}-q')
        js += row_js(sid, sc["rowsA"]) + row_js(sid, sc["rowsB"], "q")
    if k == "portrait":
        css += f"""
.{sid}-frame{{position:absolute;left:226px;top:290px;width:628px;height:588px;background:#efe9df;padding:20px;
  box-shadow:0 26px 60px rgba(0,0,0,.55)}}
.{sid}-frame img{{position:absolute;left:20px;top:20px;width:588px;height:548px;object-fit:cover}}
"""
        html += (f'    <div class="{sid}-frame" id="{sid}-frame"><img id="{sid}-col" src="assets/img/s6.jpg" alt="" />'
                 f'<img id="{sid}-grey" src="assets/img/s6-grey.jpg" alt="" /></div>\n')
        js += (f'  tl.fromTo("#{sid}-frame",{{scale:1}},{{scale:1.04,duration:{dur},ease:"none"}},0);\n'
               f'  tl.fromTo("#{sid}-grey",{{opacity:0}},{{opacity:1,duration:1.6,ease:"sine.inOut"}},0.8);\n')
    if k in ("full", "tall"):
        css += f"""
.{sid}-full{{position:absolute;left:0;top:0;width:1080px;height:1920px;overflow:hidden}}
.{sid}-full img{{position:absolute;left:0;top:0;width:100%;height:100%;object-fit:cover}}
.{sid}-top{{position:absolute;left:0;top:0;width:1080px;height:900px;
  background:linear-gradient(to bottom,rgba(8,7,6,.88) 0%,rgba(8,7,6,.7) 55%,rgba(8,7,6,0) 100%)}}
"""
        if k == "tall":
            css += f".{sid}-full{{left:0;top:640px;width:1080px;height:1280px;-webkit-mask-image:linear-gradient(to bottom,transparent 0,#000 260px);mask-image:linear-gradient(to bottom,transparent 0,#000 260px)}}\n"
        pos = sc.get("pos", "50% 50%")
        html += f'    <div class="{sid}-full"><img id="{sid}-photo" src="assets/img/{sc["img"]}.jpg" alt="" style="object-position:{pos}" /></div>\n'
        if k == "full":
            html += f'    <div class="{sid}-top"></div>\n'
            js += cam_js(f"#{sid}-photo", sc["cam"], dur)
        else:
            js += cam_js(f"#{sid}-photo", ("scale", 1.0, 1.06, "50% 55%"), dur)
    if k == "end":
        css += f"""
#{sid}-dim{{position:absolute;inset:0;background:rgba(8,7,6,.45)}}
.{sid}-ing{{position:absolute;left:124px;top:450px;font-family:'Playfair Display',serif;font-style:italic;font-weight:900;font-size:120px;line-height:140px}}
.{sid}-stripe{{position:absolute;left:84px;top:640px;width:900px;height:210px;transform:rotate(-2.5deg)}}
.{sid}-paint{{position:absolute;inset:0;z-index:1;background:{Y};transform-origin:0 50%;
  clip-path:polygon(1% 8%,12% 3%,30% 6%,52% 1%,74% 5%,96% 0,100% 14%,98% 40%,100% 70%,97% 96%,78% 92%,55% 99%,33% 94%,14% 100%,0 92%,2% 62%,0 34%)}}
.{sid}-st{{position:absolute;z-index:2;left:44px;width:820px;font-weight:700;font-size:50px;line-height:64px;height:64px;color:#141210;white-space:nowrap}}
.{sid}-st > span{{display:inline-block}}
.{sid}-cred{{position:absolute;left:124px;top:930px;width:650px;font-weight:400;font-size:30px;line-height:42px;color:rgba(255,255,255,.78);letter-spacing:.02em}}
"""
        html = (f'    <img id="{sid}-bg" src="assets/img/s11-bg.jpg" alt="" />\n    <div id="{sid}-dim"></div>\n'
                f'    <div id="{sid}-ing" class="clip {sid}-ing" data-start="0.15" data-duration="{dur - 0.15}"><span style="display:inline-block">Ingatlah,</span></div>\n'
                f'    <div class="{sid}-stripe" data-layout-allow-occlusion="true">\n'
                f'      <div id="{sid}-paint" class="{sid}-paint" data-layout-allow-occlusion="true"></div>\n'
                f'      <div id="{sid}-a" class="clip {sid}-st" data-layout-allow-occlusion="true" data-start="0.9" data-duration="{dur - 0.9}" style="top:40px"><span>Dunia ini tempat persinggahan.</span></div>\n'
                f'      <div id="{sid}-b" class="clip {sid}-st" data-layout-allow-occlusion="true" data-start="1.3" data-duration="{dur - 1.3}" style="top:106px"><span>Akhirat ialah destinasi yang kekal.</span></div>\n'
                                f'    </div>\n'
                f'    <div id="{sid}-cred" class="clip {sid}-cred" data-start="2.0" data-duration="{dur - 2.0}"><span style="display:inline-block">Petikan: Dr Mohd Afifuddin Mohamad<br>ruangan Addin</span></div>\n')
        js += (f'  tl.fromTo("#{sid}-ing > span",{{clipPath:"inset(-20% 100% -20% 0)"}},{{clipPath:"inset(-20% 0% -20% 0)",duration:0.6,ease:"power3.out"}},0.15);\n'
               f'  tl.fromTo("#{sid}-paint",{{scaleX:0}},{{scaleX:1,duration:0.45,ease:"power4.out"}},0.6);\n'
               + row_js(sid, [("", 0.9), ("", 1.3)]).replace(f"#{sid}-r0", f"#{sid}-a").replace(f"#{sid}-r1", f"#{sid}-b")
               + f'  tl.fromTo("#{sid}-cred > span",{{opacity:0}},{{opacity:1,duration:0.6,ease:"sine.out"}},2.0);\n')

    # hook (frame 0, already on screen)
    if sc.get("hook"):
        css += f".{sid}-hook{{position:absolute;left:124px;width:650px;font-weight:700;font-size:84px;line-height:92px;height:92px;white-space:nowrap;text-shadow:0 4px 16px rgba(0,0,0,.6)}}\n"
        for i, t in enumerate(sc["hook"]):
            html += (f'    <div id="{sid}-h{i}" class="clip {sid}-hook" data-start="0" data-duration="{sc["hook_end"]}" '
                     f'style="top:{950 + i * 92}px"><span>{hl(t)}</span></div>\n')
    if sc.get("chip"):
        txt, t, style = sc["chip"]
        html += (f'    <div id="{sid}-chip" class="clip {sid}-chip {style}" data-start="{t}" data-duration="{round(dur - t, 3)}">'
                 f'<span>{txt}</span></div>\n')
        js += f'  tl.fromTo("#{sid}-chip > span",{{scaleX:0}},{{scaleX:1,duration:0.3,ease:"power4.out"}},{t});\n'
    if sc.get("word"):
        w, t = sc["word"]
        css += (f".{sid}-word{{position:absolute;left:130px;top:318px;font-family:'Playfair Display',serif;font-style:italic;font-weight:900;"
                f"font-size:170px;line-height:200px;color:{Y};text-shadow:0 6px 24px rgba(0,0,0,.55)}}\n")
        html += f'    <div id="{sid}-word" class="clip {sid}-word" data-start="{t}" data-duration="{dur - t}"><span style="display:inline-block">{w}</span></div>\n'
        js += (f'  tl.fromTo("#{sid}-word > span",{{scale:1.18,opacity:0}},{{scale:1,opacity:1,duration:0.35,ease:"power4.out"}},{t});\n')
    if sc.get("bubble") is not None:
        t = sc["bubble"]
        css += f"""
.{sid}-bub{{position:absolute;left:700px;top:560px;width:170px;height:84px}}
.{sid}-bub > .b{{position:absolute;inset:0;background:#fff;border-radius:42px 42px 42px 10px;box-shadow:0 10px 26px rgba(0,0,0,.35);transform-origin:0 100%}}
.{sid}-dot{{position:absolute;top:34px;width:18px;height:18px;border-radius:9px;background:#8a8f94}}
"""
        html += (f'    <div id="{sid}-bub" class="clip {sid}-bub" data-start="{t}" data-duration="{round(dur - t, 3)}"><div class="b" id="{sid}-bubb">'
                 + "".join(f'<div class="{sid}-dot" id="{sid}-d{i}" style="left:{44 + i * 30}px"></div>' for i in range(3))
                 + '</div></div>\n')
        js += f'  tl.fromTo("#{sid}-bubb",{{scale:0}},{{scale:1,duration:0.35,ease:"back.out(2)"}},{t});\n'
        for i in range(3):
            js += f'  tl.fromTo("#{sid}-d{i}",{{y:0}},{{y:-12,duration:0.22,ease:"sine.inOut",repeat:7,yoyo:true}},{t + 0.35 + i * 0.12});\n'
    if sc.get("shake"):
        for t in sc["shake"]:
            js += f'  tl.fromTo("#{sid}-photo",{{x:0}},{{x:9,duration:0.035,ease:"none",repeat:11,yoyo:true}},{t});\n'
            js += f'  tl.set("#{sid}-photo",{{x:0}},{t + 0.46});\n'

    if k in ("photo", "portrait"):
        html += row_divs(sid, sc["rows"], 990, dur)
        js += row_js(sid, sc["rows"])
    if k == "tall":
        html += row_divs(sid, sc["rows"], 508, dur, size=56, lh=68)
        js += row_js(sid, sc["rows"])
    if k == "full":
        html += row_divs(sid, sc["rows"], 300, dur, size=sc.get("size", 58), lh=sc.get("lh", 70))
        js += row_js(sid, sc["rows"])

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

os.makedirs(f"{P}/compositions", exist_ok=True)
t = 0.0
hosts = ""
for i, sc in enumerate(SCENES):
    open(f"{P}/compositions/{sc['id']}.html", "w").write(scene(sc))
    hosts += (f'      <div id="{sc["id"]}" data-composition-id="{sc["id"]}" data-composition-src="compositions/{sc["id"]}.html" '
              f'data-start="{round(t, 3)}" data-duration="{sc["dur"]}" data-track-index="1" data-track-kind="graphics" '
              f'data-width="1080" data-height="1920"></div>\n')
    sc["start"] = round(t, 3)
    t += sc["dur"]
TOTAL = round(t, 3)

# sound: (id, file, start, duration, volume)  peaks measured with `hyperframes audio`
SFX = [
    ("sfx-notif", "notification.mp3", 2.75, 1.6, 0.7),
    ("sfx-turn", "whoosh-cinematic.mp3", 10.73, 3.9, 0.55),
    ("sfx-rise", "riser.mp3", 33.36, 3.5, 0.6),
    ("sfx-hit", "impact-bass-1.mp3", 36.79, 2.1, 0.85),
    ("sfx-cut", "whoosh-short.mp3", 44.87, 0.57, 0.5),
    ("sfx-end", "whoosh.mp3", 56.27, 0.57, 0.5),
]
audio = "".join(
    f'      <audio id="{i}" src="assets/sfx/{f}" data-start="{s}" data-duration="{d}" data-volume="{v}" data-track-index="{5 + n}"></audio>\n'
    for n, (i, f, s, d, v) in enumerate(SFX))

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
{hosts}{audio}    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      window.__timelines["main"] = gsap.timeline({{ paused: true }});
    </script>
  </body>
</html>
"""
open(f"{P}/index.html", "w").write(index)
print("total", TOTAL)
for sc in SCENES:
    print(sc["id"], sc["start"], sc["dur"])
