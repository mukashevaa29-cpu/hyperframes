"""Episode 25 — How does it feel? When bamboo grows through your body (a legend; MythBusters tested it on a gel dummy)."""
import math, os, random, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../kit"))
from lib import *  # noqa

ep = Episode(__file__)
W, WE, cut = ep.W, ep.WE, ep.cut
GREEN, GREEN_CORE = "#4ACF7A", "#CFF5DA"
GOLD = "#E8B040"
GROUND = 1560


def shoots(gid, xs, base=GROUND, h=120, w=34):
    """sharp bamboo shoots; each is its own group '{gid}-s{k}' scaled from the ground (tween scaleY)."""
    out = ""
    for k, x in enumerate(xs):
        d = f"M {x - w / 2:.0f} {base} L {x:.0f} {base - h:.0f} L {x + w / 2:.0f} {base} Z"
        rings = "".join(line(x - w / 2 + 4, base - j * h / 4, x + w / 2 - 4, base - j * h / 4, GREEN, 3) for j in (1, 2))
        out += f'<g id="{gid}-s{k}" class="{gid}-s">' + glow(N(d, fill="#0a1a0e", red=GREEN, core=GREEN_CORE, sw=8, cw=3), f="glowS") + rings + '</g>'
    return f'<g id="{gid}">{out}</g>'


def grow(gid, n, t, dur, frm, to, ease="power1.inOut"):
    ep.js(f'tl.fromTo(".{gid}-s",{{scaleY:{frm},transformOrigin:"50% 100%"}},{{scaleY:{to},transformOrigin:"50% 100%",duration:{dur:.3f},ease:"{ease}",immediateRender:false}},{t:.3f});')


def set_grow(gid, v):
    ep.js(f'gsap.set(".{gid}-s",{{scaleY:{v},transformOrigin:"50% 100%"}});')


def ground(y=GROUND):
    return f'<rect x="-100" y="{y}" width="1280" height="{2100 - y}" fill="#0a120c"/>' + glow(N(f"M -100 {y} L 1180 {y}", red=GREEN, core=GREEN_CORE, sw=8, cw=3), f="glowS")


def grove(seed=1, n=9):
    r = random.Random(seed)
    out = ""
    for k in range(n):
        x = r.uniform(-20, 1100)
        top = r.uniform(560, 900)
        out += line(x, GROUND, x + r.uniform(-30, 30), top, "#1e4a2a", r.uniform(16, 26))
        for j in range(4):
            yy = top + j * 160
            out += f'<path d="M {x:.0f} {yy:.0f} q {r.choice([-1, 1]) * 70} -20 {r.choice([-1, 1]) * 120} 10" fill="none" stroke="#1e4a2a" stroke-width="10" stroke-linecap="round"/>'
    return out


def rack(gid, y=1150, s=0.62):
    """you, tied face down between two posts above the shoots (side view: body horizontal, head to the right)."""
    posts = glow(N(f"M 140 {GROUND} L 140 {y - 60} M 940 {GROUND} L 940 {y - 60}", fill="none", red="#8a6a4a", core="#d8c0a0", sw=12, cw=4), f="glowStone") + f'<rect x="120" y="{y - 80}" width="840" height="{GROUND - y + 80}" fill="none"/>'
    ropes = line(140, y - 40, 260, y + 20, GOLD, 6) + line(940, y - 40, 820, y + 20, GOLD, 6)
    you = f'<g id="{gid}-you"><g transform="translate(220,{y}) rotate(90)">{mascot(gid + "-m", 0, 0, s, pose=dict(uarmL=170, uarmR=170))}</g></g>'
    return posts + f'<g filter="url(#glowG)">{ropes}</g>' + you


XS = [300, 390, 480, 570, 660, 750]

# ---------------------------------------------------------------- S01 cold open: the tips touching your body → pull out
s, e = 0.0, cut(10)
svg = grove(1) + ground() + shoots("s1", XS, h=440) + rack("r1")
ep.scene("s01", s, e, svg, origin="50% 58%", custom_cam=True, fx=[(s, e, "ecg", dict(x0=80, x1=1000, y=1700, amp=90, period=420, speed=380))])
set_grow("s1", 0.9)
ep.js(f'tl.fromTo("#s01-cam",{{scale:2.4}},{{scale:2.5,duration:{W(4) - 0.15:.3f},ease:"none"}},0);')
ep.js(f'tl.to("#s01-cam",{{scale:1.0,duration:0.9,ease:"power2.inOut"}},{W(4) - 0.15:.3f});')
r1 = random.Random(1)
for k in range(int(e / 0.25)):
    ep.js(f'tl.set("#r1-you",{{y:{r1.uniform(-4, 2):.0f}}},{k * 0.25:.3f});')
