"""Episode 23 — How does it feel? When the Vikings give you the blood eagle (King Aella, 867, per the sagas)."""
import math, os, random, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../kit"))
from lib import *  # noqa

ep = Episode(__file__)
W, WE, cut = ep.W, ep.WE, ep.cut
GOLD, GOLD_CORE = "#E8B040", "#FFE08A"
SKIN = "#3a0c0c"
LL = "M -25 -150 C -110 -170 -230 -40 -244 210 C -256 420 -204 500 -110 480 C -35 464 -25 380 -25 210 Z"
RL = "M 25 -150 C 110 -170 230 -40 244 210 C 256 420 204 500 110 480 C 35 464 25 380 25 210 Z"


def rib_tf(a, cx, y, sc=1.0):
    return f"translate({cx} {y:.0f}) rotate({a}) scale({sc}) translate({-cx} {-y:.0f})"


def back(gid, cx=540, cy=1080, s=1.0, ribs=True, cut_line=False, lungs_inside=False):
    """you from behind, face down: torso, spine and ribs. Ribs are groups '{gid}-rL{k}'/'{gid}-rR{k}' rotating about the spine."""
    torso = (f"M {cx - 250 * s:.0f} {cy - 330 * s:.0f} Q {cx:.0f} {cy - 380 * s:.0f} {cx + 250 * s:.0f} {cy - 330 * s:.0f} "
             f"L {cx + 200 * s:.0f} {cy + 360 * s:.0f} Q {cx:.0f} {cy + 400 * s:.0f} {cx - 200 * s:.0f} {cy + 360 * s:.0f} Z")
    head = f'<ellipse cx="{cx}" cy="{cy - 440 * s:.0f}" rx="{80 * s:.0f}" ry="{95 * s:.0f}" fill="#1a0a0a" stroke="{RED}" stroke-width="10"/>'
    arms = "".join(f'<path d="M {cx + sx * 240 * s:.0f} {cy - 310 * s:.0f} L {cx + sx * 330 * s:.0f} {cy + 40 * s:.0f} L {cx + sx * 300 * s:.0f} {cy + 330 * s:.0f}" fill="none" stroke="{RED}" stroke-width="{40 * s:.0f}" stroke-linecap="round"/>' for sx in (-1, 1))
    out = glow(arms + N(torso, fill=SKIN, sw=12, cw=4)) + head
    inner = ""
    if lungs_inside:
        inner += f'<g id="{gid}-lungs" opacity="0.9"><g transform="translate({cx},{cy - 60 * s:.0f}) scale({0.75 * s:.2f})">' + glow(N(LL, fill="#5a1418", sw=10, cw=3) + N(RL, fill="#5a1418", sw=10, cw=3)) + '</g></g>'
    if ribs:
        for k in range(6):
            y = cy - 250 * s + k * 82 * s
            for sx, nm in ((-1, "L"), (1, "R")):
                d = f"M {cx} {y:.0f} Q {cx + sx * 120 * s:.0f} {y - 26 * s:.0f} {cx + sx * 210 * s:.0f} {y + 40 * s:.0f}"
                inner += (f'<g id="{gid}-r{nm}{k}" transform="{rib_tf(0, cx, y)}"><path d="{d}" fill="none" stroke="#F2EEEA" stroke-width="{14 * s:.0f}" stroke-linecap="round" filter="url(#glowS)"/></g>')
    spine = "".join(f'<circle cx="{cx}" cy="{cy - 300 * s + k * 34 * s:.0f}" r="{11 * s:.0f}" fill="#F2EEEA"/>' for k in range(19))
    cutl = ""
    if cut_line:
        eagle = (f"M {cx} {cy - 300 * s:.0f} L {cx} {cy + 330 * s:.0f} M {cx} {cy - 200 * s:.0f} Q {cx - 180 * s:.0f} {cy - 260 * s:.0f} {cx - 230 * s:.0f} {cy - 80 * s:.0f} "
                 f"M {cx} {cy - 200 * s:.0f} Q {cx + 180 * s:.0f} {cy - 260 * s:.0f} {cx + 230 * s:.0f} {cy - 80 * s:.0f}")
        cutl = f'<path id="{gid}-cut" d="{eagle}" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1" fill="none" stroke="#FF1E2E" stroke-width="{12 * s:.0f}" stroke-linecap="round" filter="url(#glow)"/>'
    return f'<g id="{gid}">{out}{inner}{spine}{cutl}</g>'


