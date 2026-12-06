"""v3 motion-graphic scene parts: phone chat with live typing, call screen, notifications,
polaroid capture, notes-app planner, vector hourglass. Each builder returns (css, html, js).
All ids/classes are prefixed with the scene id; times are scene-local seconds.
"""
Y = "#FFD21F"
GREY_TICK, BLUE_TICK = "#8696a0", "#53bdeb"

# phone geometry (canvas px). Readable UI stays inside the 288-1248 / x<=780 safe band.
PX, PW, PY = 150, 650, 540          # outer frame
BZ = 14                              # bezel
SX, SW = PX + BZ, PW - 2 * BZ        # screen x / width (164..786)
ST = PY + BZ                         # screen top (554)
HDR_T, HDR_H = ST + 40, 96           # header 594..690
CHAT_T = HDR_T + HDR_H               # 690
INPUT_T = 1150                       # input bar 1150..1240
KB_T = 1250                          # keyboard (decoration, below the safe band)


def r(v):
    return round(v, 3)


def tick_svg(sid, name, double=True):
    p2 = '<path d="M9 13.5 L13 17.5 L22 7" />' if double else ""
    return (f'<svg id="{sid}-{name}" class="{sid}-tk" viewBox="0 0 24 24" width="30" height="30" fill="none" '
            f'stroke="{GREY_TICK}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round">'
            f'<path d="M2 13.5 L6 17.5 L15 7" />{p2}</svg>')


PHONE_CSS = """
.ID-phone{position:absolute;left:%dpx;top:%dpx;width:%dpx;height:1500px;border-radius:78px;background:#121212;
  box-shadow:0 0 0 3px #3a3a3a,0 40px 90px rgba(0,0,0,.7)}
.ID-scr{position:absolute;left:%dpx;top:%dpx;width:%dpx;height:1472px;border-radius:64px;overflow:hidden;background:#0b141a;
  font-family:'Inter',sans-serif;color:#e9edef}
.ID-sb{position:absolute;left:0;top:0;width:100%%;height:40px;font-size:24px;font-weight:600;line-height:40px;padding:0 48px}
.ID-hdr{position:absolute;left:0;top:40px;width:100%%;height:96px;background:#202c33}
.ID-av{position:absolute;left:62px;top:14px;width:68px;height:68px;border-radius:50%%;background:#6b7c85;color:#fff;
  font-size:34px;font-weight:700;line-height:68px;text-align:center}
.ID-nm{position:absolute;left:148px;top:12px;font-size:34px;font-weight:600;line-height:42px;white-space:nowrap}
.ID-stt{position:absolute;left:148px;top:54px;font-size:23px;line-height:28px;color:#8696a0;white-space:nowrap}
.ID-back{position:absolute;left:18px;top:30px;width:30px;height:36px}
.ID-msg{position:absolute;padding:12px 18px;border-radius:22px;font-size:33px;line-height:44px;white-space:nowrap;
  box-shadow:0 2px 2px rgba(0,0,0,.25)}
.ID-in{left:16px;background:#202c33;border-top-left-radius:6px}
.ID-out{right:16px;background:#005c4b;border-top-right-radius:6px}
.ID-tm{display:inline-block;font-size:20px;color:rgba(233,237,239,.6);margin-left:14px;vertical-align:-2px}
.ID-tk{display:inline-block;vertical-align:-8px;margin-left:4px}
.ID-pill{position:absolute;left:50%%;width:220px;margin-left:-110px;height:48px;border-radius:14px;background:#182229;
  color:#8696a0;font-size:24px;font-weight:600;line-height:48px;text-align:center;letter-spacing:.06em}
.ID-inbar{position:absolute;left:0;top:%dpx;width:100%%;height:90px}
.ID-field{position:absolute;left:14px;top:10px;width:510px;height:72px;border-radius:36px;background:#2a3942;
  font-size:31px;line-height:72px;padding:0 30px;white-space:nowrap;overflow:hidden}
.ID-ph{color:#8696a0}
.ID-caret{display:inline-block;width:3px;height:36px;background:#00a884;vertical-align:-7px;margin-left:2px}
.ID-send{position:absolute;left:536px;top:10px;width:72px;height:72px;border-radius:50%%;background:#00a884}
.ID-kb{position:absolute;left:0;top:%dpx;width:100%%;height:480px;background:#1d282f}
.ID-key{position:absolute;width:52px;height:74px;border-radius:10px;background:#3b4a54;color:#e9edef;
  font-size:30px;line-height:74px;text-align:center}
.ID-dots{position:absolute;left:16px;width:110px;height:64px;border-radius:22px;border-top-left-radius:6px;background:#202c33}
.ID-dot{position:absolute;top:26px;width:14px;height:14px;border-radius:50%%;background:#8696a0}
""" % (PX, PY, PW, BZ, BZ, SW, INPUT_T - ST, KB_T - ST)


