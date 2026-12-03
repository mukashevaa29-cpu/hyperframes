"""Episode 26 — How does it feel? When a single drop of water breaks your mind (described by an Italian lawyer in the 1500s; the 'Chinese' name came from Houdini)."""
import math, os, random, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../kit"))
from lib import *  # noqa

ep = Episode(__file__)
W, WE, cut = ep.W, ep.WE, ep.cut
GOLD = "#E8B040"
WATER, WATER_CORE = "#4FB8FF", "#D6F0FF"
HX, HY = 660, 1208          # top of the head (forehead) when lying on the table
BX, BY = 660, 880           # where a drop leaves the bucket
DROP = "M 0 -26 C 10 -8 15 2 15 9 A 15 15 0 0 1 -15 9 C -15 2 -10 -8 0 -26 Z"
PARCH = "#d9c59a"


def drop_svg(gid, x, y, s=1.0):
    return (f'<g id="{gid}" opacity="0"><g transform="translate({x},{y}) scale({s})">'
            f'<path d="{DROP}" fill="{WATER}" stroke="{WATER_CORE}" stroke-width="3" filter="url(#glowB)"/></g></g>')


def splash_svg(gid, x, y, s=1.0):
    bits = "".join(line(math.cos(a) * 18, -math.sin(a) * 12, math.cos(a) * 44, -math.sin(a) * 34, WATER_CORE, 4) for a in (0.35, 1.0, 1.57, 2.14, 2.8))
    return (f'<g id="{gid}" opacity="0"><g transform="translate({x},{y}) scale({s})"><g filter="url(#glowB)">'
            f'<ellipse cx="0" cy="0" rx="34" ry="9" fill="none" stroke="{WATER}" stroke-width="5"/>{bits}</g></g></g>')


def drop(gid, t_land, dy, fall=0.3, vol=0.8, flinch=None):
    """a drop '{gid}-d' falls dy px and lands at t_land; '{gid}-sp' splashes."""
    t0 = t_land - fall
    ep.js(f'tl.fromTo("#{gid}-d",{{y:0,opacity:1}},{{y:{dy},duration:{fall:.3f},ease:"power2.in",immediateRender:false}},{t0:.3f});')
    ep.js(f'tl.set("#{gid}-d",{{opacity:0}},{t_land:.3f});')
    ep.js(f'tl.fromTo("#{gid}-sp",{{scale:0.3,opacity:1,transformOrigin:"50% 50%"}},{{scale:1.5,opacity:0,duration:0.38,ease:"power2.out",immediateRender:false}},{t_land:.3f});')
    if flinch:
        ep.js(f'tl.fromTo("{flinch}",{{y:5}},{{y:0,duration:0.22,ease:"power2.out",immediateRender:false}},{t_land:.3f});')
    ep.cue("water_drop.mp3", t_land - 0.03, vol)


def table():
    top = glow(N("M 100 1336 L 820 1336 L 820 1362 L 100 1362 Z", fill="#1a120c", red="#8a6a4a", core="#d8c0a0", sw=10, cw=3)
               + N("M 150 1362 L 150 1700 M 770 1362 L 770 1700", fill="none", red="#8a6a4a", core="#d8c0a0", sw=10, cw=3), f="glowStone")
    return top + hline(1700, sw=8, cw=3)


def straps(gid):
    out = ""
    for k, (x, y0, y1) in enumerate(((268, 1206, 1318), (480, 1176, 1342), (632, 1192, 1342))):
        out += f'<rect id="{gid}-st{k}" class="{gid}-st" x="{x - 10}" y="{y0}" width="20" height="{y1 - y0}" rx="6" fill="{GOLD}" stroke="#FFE08A" stroke-width="3"/>'
    return f'<g filter="url(#glowG)">{out}</g>'


def bucket(gid):
    body = N("M 575 700 L 745 700 L 725 860 L 595 860 Z", fill="#151314", red="#8a837e", core="#d8d2cc", sw=10, cw=3)
    bands = line(582, 745, 738, 745, "#8a837e", 5) + line(590, 815, 730, 815, "#8a837e", 5)
    handle = f'<path d="M 580 702 Q 660 610 740 702" fill="none" stroke="#d8d2cc" stroke-width="5"/>'
    beam = line(300, 630, 1000, 630, "#8a6a4a", 14) + line(660, 630, 660, 656, "#d8c0a0", 4)
    spout = f'<circle cx="{BX}" cy="864" r="6" fill="{WATER}"/>'
    return f'<g id="{gid}-bk">' + glow(beam, f="glowStone") + glow(body + bands + handle, f="glowStone") + spout + '</g>'