WING_A, WING_S = 32, 1.75


def spread_ribs(gid, t, dur, cx=540, cy=1080, s=1.0, ang=WING_A, sc=WING_S):
    for k in range(6):
        y = cy - 250 * s + k * 82 * s
        a = ang - k * 7
        ep.js(f'tl.to("#{gid}-rL{k}",{{attr:{{transform:"{rib_tf(a, cx, y, sc)}"}},duration:{dur:.3f},ease:"power2.inOut"}},{t + k * 0.04:.3f});')
        ep.js(f'tl.to("#{gid}-rR{k}",{{attr:{{transform:"{rib_tf(-a, cx, y, sc)}"}},duration:{dur:.3f},ease:"power2.inOut"}},{t + k * 0.04:.3f});')


def set_ribs(gid, cx=540, cy=1080, s=1.0, ang=WING_A, sc=WING_S):
    for k in range(6):
        y = cy - 250 * s + k * 82 * s
        a = ang - k * 7
        ep.js(f'gsap.set("#{gid}-rL{k}",{{attr:{{transform:"{rib_tf(a, cx, y, sc)}"}}}}); gsap.set("#{gid}-rR{k}",{{attr:{{transform:"{rib_tf(-a, cx, y, sc)}"}}}});')


def wing_lungs(gid, cx=540, cy=1080, s=1.0):
    """lungs laid over the shoulders like wings."""
    return (f'<g id="{gid}"><g transform="translate({cx - 300 * s:.0f},{cy - 200 * s:.0f}) rotate(-35) scale({0.8 * s:.2f})">' + glow(N(LL, fill="#8a1a1e", sw=12, cw=4)) + '</g>'
            f'<g transform="translate({cx + 300 * s:.0f},{cy - 200 * s:.0f}) rotate(35) scale({0.8 * s:.2f})">' + glow(N(RL, fill="#8a1a1e", sw=12, cw=4)) + '</g></g>')


def viking(x, y, s=1.0, axe=True, eyes=True):
    body = f'<path d="M {x - 70 * s:.0f} {y:.0f} L {x - 60 * s:.0f} {y - 220 * s:.0f} Q {x:.0f} {y - 260 * s:.0f} {x + 60 * s:.0f} {y - 220 * s:.0f} L {x + 70 * s:.0f} {y:.0f} Z" fill="#0a0606" stroke="#4a2a20" stroke-width="4"/>'
    head = f'<circle cx="{x}" cy="{y - 280 * s:.0f}" r="{46 * s:.0f}" fill="#0a0606" stroke="#4a2a20" stroke-width="4"/>'
    helm = f'<path d="M {x - 50 * s:.0f} {y - 285 * s:.0f} Q {x:.0f} {y - 360 * s:.0f} {x + 50 * s:.0f} {y - 285 * s:.0f} Z" fill="#3a3a3a" stroke="#8a8a8a" stroke-width="4"/>' + line(x, y - 290 * s, x, y - 250 * s, "#8a8a8a", 5 * s)
    e = f'<circle cx="{x - 16 * s:.0f}" cy="{y - 272 * s:.0f}" r="{6 * s:.0f}" fill="#FF3B36"/><circle cx="{x + 16 * s:.0f}" cy="{y - 272 * s:.0f}" r="{6 * s:.0f}" fill="#FF3B36"/>' if eyes else ""
    a = (line(x + 70 * s, y - 120 * s, x + 110 * s, y - 330 * s, "#8a6a4a", 7 * s) + f'<path d="M {x + 100 * s:.0f} {y - 330 * s:.0f} Q {x + 160 * s:.0f} {y - 340 * s:.0f} {x + 150 * s:.0f} {y - 280 * s:.0f} Z" fill="#BDB5B5"/>') if axe else ""
    shield = f'<circle cx="{x - 60 * s:.0f}" cy="{y - 120 * s:.0f}" r="{55 * s:.0f}" fill="#2a0a0a" stroke="#8a6a4a" stroke-width="6"/>'
    return body + head + helm + e + a + shield