def phone_open(sid, name, status, avatar, scr_id=None):
    """Opens phone + screen + status bar + chat header. Caller closes with phone_close()."""
    sid_ = sid
    back = ('<svg class="%s-back" viewBox="0 0 30 36" fill="none" stroke="#e9edef" stroke-width="4" stroke-linecap="round">'
            '<path d="M22 4 L8 18 L22 32" /></svg>' % sid_)
    return (f'    <div id="{sid}-phone" class="{sid}-phone">\n'
            f'     <div id="{scr_id or sid + "-scr"}" class="{sid}-scr">\n'
            f'      <div class="{sid}-sb" data-layout-allow-safe-zone="true"><span>9:41</span>'
            f'<span style="float:right;letter-spacing:4px">&#9679;&#9679;&#9679;&#9679; 87%</span></div>\n'
            f'      <div class="{sid}-hdr">{back}<div class="{sid}-av">{avatar}</div>'
            f'<div class="{sid}-nm">{name}</div>{status}</div>\n')


def phone_close():
    return '     </div>\n    </div>\n'


def keyboard(sid):
    rows = ["qwertyuiop", "asdfghjkl", "zxcvbnm"]
    html = f'      <div class="{sid}-kb" data-layout-allow-safe-zone="true">\n'
    keys = {}
    for ri, row in enumerate(rows):
        x0 = 9 + ri * 30 + (29 if ri == 2 else 0)
        for ci, ch in enumerate(row):
            kid = f"{sid}-k{ch}"
            keys[ch] = kid
            html += (f'       <div id="{kid}" class="{sid}-key" data-layout-allow-safe-zone="true" '
                     f'style="left:{x0 + ci * 60}px;top:{22 + ri * 92}px">{ch}</div>\n')
    keys[" "] = f"{sid}-kspace"
    html += (f'       <div id="{sid}-kspace" class="{sid}-key" data-layout-allow-safe-zone="true" '
             f'style="left:150px;top:298px;width:320px"></div>\n      </div>\n')
    return html, keys


def send_btn(sid):
    return (f'<div id="{sid}-send" class="{sid}-send"><svg viewBox="0 0 72 72" width="72" height="72">'
            f'<path d="M24 20 L54 36 L24 52 L28 38 L42 36 L28 34 Z" fill="#0b141a"/></svg></div>')


def bubble(sid, bid, side, lines, top, tm, ticks=None, cls_extra=""):
    body = "<br>".join(lines)
    tail = f'<span class="{sid}-tm">{tm}</span>'
    if ticks:
        tail += ticks
    return (f'      <div id="{sid}-{bid}" class="{sid}-msg {sid}-{side}{cls_extra}" '
            f'style="top:{top}px">{body}{tail}</div>\n')


def pop_in(sel, t, frm_y=24):
    return (f'  tl.fromTo("{sel}",{{opacity:0,scale:0.86,y:{frm_y}}},'
            f'{{opacity:1,scale:1,y:0,duration:0.32,ease:"back.out(1.8)"}},{r(t)});\n')


def typing_dots(sid, did, top, t0, t1):
    html = (f'      <div id="{sid}-{did}" class="{sid}-dots" style="top:{top}px">'
            + "".join(f'<div id="{sid}-{did}d{i}" class="{sid}-dot" style="left:{26 + i * 24}px"></div>' for i in range(3))
            + '</div>\n')
    js = pop_in(f"#{sid}-{did}", t0, 10)
    for i in range(3):
        js += f'  tl.set("#{sid}-{did}d{i}",{{y:0}},0);\n'
        js += (f'  tl.to("#{sid}-{did}d{i}",{{y:-10,duration:0.18,ease:"sine.inOut",repeat:{int((t1 - t0) / 0.36) * 2 - 1},yoyo:true}},'
               f'{r(t0 + 0.12 + i * 0.12)});\n')
    js += f'  tl.to("#{sid}-{did}",{{opacity:0,duration:0.1}},{r(t1)});\n'
    return html, js