def rig(gid, with_bucket=True, with_straps=True, wet=0.0):
    you = f'<g id="{gid}-you"><g transform="translate(160,1260) rotate(90)">{mascot(gid + "-m", 0, 0, 0.9)}</g></g>'
    wet_svg = f'<ellipse id="{gid}-wet" cx="{HX}" cy="{HY + 2}" rx="30" ry="9" fill="#FF3B36" opacity="{wet}" filter="url(#glow)"/>'
    return (table() + you + wet_svg + (straps(gid) if with_straps else "") + (bucket(gid) if with_bucket else "")
            + drop_svg(gid + "-d", BX, BY) + splash_svg(gid + "-sp", HX, HY))


def rig_drop(gid, t_land, vol=0.8):
    drop(gid, t_land, HY - BY - 8, 0.3, vol, flinch=f"#{gid}-you")


def face(gid, cy=1250):
    veins = "".join(f'<path d="M {540 + sx * 60} {cy - 60} q {sx * 14} 8 {sx * 26} -2" fill="none" stroke="#C2181E" stroke-width="3"/>' for sx in (-1, 1))
    return (f'<g id="{gid}-face"><ellipse cx="540" cy="{cy}" rx="280" ry="340" fill="#2A2426" stroke="{RED}" stroke-width="16" filter="url(#glow)"/>'
            + "".join(f'<ellipse cx="{540 + sx * 115}" cy="{cy - 60}" rx="72" ry="56" fill="#ECE6E5"/><circle cx="{540 + sx * 115}" cy="{cy - 60}" r="30" fill="#D32620"/><circle cx="{540 + sx * 115}" cy="{cy - 60}" r="12" fill="#160404"/>' for sx in (-1, 1))
            + veins + f'<ellipse cx="540" cy="{cy + 160}" rx="40" ry="20" fill="#0a0505" stroke="{CORE}" stroke-width="5"/>'
            + f'<g filter="url(#glowG)"><path d="M 268 {cy - 170} Q 540 {cy - 230} 812 {cy - 170}" fill="none" stroke="{GOLD}" stroke-width="22"/></g>'
            + f'<ellipse id="{gid}-wet" cx="540" cy="{cy - 336}" rx="40" ry="12" fill="#FF3B36" opacity="0.6" filter="url(#glow)"/></g>')


def parchment(gid, y0=700, y1=1560):
    return (f'<g id="{gid}-p"><rect x="190" y="{y0}" width="700" height="{y1 - y0}" rx="14" fill="{PARCH}" stroke="#8a6a4a" stroke-width="10"/>'
            f'<rect x="215" y="{y0 + 25}" width="650" height="{y1 - y0 - 50}" fill="none" stroke="#b89a6a" stroke-width="3"/></g>')


def scribbles(cls, y0, n, x0=260, x1=820, seed=1):
    r = random.Random(seed)
    out = ""
    for k in range(n):
        y = y0 + k * 64
        xe = x1 - r.uniform(0, 140)
        pts = " ".join(f"Q {x0 + (j + 0.5) * 30:.0f} {y + r.choice([-12, 12])} {x0 + (j + 1) * 30:.0f} {y}" for j in range(int((xe - x0) / 30)))
        out += f'<path class="{cls}" d="M {x0} {y} {pts}" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1" fill="none" stroke="#3a2a1a" stroke-width="5" stroke-linecap="round"/>'
    return out


# ---------------------------------------------------------------- S01 cold open: close on the forehead, drops at random
s, e = 0.0, cut(13)
ep.scene("s01", s, e, rig("r1", wet=0.5), origin="61% 25%", custom_cam=True)
ep.js(f'tl.fromTo("#s01-cam",{{scale:1.2}},{{scale:1.32,duration:{e:.3f},ease:"none",immediateRender:false}},0);')
for t in (0.35, 1.05, W(9) + 0.05):
    rig_drop("r1", t, 0.75)
rig_drop("r1", W(12) + 0.12, 1.0)
ep.flash(W(12) + 0.12, 0.45, 0.35)
ep.shake("#s01-shake", W(12) + 0.12, 0.3, 12)
ep.cue("cave_drip.mp3", 0, 0.55)
ep.floor(0, 0.0, 0.0, 0.01)