def longship(x, y, s=1.0):
    hull = f"M {x - 300 * s:.0f} {y:.0f} Q {x:.0f} {y + 90 * s:.0f} {x + 300 * s:.0f} {y:.0f} L {x + 340 * s:.0f} {y - 120 * s:.0f} Q {x + 360 * s:.0f} {y - 150 * s:.0f} {x + 320 * s:.0f} {y - 140 * s:.0f} L {x + 280 * s:.0f} {y - 20 * s:.0f} L {x - 280 * s:.0f} {y - 20 * s:.0f} L {x - 330 * s:.0f} {y - 110 * s:.0f} Z"
    sail = f'<path d="M {x:.0f} {y - 30 * s:.0f} L {x:.0f} {y - 360 * s:.0f} M {x - 150 * s:.0f} {y - 330 * s:.0f} L {x + 150 * s:.0f} {y - 330 * s:.0f} L {x + 130 * s:.0f} {y - 110 * s:.0f} L {x - 130 * s:.0f} {y - 110 * s:.0f} Z" fill="#2a0a0a" stroke="{RED}" stroke-width="6"/>'
    stripes = "".join(line(x - 140 * s + k * 56 * s, y - 325 * s, x - 122 * s + k * 52 * s, y - 115 * s, "#6a1a1a", 10 * s) for k in range(6))
    shields = "".join(f'<circle cx="{x - 240 * s + k * 60 * s:.0f}" cy="{y - 10 * s:.0f}" r="{18 * s:.0f}" fill="#1a0a0a" stroke="{GOLD}" stroke-width="4"/>' for k in range(9))
    return glow(N(hull, fill="#140a06", sw=8, cw=3)) + sail + stripes + shields


def sea(y=1450):
    return f'<rect x="-100" y="{y}" width="1280" height="{2100 - y}" fill="#05080e"/>' + glow(N(f"M -100 {y} L 1180 {y}", red="#5A78FF", core="#E6EEFF", sw=8, cw=3), f="glowB")


# ---------------------------------------------------------------- S01 cold open: the eagle — ribs spread like wings → pull out
s, e = 0.0, cut(12)
svg = back("b1", 540, 1100, 1.0, lungs_inside=False) + wing_lungs("s01-w", 540, 1100, 1.0)
ep.scene("s01", s, e, svg, origin="50% 52%", custom_cam=True, fx=[(s, e, "embers", dict(n=40, x0=0, x1=1080, y0=500, y1=1700, sp=90))])
set_ribs("b1", 540, 1100, 1.0)
ep.js(f'tl.fromTo("#s01-cam",{{scale:2.0}},{{scale:2.1,duration:{W(4) - 0.15:.3f},ease:"none"}},0);')
ep.js(f'tl.to("#s01-cam",{{scale:1.0,duration:0.9,ease:"power2.inOut"}},{W(4) - 0.15:.3f});')
for k in range(int(e / 0.9)):
    ep.js(f'tl.fromTo("#s01-w",{{scale:1.04,svgOrigin:"540 900"}},{{scale:1,svgOrigin:"540 900",duration:0.8,ease:"sine.inOut",immediateRender:false}},{k * 0.9:.3f});')
ep.floor(0, 0.5, 0.4, 0.01)
ep.cue("sub.wav", 0, 0.7)
ep.cue("bone_crack.mp3", 0.4, 0.6)

# ---------------------------------------------------------------- S02 England, the year 867
s, e = cut(12), cut(16)
html = '<div class="num" id="s02-d" style="top:620px;font-size:150px;">ENGLAND · 867</div>'
ep.scene("s02", s, e, sea(1400) + f'<g id="s02-sh">{longship(540, 1380, 1.0)}</g>', html, origin="50% 60%")
ep.pop("#s02-d", s + 0.02, 0.18, 0.8)
ep.js(f'tl.fromTo("#s02-sh",{{x:-300}},{{x:120,duration:{e - s:.3f},ease:"none",immediateRender:false}},{s:.3f});')
ep.cue("crowd_murmur.mp3", s, 0.3)