# ------------------------------------------------------------------ s1: chat with live typing
def chat_scene(sid, t_in):
    """His phone, chat with Mak. Returns css, html, js, sfx-moments(dict)."""
    css = PHONE_CSS.replace("ID", sid)
    typed = "Insya-Allah balik, mak."
    status = (f'<div id="{sid}-on" class="{sid}-stt">dalam talian</div>'
              f'<div id="{sid}-tp" class="{sid}-stt" style="color:#00a884;opacity:0">sedang menaip...</div>')
    html = phone_open(sid, "Mak", status, "M")
    c = CHAT_T - ST          # chat top inside screen (136)
    html += f'      <div id="{sid}-pill" class="{sid}-pill" style="top:{c + 16}px">SEMALAM</div>\n'
    html += bubble(sid, "m1", "in", ["Esok balik makan tak?", "Mak masak asam pedas."], c + 80, "9:12 PTG")
    html += bubble(sid, "m2", "out", [typed], c + 208, "9:14 PTG", tick_svg(sid, "tk1"))
    dh, dj = typing_dots(sid, "dt", c + 292, 0, 0)  # placeholder, rebuilt below with real times
    html += bubble(sid, "m3", "in", ["Hati-hati bawa kereta, nak."], c + 292, "9:15 PTG")
    # input bar with per-character spans
    chars = "".join(f'<span id="{sid}-c{i}" style="display:none">{"&nbsp;" if ch == " " else ch}</span>'
                    for i, ch in enumerate(typed))
    html += (f'      <div class="{sid}-inbar"><div class="{sid}-field"><span id="{sid}-ph" class="{sid}-ph">Mesej</span>'
             f'<span id="{sid}-typed">{chars}</span><span id="{sid}-caret" class="{sid}-caret"></span></div>'
             f'{send_btn(sid)}</div>\n')
    kh, keys = keyboard(sid)
    html += kh + phone_close()

    t = {}
    js = f'  tl.fromTo("#{sid}-phone",{{y:1500,rotation:6}},{{y:0,rotation:0,duration:0.75,ease:"expo.out"}},{t_in});\n'
    t["pill"] = t_in + 0.45
    js += pop_in(f"#{sid}-pill", t["pill"], 0)
    t["m1"] = t_in + 0.7
    js += pop_in(f"#{sid}-m1", t["m1"])
    # caret blink (seek-safe: explicit sets)
    js += f'  tl.set("#{sid}-caret",{{opacity:1}},0);\n'
    k = t_in + 0.2
    while k < t_in + 1.2:
        js += f'  tl.set("#{sid}-caret",{{opacity:0}},{r(k + 0.27)});\n  tl.set("#{sid}-caret",{{opacity:1}},{r(k + 0.54)});\n'
        k += 0.54
    # live typing
    t0 = t_in + 1.25
    step = 0.068
    t["type0"] = t0
    js += f'  tl.set("#{sid}-ph",{{display:"inline"}},0);\n  tl.set("#{sid}-ph",{{display:"none"}},{r(t0)});\n'
    for i, ch in enumerate(typed):
        tt = t0 + i * step
        js += f'  tl.set("#{sid}-c{i}",{{display:"none"}},0);\n  tl.set("#{sid}-c{i}",{{display:"inline"}},{r(tt)});\n'
        kid = keys.get(ch.lower())
        if kid:
            js += (f'  tl.set("#{kid}",{{backgroundColor:"#3b4a54",scale:1}},0);\n'
                   f'  tl.set("#{kid}",{{backgroundColor:"#8fa3ae",scale:1.18}},{r(tt)});\n'
                   f'  tl.set("#{kid}",{{backgroundColor:"#3b4a54",scale:1}},{r(tt + 0.06)});\n')
    t_send = t0 + len(typed) * step + 0.25
    t["send"] = t_send
    js += (f'  tl.fromTo("#{sid}-send",{{scale:1}},{{scale:0.82,duration:0.08,ease:"power2.in",yoyo:true,repeat:1}},{r(t_send)});\n'
           f'  tl.set("#{sid}-typed",{{opacity:1}},0);\n  tl.set("#{sid}-typed",{{opacity:0}},{r(t_send + 0.1)});\n'
           f'  tl.set("#{sid}-ph",{{display:"inline"}},{r(t_send + 0.1)});\n')
    js += (f'  tl.fromTo("#{sid}-m2",{{opacity:0,y:300,scale:0.7}},{{opacity:1,y:0,scale:1,duration:0.38,ease:"back.out(1.4)"}},{r(t_send + 0.08)});\n')
    t["blue"] = t_send + 0.75
    js += (f'  tl.set("#{sid}-tk1",{{stroke:"{GREY_TICK}"}},0);\n'
           f'  tl.set("#{sid}-tk1",{{stroke:"{BLUE_TICK}"}},{r(t["blue"])});\n'
           f'  tl.fromTo("#{sid}-tk1",{{scale:1}},{{scale:1.35,duration:0.12,yoyo:true,repeat:1,ease:"power2.out"}},{r(t["blue"])});\n')
    # Mak typing
    td0, td1 = t["blue"] + 0.35, t["blue"] + 1.35
    dh, dj = typing_dots(sid, "dt", c + 292, td0, td1)
    html = html.replace(bubble(sid, "m3", "in", ["Hati-hati bawa kereta, nak."], c + 292, "9:15 PTG"),
                        dh + bubble(sid, "m3", "in", ["Hati-hati bawa kereta, nak."], c + 292, "9:15 PTG"))
    js += dj
    js += (f'  tl.set("#{sid}-tp",{{opacity:0}},0);\n  tl.set("#{sid}-on",{{opacity:1}},0);\n'
           f'  tl.set("#{sid}-tp",{{opacity:1}},{r(td0)});\n  tl.set("#{sid}-on",{{opacity:0}},{r(td0)});\n'
           f'  tl.set("#{sid}-tp",{{opacity:0}},{r(td1)});\n  tl.set("#{sid}-on",{{opacity:1}},{r(td1)});\n')
    t["m3"] = td1 + 0.02
    js += pop_in(f"#{sid}-m3", t["m3"])
    return css, html, js, t