# ---------------------------------------------------------------- S02 Italy, the 1500s — a lawyer describes a strange new torture
s, e = cut(13), cut(23)
icon = f'<g id="s02-ic"><g transform="translate(540,1430) scale(2.4)"><path d="{DROP}" fill="{WATER}" stroke="#1a3a5a" stroke-width="2"/></g></g>'
html = ('<div class="lbl" id="s02-l" style="top:640px;color:#FFE08A;font-size:50px;">ITALY</div>'
        '<div class="num" id="s02-y" style="top:770px;font-size:150px;color:#3a2a1a;text-shadow:none;">1500s</div>')
ep.scene("s02", s, e, parchment("s02") + scribbles("s02-w", 1000, 5) + icon, html, origin="50% 58%", drift=0.02)
ep.pop("#s02-l", W(13) - 0.05, 0.2, 1.4, "power3.out")
ep.pop("#s02-y", W(15) - 0.05, 0.2, 1.6, "power3.out")
ep.js(f'tl.to(".s02-w",{{strokeDashoffset:0,duration:0.5,stagger:0.3,ease:"none"}},{W(17):.3f});')
ep.pop("#s02-ic", W(22), 0.25, 0.0)
ep.cue("scratch_wood.mp3", W(17), 0.35)
ep.cue("water_drop.mp3", W(22), 0.7)
ep.floor(s, 0.0, 0.0)

# ---------------------------------------------------------------- S03 strapped to a table — you can't move your head
s, e = cut(23), cut(33)
ep.scene("s03", s, e, rig("r3", with_bucket=False), origin="50% 64%", drift=0.025)
ep.js(f'tl.fromTo(".r3-st",{{scaleY:0,opacity:0,transformOrigin:"50% 100%"}},{{scaleY:1,opacity:1,duration:0.14,stagger:0.18,ease:"power3.out",immediateRender:false}},{W(24) - 0.05:.3f});')
ep.js('gsap.set(".r3-st",{opacity:0});')
for k in range(3):
    ep.cue("rope_snap.mp3", W(24) - 0.02 + k * 0.18, 0.3)
t, a = W(29), 7
while t < WE(32):
    ep.rot("#r3-m-head", t, 0.12, a, "power2.out", about="0,-492")
    t, a = t + 0.16, -a
ep.rot("#r3-m-head", t, 0.12, 0, "power2.out", about="0,-492")
ep.js(f'tl.fromTo("#r3-st2",{{attr:{{fill:"#FF3B36"}}}},{{attr:{{fill:"{GOLD}"}},duration:0.9,ease:"power1.out",immediateRender:false}},{W(30):.3f});')
ep.cue("wood_creak.mp3", W(29), 0.5)
ep.floor(s, 0.0, 0.0)

# ---------------------------------------------------------------- S04 above your forehead hangs a bucket
s, e = cut(33), cut(39)
aim = (f'<path id="s04-aim" d="M {BX} 880 L {HX} {HY - 14}" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1" fill="none" stroke="{WATER_CORE}" stroke-width="5"/>'
       f'<circle id="s04-x" cx="{HX}" cy="{HY}" r="34" fill="none" stroke="#FF3B36" stroke-width="5" filter="url(#glow)"/>')
ep.scene("s04", s, e, rig("r4") + aim, origin="61% 50%", drift=0.03)
ep.js(f'tl.fromTo("#r4-bk",{{y:-520}},{{y:0,duration:0.45,ease:"bounce.out",immediateRender:false}},{W(33) - 0.05:.3f});')
ep.js('gsap.set("#r4-bk",{y:-520});')
ep.js(f'tl.to("#s04-aim",{{strokeDashoffset:0,duration:0.4,ease:"power1.inOut"}},{W(35):.3f});')
ep.pop("#s04-x", W(35) + 0.3, 0.2, 2.0, "power3.out")
ep.cue("wood_creak.mp3", W(33) + 0.2, 0.7)
ep.cue("lid_knock.mp3", W(33) + 0.35, 0.35)
ep.floor(s, 0.0, 0.0)