# ---------------------------------------------------------------- S03 you're King Aella
s, e = cut(16), cut(19)
html = '<div class="lbl" id="s03-l" style="top:640px;color:#FFE08A;font-size:50px;">KING AELLA</div>'
ep.scene("s03", s, e, mascot("m3", 540, 1620, 1.25, crown=True), html, origin="50% 55%")
ep.show("#s03-l", W(17) - 0.05, 0.2)
ep.floor(s, 0.35, 0.0)

# ---------------------------------------------------------------- S04 years ago, you threw the Viking Ragnar into a pit of snakes
s, e = cut(19), cut(31)
r4 = random.Random(4)
snakes = "".join(f'<path class="s04-sn" d="M {x} {y} q 30 -30 60 0 t 60 0 t 60 0" fill="none" stroke="#4ACF7A" stroke-width="12" stroke-linecap="round" filter="url(#glowS)"/>' for x, y in ((220, 1500), (420, 1560), (600, 1490), (300, 1620), (520, 1660), (700, 1590)))
pit = glow(N("M 140 1260 L 180 1720 L 900 1720 L 940 1260", fill="#0a0806", sw=12, cw=4))
ragnar = f'<g id="s04-rg">{mascot("m4r", 540, 1200, 0.45, style="dim", pose=dict(uarmL=160, uarmR=-160))}</g>'
svg = pit + snakes + ragnar + f'<g>{mascot("m4", 900, 1250, 0.5, crown=True, pose=dict(uarmL=-60, farmL=-20))}</g>'
html = '<div class="lbl" id="s04-l" style="top:640px;color:#BDB5B5;">RAGNAR</div>'
ep.scene("s04", s, e, svg, html, origin="50% 65%")
ep.js(f'tl.fromTo(".s04-sn",{{x:-20}},{{x:20,duration:0.5,stagger:0.08,yoyo:true,repeat:{int((e - s) / 0.5)},ease:"sine.inOut",immediateRender:false}},{s:.3f});')
ep.js(f'tl.fromTo("#s04-rg",{{y:-500}},{{y:400,duration:0.8,ease:"power2.in",immediateRender:false}},{W(22) - 0.1:.3f});')
ep.js('gsap.set("#s04-rg",{y:-500});')
ep.show("#s04-l", W(25), 0.2)
ep.cue("whoosh-cinematic.mp3", W(22), 0.6)
ep.cue("impact-bass-2.mp3", W(22) + 0.7, 0.6)
ep.floor(s, 0.3, 0.0)

# ---------------------------------------------------------------- S05 now his sons have come for revenge
s, e = cut(31), cut(38)
svg = sea(1500) + longship(540, 1420, 0.85) + viking(300, 1700, 1.1) + viking(540, 1740, 1.25) + viking(780, 1700, 1.1)
html = '<div class="num" id="s05-n" style="top:620px;font-size:140px;">REVENGE</div>'
ep.scene("s05", s, e, svg, html, origin="50% 65%", drift=0.03)
ep.pop("#s05-n", W(37) - 0.05, 0.2, 1.5, "power3.out")
ep.cue("impact-bass-1.mp3", W(37), 0.8)
ep.floor(s, 0.4, 0.2)

# ---------------------------------------------------------------- S06 they drag you before their army and force you face down on a rock
s, e = cut(38), cut(54)
army = "".join(viking(80 + k * 115, 1250 + (k % 2) * 20, 0.6, eyes=True) for k in range(9))
rock = glow(N("M 300 1580 Q 320 1450 460 1430 L 640 1430 Q 780 1450 790 1580 Z", fill="#1a1612", red="#8a837e", core="#d8d2cc", sw=8, cw=3), f="glowStone")
king = f'<g id="s06-k">{mascot("m6", 540, 1430, 0.55, crown=True, pose=dict(uarmL=30, uarmR=-30))}</g>'
svg = army + rock + king
ep.scene("s06", s, e, svg, origin="50% 65%")
ep.js(f'tl.fromTo("#s06-k",{{x:-500}},{{x:0,duration:{W(46) - s:.3f},ease:"power1.inOut",immediateRender:false}},{s:.3f});')
ep.js(f'tl.to("#s06-k",{{rotation:-90,svgOrigin:"540 1430",y:-30,duration:0.4,ease:"power3.in"}},{W(49) - 0.2:.3f});')
ep.shake("#s06-shake", W(49) + 0.2, 0.35, 14)
ep.cue("crowd_murmur.mp3", s, 0.7)
ep.cue("impact-bass-2.mp3", W(49) + 0.2, 0.8)
ep.floor(s, 0.4, 0.2)