# ------------------------------------------------------------------ s4: call -> unanswered chat
def call_scene(sid, t_in, t_flip):
    css = PHONE_CSS.replace("ID", sid) + f"""
.{sid}-call{{position:absolute;left:0;top:0;width:100%;height:100%;background:linear-gradient(#1f2c34,#0b141a 70%);z-index:3}}
.{sid}-cav{{position:absolute;left:{SW // 2 - 110}px;top:340px;width:220px;height:220px;border-radius:50%;background:#6b7c85;
  color:#fff;font-size:110px;font-weight:700;line-height:220px;text-align:center}}
.{sid}-ring{{position:absolute;left:{SW // 2 - 110}px;top:340px;width:220px;height:220px;border-radius:50%;border:4px solid #00a884}}
.{sid}-cl{{position:absolute;left:0;width:100%;text-align:center;white-space:nowrap}}
.{sid}-btn{{position:absolute;width:110px;height:110px;border-radius:50%;background:#2a3942}}
.{sid}-mc{{position:absolute;left:50%;width:520px;margin-left:-260px;height:64px;border-radius:16px;background:#182229;
  font-size:26px;line-height:64px;text-align:center;color:#e9edef;white-space:nowrap}}
.{sid}-cnt{{display:inline-block;color:#f15c6d;font-weight:700}}
"""
    status = f'<div class="{sid}-stt">terakhir dilihat semalam 11:48 PTG</div>'
    html = phone_open(sid, "Along", status, "A")
    c = CHAT_T - ST
    phone_ic = ('<svg viewBox="0 0 24 24" width="30" height="30" style="vertical-align:-6px;margin-right:10px">'
                '<path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11.4 11.4 0 0 0 3.6.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.57a1 1 0 0 1-.25 1z" fill="#f15c6d"/></svg>')
    html += (f'      <div id="{sid}-mc" class="{sid}-mc" style="top:{c + 22}px">{phone_ic}Panggilan tidak dijawab '
             f'<span class="{sid}-cnt">(<span id="{sid}-n1">1</span><span id="{sid}-n2" style="display:none">2</span>'
             f'<span id="{sid}-n3" style="display:none">3</span>)</span></div>\n')
    msgs = [("o1", "Along, dah bangun?", "8:02 PG"), ("o2", "Kenapa tak angkat?", "8:20 PG"), ("o3", "Along...?", "8:41 PG")]
    for i, (bid, txt, tm) in enumerate(msgs):
        html += bubble(sid, bid, "out", [txt], c + 110 + i * 92, tm, tick_svg(sid, f"t{i}", double=False))
    html += (f'      <div class="{sid}-inbar"><div class="{sid}-field"><span class="{sid}-ph">Mesej</span></div>{send_btn(sid)}</div>\n')
    kh, _ = keyboard(sid)
    html += kh
    # call overlay
    html += (f'      <div id="{sid}-call" class="{sid}-call">\n'
             f'       <div class="{sid}-cl" style="top:150px;font-size:26px;color:#8696a0">Panggilan suara</div>\n'
             f'       <div class="{sid}-cl" style="top:196px;font-size:58px;font-weight:600">Along</div>\n'
             f'       <div id="{sid}-ca" class="{sid}-cl" style="top:274px;font-size:30px;color:#8696a0">Memanggil'
             f'<span id="{sid}-cd1">.</span><span id="{sid}-cd2">.</span><span id="{sid}-cd3">.</span></div>\n'
             f'       <div id="{sid}-cx" class="{sid}-cl" style="top:274px;font-size:30px;color:#f15c6d;opacity:0">Tiada jawapan</div>\n'
             + "".join(f'       <div id="{sid}-rg{i}" class="{sid}-ring"></div>\n' for i in range(3))
             + f'       <div id="{sid}-cav" class="{sid}-cav">A</div>\n'
             f'       <div class="{sid}-btn" style="left:96px;top:820px" data-layout-allow-safe-zone="true"></div>'
             f'<div class="{sid}-btn" style="left:{SW // 2 - 55}px;top:820px"></div>'
             f'<div id="{sid}-end" class="{sid}-btn" style="left:{SW - 206}px;top:820px;background:#f15c6d"></div>\n'
             f'      </div>\n')
    html += phone_close()

    js = f'  tl.fromTo("#{sid}-phone",{{y:900}},{{y:0,duration:0.6,ease:"expo.out"}},{t_in});\n'
    # ringing pulses
    for i in range(3):
        js += f'  tl.set("#{sid}-rg{i}",{{scale:1,opacity:0}},0);\n'
        js += (f'  tl.fromTo("#{sid}-rg{i}",{{scale:1,opacity:0.7}},{{scale:1.9,opacity:0,duration:1.2,ease:"sine.out",repeat:1}},'
               f'{r(t_in + 0.2 + i * 0.4)});\n')
    js += f'  tl.set("#{sid}-cav",{{scale:1}},0);\n'
    js += f'  tl.to("#{sid}-cav",{{scale:1.06,duration:0.4,ease:"sine.inOut",repeat:3,yoyo:true}},{r(t_in + 0.2)});\n'
    for k in range(3):
        js += (f'  tl.set("#{sid}-cd2",{{opacity:0}},{r(t_in + k * 0.6)});\n  tl.set("#{sid}-cd3",{{opacity:0}},{r(t_in + k * 0.6)});\n'
               f'  tl.set("#{sid}-cd2",{{opacity:1}},{r(t_in + k * 0.6 + 0.2)});\n  tl.set("#{sid}-cd3",{{opacity:1}},{r(t_in + k * 0.6 + 0.4)});\n')
    t_fail = t_flip - 0.55
    js += (f'  tl.set("#{sid}-ca",{{opacity:1}},0);\n  tl.set("#{sid}-ca",{{opacity:0}},{r(t_fail)});\n'
           f'  tl.set("#{sid}-cx",{{opacity:0}},0);\n  tl.set("#{sid}-cx",{{opacity:1}},{r(t_fail)});\n'
           f'  tl.fromTo("#{sid}-cx",{{x:0}},{{x:12,duration:0.05,repeat:5,yoyo:true,ease:"none"}},{r(t_fail)});\n'
           f'  tl.fromTo("#{sid}-end",{{scale:1}},{{scale:0.85,duration:0.1,yoyo:true,repeat:1}},{r(t_fail - 0.12)});\n'
           f'  tl.fromTo("#{sid}-call",{{yPercent:0}},{{yPercent:-100,duration:0.45,ease:"power3.in"}},{r(t_flip - 0.45)});\n')
    t = {"fail": t_fail, "flip": t_flip}
    js += pop_in(f"#{sid}-mc", t_flip + 0.05, 0)
    for i in range(3):
        tb = t_flip + 0.45 + i * 0.6
        js += pop_in(f"#{sid}-o{i + 1}", tb)
        t[f"o{i + 1}"] = tb
    for n, tt in ((2, t_flip + 0.75), (3, t_flip + 1.35)):
        js += (f'  tl.set("#{sid}-n{n}",{{display:"none"}},0);\n'
               f'  tl.set("#{sid}-n{n - 1}",{{display:"none"}},{r(tt)});\n  tl.set("#{sid}-n{n}",{{display:"inline"}},{r(tt)});\n'
               f'  tl.to("#{sid}-mc",{{scale:1.06,duration:0.1,yoyo:true,repeat:1}},{r(tt)});\n')
        t[f"n{n}"] = tt
    return css, html, js, t