ep.floor(0, 0.0, 0.0, 0.01)
ep.cue("jungle_night.mp3", 0, 0.6)
ep.cue("bamboo_creak.mp3", 0.3, 0.7)

# ---------------------------------------------------------------- S02 that's the legend — guards tied prisoners over young bamboo shoots
s, e = cut(10), cut(25)
moon = '<circle cx="820" cy="720" r="70" fill="#E6EEFF" opacity="0.85" filter="url(#glowB)"/>'
html = '<div class="lbl" id="s02-l" style="top:640px;color:#FFE08A;font-size:50px;">A LEGEND</div>'
svg = moon + grove(2, 12) + ground() + shoots("s2", XS, h=110) + f'<g id="s02-r">{rack("r2")}</g>'
ep.scene("s02", s, e, svg, html, origin="50% 60%", drift=0.02, fx=[(s, e, "embers", dict(n=20, x0=0, x1=1080, y0=700, y1=1500, sp=40))])
ep.pop("#s02-l", W(12) - 0.1, 0.2, 1.4, "power3.out")
ep.js(f'tl.fromTo("#s02-r",{{opacity:0}},{{opacity:1,duration:0.5,immediateRender:false}},{W(19) - 0.1:.3f});')
ep.js('gsap.set("#s02-r",{opacity:0});')
ep.cue("jungle_night.mp3", s, 0.7)
ep.floor(s, 0.0, 0.0)

# ---------------------------------------------------------------- S03 you're tied face down, just above the ground
s, e = cut(25), cut(33)
ep.scene("s03", s, e, grove(3) + ground() + shoots("s3", XS, h=110) + rack("r3"), origin="50% 62%", drift=0.03)
ep.cue("rope_snap.mp3", W(26), 0.25)
ep.floor(s, 0.0, 0.0)

# ---------------------------------------------------------------- S04 the shoots below you are sharp as spears
s, e = cut(33), cut(41)
big = shoots("s4", [300, 540, 780], base=1700, h=900, w=110)
ep.scene("s04", s, e, big, origin="50% 60%", fx=[(W(38), W(38) + 0.5, "sparks", dict(cx=540, cy=800, n=24, r=160, dur=0.5, color="#FFFFFF", g=0))])
ep.js(f'tl.fromTo(".s4-s",{{y:700}},{{y:0,duration:0.5,stagger:0.12,ease:"power3.out",immediateRender:false}},{s + 0.05:.3f});')
ep.cue("whoosh-short.mp3", s + 0.05, 0.6)
ep.cue("scalpel.mp3", W(38), 0.6)
ep.floor(s, 0.0, 0.0)

# ---------------------------------------------------------------- S05 one of the fastest-growing plants — almost a meter in a single day
s, e = cut(41), cut(60)
ruler = line(300, GROUND, 300, GROUND - 900, "#F2EEEA", 5) + "".join(line(300, GROUND - k * 90, 330, GROUND - k * 90, "#F2EEEA", 4) + label(345, GROUND - k * 90 + 10, f"{k * 10} CM", 24, GREY, "start") for k in range(0, 11, 2))
stalk = f'<g id="s05-st">' + glow(N(f"M 580 {GROUND} L 580 {GROUND - 820} L 640 {GROUND - 820} L 640 {GROUND} Z", fill="#0a1a0e", red=GREEN, core=GREEN_CORE, sw=10, cw=3), f="glowS") + "".join(line(580, GROUND - j * 110, 640, GROUND - j * 110, GREEN, 4) for j in range(1, 8)) + '</g>'
html = '<div class="num" id="s05-n" style="top:760px;left:660px;width:420px;font-size:110px;color:#7AF0A0;text-shadow:0 0 18px rgba(74,207,122,.9);">0 CM</div><div class="lbl" style="top:885px;left:660px;width:420px;font-size:32px;">IN ONE DAY</div>'
ep.scene("s05", s, e, glow(ruler, f="glowS") + stalk + hline(GROUND, sw=8, cw=3), html, origin="50% 60%")
ep.js(f'gsap.set("#s05-st",{{scaleY:0.02,transformOrigin:"50% 100%"}});')
ep.js(f'tl.to("#s05-st",{{scaleY:1,transformOrigin:"50% 100%",duration:{WE(59) - W(52):.3f},ease:"power1.inOut"}},{W(52) - 0.1:.3f});')
ep.js(f'(function(){{var el=document.getElementById("s05-n");var o={{v:0}};tl.to(o,{{v:91,duration:{WE(59) - W(52):.3f},ease:"power1.inOut",onUpdate:function(){{el.textContent=Math.round(o.v)+" CM";}}}},{W(52) - 0.1:.3f});}})();')
ep.cue("bamboo_creak.mp3", W(52), 0.8)
ep.floor(s, 0.0, 0.0)