# ---------------------------------------------------------------- S07 a man kneels on your back, holding a knife
s, e = cut(54), cut(63)
knife = f'<g id="s07-kn"><g transform="translate(760,760) rotate(25)"><rect x="-12" y="0" width="24" height="120" rx="6" fill="#4a2a1a" stroke="{GOLD}" stroke-width="4"/><path d="M -14 0 L 0 -220 L 14 0 Z" fill="#E6E2D8" stroke="#FFFFFF" stroke-width="3"/></g></g>'
svg = back("b7", 540, 1250, 0.8, ribs=False) + viking(760, 1050, 1.1, axe=False) + knife
ep.scene("s07", s, e, svg, origin="50% 55%", drift=0.03)
ep.js(f'tl.fromTo("#s07-kn",{{opacity:0,y:40}},{{opacity:1,y:0,duration:0.3,immediateRender:false}},{W(60) - 0.1:.3f});')
ep.js('gsap.set("#s07-kn",{opacity:0});')
ep.flash(W(62), 0.25, 0.2)
ep.cue("scalpel.mp3", W(62), 0.5)
ep.floor(s, 0.45, 0.2)

# ---------------------------------------------------------------- S08 he carves the shape of an eagle into your skin
s, e = cut(63), cut(73)
ep.scene("s08", s, e, back("b8", 540, 1100, 1.0, ribs=False, cut_line=True), origin="50% 55%", drift=0.02)
ep.js(f'tl.to("#b8-cut",{{strokeDashoffset:0,duration:{WE(72) - W(64):.3f},ease:"power1.inOut"}},{W(64) - 0.1:.3f});')
ep.cue("scalpel.mp3", W(64), 0.8)
ep.cue("scalpel.mp3", W(69), 0.7)
ep.floor(s, 0.5, 0.4)

# ---------------------------------------------------------------- S09 then he cuts your ribs away from your spine — one by one
s, e = cut(73), cut(85)
ep.scene("s09", s, e, back("b9", 540, 1100, 1.0, cut_line=False), origin="50% 55%")
hits = [W(75), W(77), W(79)] + [W(82) + k * 0.3 for k in range(3)]
for k, t in enumerate(hits):
    y = 1100 - 250 + k * 82
    ep.js(f'tl.to("#b9-rL{k} path, #b9-rR{k} path",{{attr:{{"stroke-width":20}},duration:0.05}},{t:.3f});')
    ep.js(f'tl.to("#b9-rL{k}",{{attr:{{transform:"{rib_tf(10, 540, y)}"}},duration:0.12,ease:"power3.out"}},{t:.3f});')
    ep.js(f'tl.to("#b9-rR{k}",{{attr:{{transform:"{rib_tf(-10, 540, y)}"}},duration:0.12,ease:"power3.out"}},{t:.3f});')
    ep.flash(t, 0.3, 0.2)
    ep.shake("#s09-shake", t, 0.2, 12)
    ep.cue("bone_crack.mp3", t - 0.03, 0.9)
ep.floor(s, 0.55, 0.5)

# ---------------------------------------------------------------- S10 he spreads them open, like the wings of a bird
s, e = cut(85), cut(95)
ep.scene("s10", s, e, back("b10", 540, 1100, 1.0, lungs_inside=True), origin="50% 55%", fx=[(W(91), e, "embers", dict(n=30, x0=200, x1=880, y0=600, y1=1500, sp=80))])
spread_ribs("b10", W(86) - 0.1, WE(94) - W(86), 540, 1100, 1.0)
ep.cue("bone_crack.mp3", W(86), 0.6)
ep.cue("wood_creak.mp3", W(86), 0.5)
ep.floor(s, 0.55, 0.5)