# ------------------------------------------------------------------ s3: notifications
NOTIF_CSS = """
.ID-nt{position:absolute;left:130px;width:750px;height:132px;border-radius:30px;background:rgba(242,242,244,.95);
  box-shadow:0 18px 40px rgba(0,0,0,.45);font-family:'Inter',sans-serif;color:#111}
.ID-ni{position:absolute;left:24px;top:28px;width:76px;height:76px;border-radius:18px;color:#fff;font-size:36px;font-weight:800;
  line-height:76px;text-align:center}
.ID-na{position:absolute;left:122px;top:20px;font-size:22px;font-weight:600;color:#6b6b70;letter-spacing:.04em;white-space:nowrap}
.ID-nh{position:absolute;left:122px;top:50px;font-size:31px;font-weight:700;white-space:nowrap}
.ID-nb{position:absolute;left:122px;top:88px;font-size:28px;color:#333;white-space:nowrap}
.ID-nw{position:absolute;right:26px;top:20px;font-size:22px;color:#6b6b70}
"""


def notif_stack(sid, items, top=300, gap=146):
    css = NOTIF_CSS.replace("ID", sid)
    html, js = "", ""
    for i, (t, col, letter, app, head, body) in enumerate(items):
        html += (f'    <div id="{sid}-n{i}" class="{sid}-nt" style="top:{top + i * gap}px">'
                 f'<div class="{sid}-ni" style="background:{col}">{letter}</div><div class="{sid}-na">{app}</div>'
                 f'<div class="{sid}-nw">sekarang</div><div class="{sid}-nh">{head}</div><div class="{sid}-nb">{body}</div></div>\n')
        js += (f'  tl.fromTo("#{sid}-n{i}",{{opacity:0,y:-90,scale:0.94}},{{opacity:1,y:0,scale:1,duration:0.45,ease:"back.out(1.5)"}},{r(t)});\n'
               f'  tl.fromTo("#{sid}-n{i}",{{x:0}},{{x:7,duration:0.04,repeat:7,yoyo:true,ease:"none"}},{r(t + 0.45)});\n')
    return css, html, js