# ---------------------------------------------------------------- S05 every few seconds, a single drop falls
s, e = cut(39), cut(46)
ep.scene("s05", s, e, rig("r5", wet=0.25), origin="61% 58%", drift=0.04)
rig_drop("r5", W(41) + 0.15, 0.8)
rig_drop("r5", W(45) + 0.12, 0.9)
ep.js(f'tl.to("#r5-wet",{{opacity:0.45,duration:0.3}},{W(45) + 0.12:.3f});')
ep.floor(s, 0.0, 0.0)

# ---------------------------------------------------------------- S06 at first it's nothing — just cold water
s, e = cut(46), cut(53)
skin = (f'<ellipse cx="540" cy="1990" rx="760" ry="620" fill="#2A2426" stroke="{RED}" stroke-width="18" filter="url(#glow)"/>'
        f'<ellipse cx="540" cy="1990" rx="760" ry="620" fill="none" stroke="{CORE}" stroke-width="5" opacity="0.7"/>')
html = ('<div class="num" id="s06-n" style="top:820px;font-size:150px;color:#8FD4FF;text-shadow:0 0 18px rgba(79,184,255,.9);">0.05 ML</div>'
        '<div class="lbl" id="s06-l" style="top:985px;">ONE DROP</div>')
ep.scene("s06", s, e, skin + drop_svg("s06-d", 540, 640, 3.2) + splash_svg("s06-sp", 540, 1372, 3.0), html, origin="50% 62%", drift=0.02)
drop("s06", W(49) + 0.1, 1372 - 640 - 30, 0.45, 0.9)
ep.pop("#s06-n", W(49) + 0.15, 0.2, 1.4, "power3.out")
ep.show("#s06-l", W(50), 0.25)
ep.floor(s, 0.0, 0.0)

# ---------------------------------------------------------------- S07 then you start waiting for the next one
s, e = cut(53), cut(61)
hang = f'<g id="s07-hang"><g transform="translate({BX},{BY - 4})"><path d="{DROP}" fill="{WATER}" stroke="{WATER_CORE}" stroke-width="3" filter="url(#glowB)"/></g></g>'
html = '<div class="num" id="s07-q" style="top:760px;left:60px;width:420px;font-size:240px;color:#FFE08A;text-shadow:0 0 24px rgba(232,176,64,.9);">?</div>'
ep.scene("s07", s, e, rig("r7", wet=0.45) + hang, html, origin="61% 55%", drift=0.05)
ep.js(f'tl.fromTo("#s07-hang",{{scale:0.25,transformOrigin:"50% 0%"}},{{scale:1.15,transformOrigin:"50% 0%",duration:{e - s:.3f},ease:"power1.in",immediateRender:false}},{s:.3f});')
ep.js(f'gsap.set("#s07-hang",{{scale:0.25,transformOrigin:"50% 0%"}});')
ep.pop("#s07-q", W(56), 0.25, 0.4, "back.out(3)")
t = s + 0.2
while t < e - 0.3:
    ep.cue("heart.wav", t, 0.6)
    t += 0.62
ep.floor(s, 0.3, 0.0)

# ---------------------------------------------------------------- S08 sometimes fast — sometimes not at all
s, e = cut(61), cut(71)
X0, X1, BASE = 110, 970, 1160
lands = [W(61) + 0.3, W(63) + 0.05, W(64), W(64) + 0.32]
xs = [X0 + (t - s) / (e - s) * (X1 - X0) for t in lands]
spikes = ""
for k, x in enumerate(xs):
    spikes += (f'<g id="s08-k{k}" opacity="0">' + line(x, BASE, x, BASE - 190, WATER, 10) + line(x, BASE, x, BASE - 190, WATER_CORE, 3)
               + f'<g transform="translate({x:.0f},{BASE - 240}) scale(1.4)"><path d="{DROP}" fill="{WATER}"/></g></g>')
strip = line(X0, BASE, X1, BASE, "#6a6464", 6) + spikes
cursor = f'<g id="s08-c">' + line(X0, BASE - 260, X0, BASE + 60, RED, 8) + line(X0, BASE - 260, X0, BASE + 60, CORE, 2) + '</g>'
gapx = (xs[-1] + X1) / 2
html = (f'<div class="num" id="s08-f" style="top:1230px;left:{xs[1] - 200:.0f}px;width:400px;font-size:70px;color:#8FD4FF;text-shadow:0 0 14px rgba(79,184,255,.9);">FAST</div>'
        f'<div class="num" id="s08-n" style="top:{BASE - 150}px;left:{gapx - 200:.0f}px;width:400px;font-size:90px;color:#BDB5B5;text-shadow:none;">. . .</div>')