# ---------------------------------------------------------------- S11 then he reaches inside, and pulls out your lungs
s, e = cut(95), cut(104)
svg = back("b11", 540, 1100, 1.0, lungs_inside=True)
ep.scene("s11", s, e, svg, origin="50% 55%")
set_ribs("b11", 540, 1100, 1.0)
ep.js(f'tl.to("#b11-lungs",{{y:-260,scale:1.15,svgOrigin:"540 1040",duration:{WE(103) - W(100) + 0.2:.3f},ease:"power2.in"}},{W(100) - 0.1:.3f});')
ep.shake("#s11-shake", W(100), WE(103) - W(100), 8)
ep.cue("heart.wav", s, 0.7)
ep.cue("heart.wav", s + 0.8, 0.7)
ep.floor(s, 0.55, 0.6)

# ---------------------------------------------------------------- S12 he lays them over your back — still breathing
s, e = cut(104), cut(112)
svg = back("b12", 540, 1100, 1.0) + wing_lungs("s12-w", 540, 1100, 1.0)
ep.scene("s12", s, e, svg, origin="50% 55%", drift=0.025)
set_ribs("b12", 540, 1100, 1.0)
ep.js(f'tl.fromTo("#s12-w",{{opacity:0,scale:0.6,svgOrigin:"540 900"}},{{opacity:1,scale:1,svgOrigin:"540 900",duration:0.5,ease:"power2.out",immediateRender:false}},{W(105) - 0.1:.3f});')
ep.js('gsap.set("#s12-w",{opacity:0});')
t = W(110)
while t < e:
    ep.js(f'tl.fromTo("#s12-w",{{scale:1.08,svgOrigin:"540 900"}},{{scale:1,svgOrigin:"540 900",duration:0.8,ease:"sine.inOut",immediateRender:false}},{t:.3f});')
    t += 1.0
ep.cue("heart.wav", W(110), 0.8)
ep.floor(s, 0.6, 0.6)

# ---------------------------------------------------------------- S13 some historians say it never happened — only a poem, misread
s, e = cut(112), cut(126)
scroll = glow(N("M 200 760 L 880 760 L 880 1440 L 200 1440 Z", fill="#2a2010", red=GOLD, core=GOLD_CORE, sw=10, cw=3), f="glowG")
runes = "".join(f'<text x="{260 + (k % 6) * 100}" y="{860 + (k // 6) * 110}" fill="#8a6a3a" font-size="64" font-family="Roboto Condensed" font-weight="700">{c}</text>' for k, c in enumerate("ᚠᚢᚦᚨᚱᚲᚷᚹᚺᚾᛁᛃᛇᛈᛉᛊᛏᛒᛖᛗᛚᛜᛞᛟ"))
html = '<div class="num" id="s13-q" style="top:1480px;font-size:220px;color:#FFE08A;text-shadow:0 0 24px rgba(232,176,64,.9);">?</div><div class="lbl" id="s13-l" style="top:640px;color:#FFE08A;">A MYTH?</div>'
ep.scene("s13", s, e, scroll + runes, html, origin="50% 55%", drift=0.02)
ep.pop("#s13-q", W(116) - 0.05, 0.25, 1.6, "power3.out")
ep.show("#s13-l", W(119), 0.3)
ep.cue("impact-bass-2.mp3", W(116), 0.5)
ep.floor(s, 0.2, 0.0)

# ---------------------------------------------------------------- S14 but if it did, you felt every second
s, e = cut(126), cut(134)
svg = back("b14", 540, 1100, 1.0) + wing_lungs("s14-w", 540, 1100, 1.0)
ep.scene("s14", s, e, svg, origin="50% 55%", drift=0.03, fx=[(s, e, "ecg", dict(x0=80, x1=1000, y=620, amp=100, period=380, period1=800, dur=e - s, speed=320))])
set_ribs("b14", 540, 1100, 1.0)
ep.js(f'tl.to("#b14, #s14-w",{{opacity:0.5,duration:{e - s:.3f}}},{s:.3f});')
for t in (s, s + 1.0, s + 2.3):
    ep.cue("heart.wav", t, 0.6)
ep.floor(s, 0.4, 0.2)

# ---------------------------------------------------------------- ending
ep.ending(cut(134), 137)
ep.hook("THE *BLOOD EAGLE*", "VIKING EXECUTION · 867")
ep.write(red=["blood", "eagle", "snakes", "revenge", "rock", "knife", "skin", "spine", "one", "wings", "lungs", "breathing", "misread", "second"])