# ------------------------------------------------------------------ s2: shutter + polaroid
def polaroid_scene(sid, t_snap):
    css = f"""
#{sid}-bgb{{position:absolute;left:0;top:0;width:1080px;height:1920px}}
.{sid}-vf{{position:absolute;width:90px;height:90px;border-color:#fff;border-style:solid;opacity:.9}}
#{sid}-focus{{position:absolute;left:390px;top:560px;width:300px;height:300px;border:4px solid {Y}}}
#{sid}-flash{{position:absolute;inset:0;background:#fff;opacity:0}}
#{sid}-pol{{position:absolute;left:230px;top:680px;width:620px;height:560px;background:#f4f1ea;
  box-shadow:0 34px 70px rgba(0,0,0,.6)}}
#{sid}-pimg{{position:absolute;left:20px;top:20px;width:580px;height:450px;object-fit:cover}}
#{sid}-dev{{position:absolute;left:20px;top:20px;width:580px;height:450px;background:#e9e4d8}}
#{sid}-pol2{{position:absolute;left:170px;top:720px;width:620px;height:560px;background:#e9e5dc;box-shadow:0 20px 50px rgba(0,0,0,.5)}}
#{sid}-p2img{{position:absolute;left:20px;top:20px;width:580px;height:450px;object-fit:cover;filter:saturate(.8)}}
#{sid}-rec{{position:absolute;left:150px;top:300px;font-family:'Inter',sans-serif;font-weight:700;font-size:30px;color:#fff;
  letter-spacing:.08em}}
"""
    vf = ""
    for i, (x, y, bw) in enumerate([(120, 250, "5px 0 0 5px"), (870, 250, "5px 5px 0 0"),
                                     (120, 1180, "0 0 5px 5px"), (870, 1180, "0 5px 5px 0")]):
        vf += f'    <div class="{sid}-vf" style="left:{x}px;top:{y}px;border-width:{bw}"></div>\n'
    html = (f'    <div id="{sid}-vfw" class="clip" data-start="0" data-duration="{r(t_snap + 0.05)}" style="position:absolute;inset:0">\n'
            f'{vf}    <div id="{sid}-focus"></div>\n'
            f'    <div id="{sid}-rec" data-layout-allow-safe-zone="true">&#9679; FOTO</div>\n    </div>\n'
            f'    <img id="{sid}-bgb" class="clip" data-start="{r(t_snap)}" data-duration="9" src="assets/img/s2-blur.jpg" alt="" />\n'
            f'    <div id="{sid}-pol2" class="clip" data-start="{r(t_snap)}" data-duration="9"><img id="{sid}-p2img" src="assets/img/s1.jpg" alt="" /></div>\n'
            f'    <div id="{sid}-pol" class="clip" data-start="{r(t_snap)}" data-duration="9"><img id="{sid}-pimg" src="assets/img/s2.jpg" alt="" />'
            f'<div id="{sid}-dev"></div></div>\n'
            f'    <div id="{sid}-flash"></div>\n')
    js = (f'  tl.fromTo("#{sid}-focus",{{scale:1.8,opacity:0}},{{scale:1,opacity:1,duration:0.3,ease:"power3.out"}},0.05);\n'
          f'  tl.fromTo("#{sid}-focus",{{borderColor:"#ffffff"}},{{borderColor:"{Y}",duration:0.01}},0.36);\n'
          f'  tl.fromTo("#{sid}-flash",{{opacity:0}},{{opacity:1,duration:0.06,ease:"none"}},{r(t_snap - 0.04)});\n'
          f'  tl.to("#{sid}-flash",{{opacity:0,duration:0.45,ease:"power2.out"}},{r(t_snap + 0.04)});\n'
          f'  tl.fromTo("#{sid}-bgb",{{scale:1.08}},{{scale:1,duration:3.5,ease:"sine.out"}},{r(t_snap)});\n'
          f'  tl.fromTo("#{sid}-pol",{{y:-260,rotation:-14,scale:1.25}},{{y:0,rotation:-3,scale:1,duration:0.7,ease:"back.out(1.3)"}},{r(t_snap + 0.05)});\n'
          f'  tl.fromTo("#{sid}-pol2",{{x:-400,rotation:-20,opacity:0}},{{x:0,rotation:6,opacity:1,duration:0.8,ease:"power3.out"}},{r(t_snap + 0.15)});\n'
          f'  tl.fromTo("#{sid}-dev",{{opacity:1}},{{opacity:0,duration:1.3,ease:"sine.inOut"}},{r(t_snap + 0.35)});\n'
          f'  tl.to("#{sid}-pol",{{rotation:-1,y:-12,duration:2.4,ease:"sine.inOut"}},{r(t_snap + 0.8)});\n')
    return css, html, js