ep.scene("s08", s, e, strip + cursor, html, origin="50% 58%", drift=0.01)
ep.js(f'tl.fromTo("#s08-c",{{x:0}},{{x:{X1 - X0},duration:{e - s:.3f},ease:"none",immediateRender:false}},{s:.3f});')
for k, t in enumerate(lands):
    ep.js(f'tl.fromTo("#s08-k{k}",{{opacity:1,scaleY:0,transformOrigin:"50% 100%"}},{{scaleY:1,duration:0.12,ease:"back.out(3)",immediateRender:false}},{t:.3f});')
    ep.js(f'tl.set("#s08-k{k}",{{opacity:0}},0);')
    ep.cue("water_drop.mp3", t - 0.02, 0.8)
ep.pop("#s08-f", W(64), 0.2, 1.4, "power3.out")
ep.show("#s08-n", W(68), 0.4)
ep.floor(s, 0.0, 0.0)

# ---------------------------------------------------------------- S09 you can't predict it
s, e = cut(71), cut(75)
vals = ["3s", "11s", "1s", "40s", "2s", "19s", "?"]
html = '<div class="lbl" style="top:760px;font-size:44px;">NEXT DROP IN</div>' + "".join(
    f'<div class="num" id="s09-n{k}" style="top:860px;font-size:250px;{"color:#FFE08A;text-shadow:0 0 24px rgba(232,176,64,.9);" if v == "?" else "color:#8FD4FF;text-shadow:0 0 18px rgba(79,184,255,.9);"}">{v}</div>' for k, v in enumerate(vals))
ep.scene("s09", s, e, "", html, origin="50% 50%")
step = (W(73) - s) / (len(vals) - 1)
for k in range(len(vals)):
    ep.js(f'tl.set("#s09-n{k}",{{opacity:0}},0);')
    ep.js(f'tl.set("#s09-n{k}",{{opacity:1}},{s + k * step:.3f});')
    if k < len(vals) - 1:
        ep.js(f'tl.set("#s09-n{k}",{{opacity:0}},{s + (k + 1) * step:.3f});')
        ep.cue("tick.wav", s + k * step, 0.5)
ep.pop("#s09-n6", W(73), 0.2, 1.8, "power3.out")
ep.cue("impact-bass-2.mp3", W(73), 0.5)
ep.floor(s, 0.2, 0.0)

# ---------------------------------------------------------------- S10 your whole mind shrinks to one spot on your forehead
s, e = cut(75), cut(85)
SPX, SPY = 540, 1180
br = f'<g id="s10-br" transform="translate({SPX} {SPY}) scale(1) translate(-540 -1000)">{brain(540, 1000)}</g>'
spot = f'<circle id="s10-dot" cx="{SPX}" cy="{SPY}" r="34" fill="#FF3B36" filter="url(#glow)"/>'
vig = f'<circle id="s10-v" cx="{SPX}" cy="{SPY}" r="2600" fill="none" stroke="#000" stroke-width="2000"/>'
ep.scene("s10", s, e, br + spot + vig + drop_svg("s10-d", SPX, 700, 1.6) + splash_svg("s10-sp", SPX, SPY - 20, 1.4), origin="50% 61%", drift=0.03)
ep.js(f'tl.to("#s10-br",{{attr:{{transform:"translate({SPX} {SPY}) scale(0.03) translate(-540 -1000)"}},duration:{W(81) - W(76):.3f},ease:"power2.in"}},{W(76):.3f});')
ep.js(f'tl.to("#s10-v",{{attr:{{r:1260}},duration:{W(81) - W(76):.3f},ease:"power2.in"}},{W(76):.3f});')
ep.pop("#s10-dot", W(80), 0.2, 3.0, "power3.out")
drop("s10", W(81) + 0.1, SPY - 700 - 40, 0.35, 0.9)
drop("s10", WE(84) - 0.05, SPY - 700 - 40, 0.3, 0.9)
ep.cue("tinnitus.mp3", W(77), 0.25)
ep.floor(s, 0.3, 0.2)

# ---------------------------------------------------------------- S11 you can't sleep, you can't think
s, e = cut(85), cut(91)
ep.scene("s11", s, e, face("s11") + drop_svg("s11-d", 540, 640, 1.6) + splash_svg("s11-sp", 540, 908, 1.4), origin="50% 55%", drift=0.04)
for t in (W(86) + 0.1, W(87) + 0.25, W(89) + 0.05, WE(90) - 0.05):
    drop("s11", t, 908 - 640 - 30, 0.25, 0.85, flinch="#s11-face")