# ---------------------------------------------------------------- S06 hour by hour, the tips rise
s, e = cut(60), cut(66)
cx, cy, R = 880, 760, 90
clock = glow(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="#0C0A0C" stroke="{RED}" stroke-width="10"/>') + f'<g transform="translate({cx},{cy})"><g id="s06-mh">' + line(0, 0, 0, -70, "#FF3B36", 6) + '</g><circle r="8" fill="#F2EEEA"/></g>'
ep.scene("s06", s, e, grove(6) + ground() + shoots("s6", XS, h=440) + rack("r6") + clock, origin="50% 62%")
grow("s6", 6, s, e - s, 0.25, 0.75)
ep.js(f'tl.fromTo("#s06-mh",{{attr:{{transform:"rotate(0)"}}}},{{attr:{{transform:"rotate(1440)"}},duration:{e - s:.3f},ease:"none",immediateRender:false}},{s:.3f});')
t = s
while t < e:
    ep.cue("tick.wav", t, 0.4)
    t += 0.3
ep.cue("bamboo_creak.mp3", s + 0.5, 0.6)
ep.floor(s, 0.0, 0.0)

# ---------------------------------------------------------------- S07 first they press against your skin — then they pierce it
s, e = cut(66), cut(76)
skin = f'<rect x="-100" y="600" width="1280" height="560" fill="#5a2a24"/>' + line(-100, 1160, 1180, 1160, "#8a3a32", 8)
tips = shoots("s7", [250, 540, 830], base=1800, h=640, w=140)
holes = "".join(f'<ellipse class="s07-h" cx="{x}" cy="1160" rx="30" ry="12" fill="#C2181E" opacity="0" filter="url(#glow)"/>' for x in (250, 540, 830))
ep.scene("s07", s, e, skin + tips + holes, origin="50% 55%")
ep.js(f'tl.fromTo(".s7-s",{{y:120}},{{y:0,duration:{W(71) - s:.3f},ease:"power1.in",immediateRender:false}},{s:.3f});')
ep.js(f'tl.to(".s7-s",{{y:-60,duration:0.25,ease:"power3.in"}},{W(74) - 0.1:.3f});')
ep.js(f'tl.to(".s07-h",{{opacity:1,duration:0.05,stagger:0.1}},{W(74) + 0.1:.3f});')
ep.shake("#s07-shake", W(74) + 0.1, 0.35, 14)
ep.flash(W(74) + 0.1, 0.4, 0.3)
ep.cue("bone_crack.mp3", W(74) + 0.05, 0.6)
ep.cue("scalpel.mp3", W(74) + 0.1, 0.8)
ep.floor(s, 0.4, 0.3)

# ---------------------------------------------------------------- S08 you can't move — you can't sleep
s, e = cut(76), cut(82)
face = (f'<ellipse cx="540" cy="1100" rx="280" ry="340" fill="#2A2426" stroke="{RED}" stroke-width="16" filter="url(#glow)"/>'
        + "".join(f'<ellipse cx="{540 + sx * 115}" cy="1040" rx="72" ry="56" fill="#ECE6E5"/><circle cx="{540 + sx * 115}" cy="1040" r="30" fill="#D32620"/><circle cx="{540 + sx * 115}" cy="1040" r="12" fill="#160404"/>' for sx in (-1, 1))
        + f'<ellipse cx="540" cy="1260" rx="40" ry="20" fill="#0a0505" stroke="{CORE}" stroke-width="5"/>' + line(200, 820, 880, 860, GOLD, 10) + line(200, 1380, 880, 1340, GOLD, 10))
ep.scene("s08", s, e, face, origin="50% 55%", drift=0.04)
r8 = random.Random(8)
for k in range(int((e - s) / 0.1)):
    ep.js(f'tl.set("#s08-cam",{{x:{r8.uniform(-4, 4):.0f}}},{s + k * 0.1:.3f});')
ep.cue("heart.wav", s, 0.7)
ep.cue("heart.wav", s + 0.7, 0.7)
ep.floor(s, 0.35, 0.0)

# ---------------------------------------------------------------- S09 you feel them grow inside you, millimeter by millimeter
s, e = cut(82), cut(91)
inner = "".join(f'<path class="s09-b" d="M {x} 1720 L {x + dx} {y}" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1" fill="none" stroke="{GREEN}" stroke-width="16" stroke-linecap="round" filter="url(#glowS)"/>' for x, dx, y in ((470, 10, 1180), (540, 0, 1020), (610, -10, 1180)))
html = '<div class="num" id="s09-n" style="top:600px;font-size:120px;color:#7AF0A0;text-shadow:0 0 18px rgba(74,207,122,.9);">0 MM</div>'
ep.scene("s09", s, e, mascot("m9", 540, 1720, 1.35, style="xray") + inner, html, origin="50% 55%")
ep.js(f'tl.to(".s09-b",{{strokeDashoffset:0,duration:{e - W(83):.3f},stagger:0.2,ease:"none"}},{W(83) - 0.1:.3f});')
ep.js(f'(function(){{var el=document.getElementById("s09-n");var o={{v:0}};tl.to(o,{{v:120,duration:{e - W(83):.3f},ease:"none",onUpdate:function(){{el.textContent=Math.round(o.v)+" MM";}}}},{W(83) - 0.1:.3f});}})();')
ep.cue("bamboo_creak.mp3", W(84), 0.7)
ep.floor(s, 0.45, 0.3)

# ---------------------------------------------------------------- S10 it could take days
s, e = cut(91), cut(95)
ep.timer("s10", s, e, s + 0.05, WE(94) + 0.1, 0, 3, "n", "DAYS", 1.0, ring_color=GREEN)
ep.floor(s, 0.3, 0.0)

# ---------------------------------------------------------------- S11 no one has ever proved this was really used
s, e = cut(95), cut(104)
html = ('<div class="num" id="s11-n" style="top:900px;font-size:160px;color:#FFE08A;text-shadow:0 0 24px rgba(232,176,64,.9);transform:rotate(-8deg);">NO PROOF</div>'
        '<div class="num" id="s11-q" style="top:1180px;font-size:200px;color:#F5F5F5;text-shadow:none;">?</div>')
ep.scene("s11", s, e, f'<rect x="180" y="860" width="720" height="230" fill="none" stroke="#FFE08A" stroke-width="10" transform="rotate(-8 540 975)" id="s11-box"/>', html, origin="50% 55%")
ep.js(f'tl.fromTo("#s11-n, #s11-box",{{scale:2,opacity:0,transformOrigin:"50% 50%"}},{{scale:1,opacity:1,duration:0.15,ease:"power4.in",immediateRender:false}},{W(98) - 0.1:.3f});')
ep.js('gsap.set("#s11-n, #s11-box",{opacity:0});')
ep.pop("#s11-q", W(102), 0.2, 1.5, "power3.out")
ep.shake("#s11-shake", W(98) + 0.05, 0.3, 12)
ep.cue("lid_knock.mp3", W(98), 0.8)
ep.floor(s, 0.2, 0.0)

# ---------------------------------------------------------------- S12 but MythBusters tested it on a gel dummy — and the bamboo grew right through it
s, e = cut(104), cut(124)
gel = f'<rect id="s12-gel" x="300" y="900" width="480" height="300" rx="30" fill="#F2D8A0" opacity="0.35" stroke="#FFE08A" stroke-width="6"/>'
frame_ = glow(N("M 260 1560 L 260 860 L 820 860 L 820 1560", fill="none", red="#8a6a4a", core="#d8c0a0", sw=10, cw=3), f="glowStone")
stalk = f'<g id="s12-st">' + glow(N(f"M 515 {GROUND} L 540 {GROUND - 900} L 565 {GROUND} Z", fill="#0a1a0e", red=GREEN, core=GREEN_CORE, sw=10, cw=3), f="glowS") + '</g>'
html = ('<div class="lbl" id="s12-l" style="top:640px;color:#FFE08A;font-size:46px;">TV EXPERIMENT · GEL DUMMY</div>'
        '<div class="num" id="s12-n" style="top:1620px;font-size:110px;color:#7AF0A0;text-shadow:0 0 18px rgba(74,207,122,.9);">IT WORKED</div>')
ep.scene("s12", s, e, frame_ + hline(GROUND, sw=8, cw=3) + stalk + gel, html, origin="50% 58%")
ep.show("#s12-l", W(108), 0.3)
ep.js(f'gsap.set("#s12-st",{{scaleY:0.2,transformOrigin:"50% 100%"}});')
ep.js(f'tl.to("#s12-st",{{scaleY:1,transformOrigin:"50% 100%",duration:{W(121) - W(110):.3f},ease:"power1.in"}},{W(110):.3f});')
ep.js(f'tl.to("#s12-gel",{{attr:{{fill:"#C2181E"}},opacity:0.5,duration:0.5}},{W(121):.3f});')
ep.pop("#s12-n", W(122), 0.2, 1.4, "power3.out")
ep.cue("bamboo_creak.mp3", W(117), 0.9)
ep.cue("impact-bass-1.mp3", W(122), 0.7)
ep.floor(s, 0.2, 0.0)

# ---------------------------------------------------------------- ending
ep.ending(cut(124), 127)
ep.hook("THE *BAMBOO* TORTURE", "A LEGEND… OR NOT?")
ep.write(red=["bamboo", "legend", "shoots", "spears", "day", "rise", "skin", "pierce", "move", "sleep", "inside", "days", "used", "through"])