# ------------------------------------------------------------------ s8: notes-app planner
def planner(sid, t0, items, until, title="Rancangan hidup"):
    css = f"""
#{sid}-note{{position:absolute;left:130px;top:296px;width:750px;height:560px;border-radius:34px;background:#fffdf4;
  box-shadow:0 30px 70px rgba(0,0,0,.55);font-family:'Inter',sans-serif;color:#1d1d1f}}
.{sid}-nti{{position:absolute;left:44px;top:34px;font-size:46px;font-weight:800;white-space:nowrap}}
.{sid}-it{{position:absolute;left:44px;height:84px;font-size:38px;line-height:84px;white-space:nowrap}}
.{sid}-bx{{display:inline-block;width:40px;height:40px;border:4px solid #c7a400;border-radius:50%;vertical-align:-8px;margin-right:22px}}
.{sid}-yr{{display:inline-block;width:150px;font-weight:700;color:#8a7400}}
.{sid}-ln{{position:absolute;left:44px;right:44px;height:2px;background:#eee6c8}}
"""
    html = (f'    <div id="{sid}-note" class="clip" data-start="0" data-duration="{r(until)}">\n'
            f'     <div class="{sid}-nti">{title}</div>\n')
    js = f'  tl.fromTo("#{sid}-note",{{y:120,opacity:0,rotation:2}},{{y:0,opacity:1,rotation:0,duration:0.55,ease:"expo.out"}},{t0});\n'
    for i, (t, yr, txt, red) in enumerate(items):
        top = 124 + i * 100
        col = ' style="color:#d93a3a"' if red else ""
        html += (f'     <div class="{sid}-ln" style="top:{top + 92}px"></div>\n'
                 f'     <div id="{sid}-it{i}" class="{sid}-it" style="top:{top}px"><span class="{sid}-bx"></span>'
                 f'<span class="{sid}-yr"{col}>{yr}</span><span id="{sid}-tx{i}"{col}>{txt}</span></div>\n')
        js += (f'  tl.fromTo("#{sid}-it{i}",{{opacity:0,x:-30}},{{opacity:1,x:0,duration:0.25,ease:"power3.out"}},{r(t)});\n'
               f'  tl.fromTo("#{sid}-tx{i}",{{clipPath:"inset(-20% 100% -20% 0)"}},{{clipPath:"inset(-20% 0% -20% 0)",duration:0.4,ease:"none"}},{r(t + 0.1)});\n')
    html += '    </div>\n'
    return css, html, js