r11 = random.Random(11)
for k in range(int((e - s) / 0.1)):
    ep.js(f'tl.set("#s11-cam",{{x:{r11.uniform(-4, 4):.0f}}},{s + k * 0.1:.3f});')
ep.cue("tinnitus.mp3", s, 0.2)
ep.floor(s, 0.35, 0.0)

# ---------------------------------------------------------------- S12 every drop feels like a hammer
s, e = cut(91), cut(97)
PV = (1020, 1250)
ham = (f'<g id="s12-h" transform="rotate(40 {PV[0]} {PV[1]})"><g transform="translate({PV[0]} {PV[1]}) rotate(-48)">'
       + glow(N("M -14 0 L 14 0 L 14 -600 L -14 -600 Z", fill="#1a120c", red="#8a6a4a", core="#d8c0a0", sw=8, cw=3), f="glowStone")
       + glow(N("M -120 -700 L 120 -700 L 120 -600 L -120 -600 Z", fill="#151314", red="#8a837e", core="#d8d2cc", sw=10, cw=3), f="glowStone")
       + '</g></g>')
ep.scene("s12", s, e, face("s12") + drop_svg("s12-d", 540, 640, 1.6) + splash_svg("s12-sp", 540, 908, 1.4) + ham, origin="50% 55%", drift=0.03)
for t in (W(92) + 0.08, W(96) + 0.1):
    ep.js(f'tl.to("#s12-h",{{attr:{{transform:"rotate(0 {PV[0]} {PV[1]})"}},duration:0.12,ease:"power4.in"}},{t - 0.12:.3f});')
    ep.js(f'tl.to("#s12-h",{{attr:{{transform:"rotate(40 {PV[0]} {PV[1]})"}},duration:0.4,ease:"power2.out"}},{t + 0.12:.3f});')
    drop("s12", t, 908 - 640 - 30, 0.25, 0.9)
    ep.shake("#s12-shake", t, 0.3, 18)
    ep.flash(t, 0.55, 0.35)
    ep.cue("impact-bass-1.mp3", t, 0.7)
    ep.cue("bone_crack.mp3", t, 0.3)
ep.floor(s, 0.3, 0.5)

# ---------------------------------------------------------------- S13 after hours you'd confess to anything — just to make it stop
s, e = cut(97), cut(108)
stamp = (f'<g id="s13-st"><rect x="230" y="1150" width="620" height="200" fill="none" stroke="#C2181E" stroke-width="14" transform="rotate(-9 540 1250)"/></g>')
html = ('<div class="num" id="s13-c" style="top:1185px;font-size:110px;color:#C2181E;text-shadow:none;transform:rotate(-9deg);">I CONFESS</div>'
        '<div class="num" id="s13-stop" style="top:1600px;font-size:150px;color:#F5F5F5;text-shadow:0 0 22px rgba(251,41,69,.9);">STOP</div>')
ep.scene("s13", s, e, parchment("s13", 700, 1500) + scribbles("s13-w", 800, 5, seed=3) + stamp, html, origin="50% 58%", drift=0.02)
ep.js(f'tl.to(".s13-w",{{strokeDashoffset:0,duration:0.35,stagger:0.2,ease:"none"}},{s + 0.1:.3f});')
ep.js(f'tl.fromTo("#s13-st, #s13-c",{{scale:2,opacity:0,transformOrigin:"50% 50%"}},{{scale:1,opacity:1,duration:0.15,ease:"power4.in",immediateRender:false}},{W(100) - 0.1:.3f});')
ep.js('gsap.set("#s13-st, #s13-c",{opacity:0});')
ep.shake("#s13-shake", W(100) + 0.05, 0.3, 12)
ep.cue("lid_knock.mp3", W(100), 0.8)
ep.pop("#s13-stop", W(107) - 0.05, 0.2, 1.6, "power3.out")
ep.cue("impact-bass-2.mp3", W(107), 0.6)
ep.floor(s, 0.2, 0.0)