# ------------------------------------------------------------------ s9: vector hourglass
def hourglass(sid, t_flip, dur, x=395, y=800, w=290, h=468):
    css = f"#{sid}-hg{{position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px}}\n"
    # coordinates in a 260x420 box
    glass = "M40 30 C40 140 120 170 124 210 C120 250 40 280 40 390 L220 390 C220 280 140 250 136 210 C140 170 220 140 220 30 Z"
    html = (f'    <svg id="{sid}-hg" viewBox="0 0 260 420">\n'
            f'     <defs><clipPath id="{sid}-ct"><rect id="{sid}-ctr" x="0" y="70" width="260" height="140" /></clipPath>\n'
            f'      <clipPath id="{sid}-gl"><path d="{glass}" /></clipPath></defs>\n'
            f'     <path d="{glass}" fill="rgba(255,255,255,.08)" />\n'
            f'     <g clip-path="url(#{sid}-gl)"><g clip-path="url(#{sid}-ct)"><rect x="0" y="0" width="260" height="210" fill="{Y}" /></g>\n'
            f'      <path id="{sid}-pile" d="M30 392 L230 392 L230 380 C190 372 160 300 130 290 C100 300 70 372 30 380 Z" fill="{Y}" />\n'
            f'      <line id="{sid}-stream" x1="130" y1="206" x2="130" y2="392" stroke="{Y}" stroke-width="5" stroke-dasharray="10 8" /></g>\n'
            f'     <path d="{glass}" fill="none" stroke="rgba(255,255,255,.85)" stroke-width="5" />\n'
            f'     <rect x="14" y="8" width="232" height="24" rx="8" fill="#8a5a2b" /><rect x="14" y="388" width="232" height="24" rx="8" fill="#8a5a2b" />\n'
            f'     <rect x="22" y="30" width="10" height="360" fill="#6b4320" /><rect x="228" y="30" width="10" height="360" fill="#6b4320" />\n'
            f'    </svg>\n')
    flow = dur - t_flip - 0.9
    js = (f'  tl.fromTo("#{sid}-hg",{{rotation:180,scale:0.7,opacity:0}},{{rotation:0,scale:1,opacity:1,duration:0.9,ease:"power3.inOut"}},{t_flip});\n'
          f'  tl.fromTo("#{sid}-ctr",{{attr:{{y:70,height:140}}}},{{attr:{{y:200,height:10}},duration:{r(flow)},ease:"none"}},{r(t_flip + 0.9)});\n'
          f'  tl.fromTo("#{sid}-pile",{{scaleY:0.05}},{{scaleY:1,transformOrigin:"50% 100%",duration:{r(flow)},ease:"sine.out"}},{r(t_flip + 0.9)});\n'
          f'  tl.fromTo("#{sid}-stream",{{opacity:0}},{{opacity:1,duration:0.1}},{r(t_flip + 0.9)});\n'
          f'  tl.fromTo("#{sid}-stream",{{strokeDashoffset:0}},{{strokeDashoffset:-180,duration:{r(flow)},ease:"none"}},{r(t_flip + 0.9)});\n')
    return css, html, js