# ---------------------------------------------------------------- S14 called 'Chinese water torture' — but it was never Chinese
s, e = cut(108), cut(119)
strike = f'<path id="s14-x" d="M 150 950 L 930 900" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1" fill="none" stroke="#FFFFFF" stroke-width="16" stroke-linecap="round" filter="url(#glowS)"/>'
html = ('<div class="num" id="s14-a" style="top:850px;font-size:150px;color:#FFE08A;text-shadow:0 0 22px rgba(232,176,64,.9);">"CHINESE"</div>'
        '<div class="num" id="s14-b" style="top:1030px;font-size:84px;color:#F5F5F5;text-shadow:none;">WATER TORTURE</div>'
        '<div class="lbl" id="s14-n" style="top:1180px;font-size:54px;color:#FF6A66;">NEVER</div>')
ep.scene("s14", s, e, strike, html, origin="50% 52%", drift=0.02)
ep.pop("#s14-a", W(111) - 0.05, 0.2, 1.5, "power3.out")
ep.pop("#s14-b", W(112) - 0.05, 0.2, 1.3, "power3.out")
ep.js(f'tl.to("#s14-x",{{strokeDashoffset:0,duration:0.22,ease:"power2.in"}},{W(117) - 0.05:.3f});')
ep.js(f'tl.to("#s14-a",{{opacity:0.35,duration:0.3}},{W(118):.3f});')
ep.pop("#s14-n", W(117), 0.2, 1.6, "power3.out")
ep.cue("scratch_wood.mp3", W(117) - 0.05, 0.6)
ep.floor(s, 0.2, 0.0)

# ---------------------------------------------------------------- S15 the name came from Houdini's magic trick
s, e = cut(119), cut(129)
tank_back = f'<rect x="340" y="880" width="400" height="760" fill="rgba(40,120,200,0.28)"/>'
you = f'<g id="s15-you"><g transform="translate(540,870) rotate(180)">{mascot("m15", 0, 0, 0.88, style="xray", pose=dict(uarmL=-20, uarmR=20))}</g></g>'
glass = glow(f'<rect x="340" y="880" width="400" height="760" fill="none" stroke="{WATER}" stroke-width="10"/>' + line(340, 920, 740, 920, WATER_CORE, 4), f="glowB")
stocks = glow(N("M 300 830 L 780 830 L 780 880 L 300 880 Z", fill="#1a120c", red="#8a6a4a", core="#d8c0a0", sw=10, cw=3), f="glowStone")
rb = random.Random(15)
bub = "".join(f'<circle class="s15-b" cx="{rb.uniform(380, 700):.0f}" cy="{rb.uniform(1350, 1600):.0f}" r="{rb.uniform(5, 12):.0f}" fill="none" stroke="{WATER_CORE}" stroke-width="3"/>' for _ in range(14))
html = ('<div class="lbl" id="s15-t" style="top:660px;color:#8FD4FF;font-size:44px;">WATER TORTURE CELL</div>'
        '<div class="lbl" id="s15-h" style="top:1700px;color:#FFE08A;font-size:54px;">HARRY HOUDINI · 1912</div>')
ep.scene("s15", s, e, tank_back + you + bub + glass + stocks, html, origin="50% 55%", drift=0.02)
ep.js(f'tl.fromTo("#s15-you",{{y:-700}},{{y:0,duration:0.5,ease:"power3.out",immediateRender:false}},{W(124) - 0.2:.3f});')
ep.js('gsap.set("#s15-you",{y:-700});')
REP = max(1, int((e - W(124)) / 1.4))
ep.js(f'tl.fromTo(".s15-b",{{y:0,opacity:0.9}},{{y:-520,opacity:0,duration:1.4,ease:"none",stagger:0.1,repeat:{REP},immediateRender:false}},{W(124):.3f});')
ep.js('gsap.set(".s15-b",{opacity:0});')
ep.show("#s15-t", W(120), 0.3)
ep.pop("#s15-h", W(127), 0.2, 1.4, "power3.out")
ep.cue("splash_big.mp3", W(124) + 0.1, 0.6)
ep.cue("underwater_muffle.mp3", W(124) + 0.3, 0.4)
ep.floor(s, 0.2, 0.0)

# ---------------------------------------------------------------- ending
ep.ending(cut(129), 132)
ep.hook("THE *WATER DROP* TORTURE", "ITALY · 1500s")
ep.write(red=["drop", "mind", "strapped", "head", "bucket", "seconds", "nothing", "waiting", "fast", "predict", "spot", "sleep", "think", "hammer", "anything", "stop", "never", "houdini"])
