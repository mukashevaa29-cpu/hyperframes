"""Episode 21 — How does it feel? When you're locked in the quietest room in the world (anechoic chamber, Minneapolis)."""
import math, os, random, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../kit"))
from lib import *  # noqa
from lib import brain as brain_svg

ep = Episode(__file__)
W, WE, cut = ep.W, ep.WE, ep.cut
FOAM, FOAM_RIM = "#16181e", "#3a3e4a"
HEART = "M 540 960 C 400 860 330 780 360 690 C 390 600 500 600 540 690 C 580 600 690 600 720 690 C 750 780 680 860 540 960 Z"
SIT = dict(thighL=-80, shinL=80, thighR=80, shinR=-80, uarmL=20, farmL=-40, uarmR=-20, farmR=40)


def wedges(x0, y0, x1, y1, d, orient, seed=1):
    """a strip of foam wedges; orient: 'down' (from ceiling), 'up' (from floor), 'right' (left wall), 'left' (right wall)."""
    out = ""
    if orient in ("down", "up"):
        n = int((x1 - x0) / 60)
        for k in range(n):
            a = x0 + k * 60
            tip = y0 + d if orient == "down" else y1 - d
            base = y0 if orient == "down" else y1
            out += f'<path d="M {a} {base} L {a + 30} {tip} L {a + 60} {base} Z" fill="{FOAM}" stroke="{FOAM_RIM}" stroke-width="3"/>'
    else:
        n = int((y1 - y0) / 60)
        for k in range(n):
            a = y0 + k * 60
            tip = x0 + d if orient == "right" else x1 - d
            base = x0 if orient == "right" else x1
            out += f'<path d="M {base} {a} L {tip} {a + 30} L {base} {a + 60} Z" fill="{FOAM}" stroke="{FOAM_RIM}" stroke-width="3"/>'
    return out


def chamber(gid, mesh_y=1300, show=("ceil", "floor", "left", "right")):
    parts = {"ceil": wedges(0, 560, 1080, 560, 120, "down"), "floor": wedges(0, 1700, 1080, 1700, 120, "up"),
             "left": wedges(0, 560, 0, 1700, 110, "right"), "right": wedges(1080, 560, 1080, 1700, 110, "left")}
    g = "".join(f'<g id="{gid}-{k}">{parts[k]}</g>' for k in show)
    mesh = f'<g id="{gid}-mesh">' + line(110, mesh_y, 970, mesh_y, "#5a5e6a", 5) + "".join(line(x, mesh_y - 6, x, mesh_y + 6, "#5a5e6a", 3) for x in range(130, 970, 40)) + '</g>'
    return f'<g id="{gid}"><rect x="0" y="560" width="1080" height="1140" fill="#060708"/>{g}{mesh}</g>'


def sitter(mid, x=540, y=1300, s=0.7, style="neon", pose=None):
    p = dict(SIT)
    p.update(pose or {})
    return f'<g id="{mid}-w">{mascot(mid, x, y + 20 * s, s, pose=p, style=style)}</g>'


# ---------------------------------------------------------------- S01 cold open: sitting in the foam, the heartbeat booming → pull out
s, e = 0.0, cut(14)
svg = chamber("c1") + sitter("m1", 540, 1300, 0.75)
ep.scene("s01", s, e, svg, origin="50% 52%", custom_cam=True, fx=[(s, e, "ecg", dict(x0=160, x1=920, y=1500, amp=110, period=420, speed=380))])
ep.js(f'tl.fromTo("#s01-cam",{{scale:2.6}},{{scale:2.7,duration:{W(4) - 0.15:.3f},ease:"none"}},0);')
ep.js(f'tl.to("#s01-cam",{{scale:1.0,duration:0.9,ease:"power2.inOut"}},{W(4) - 0.15:.3f});')
t = 0.0
while t < e:
    ep.cue("heart.wav", t, 0.9)
    ep.js(f'tl.fromTo("#m1-head",{{attr:{{transform:"rotate(4,0,-492)"}}}},{{attr:{{transform:"rotate(0,0,-492)"}},duration:0.3,immediateRender:false}},{t:.3f});')
    t += 0.85
ep.floor(0, 0.0, 0.0, 0.01)
ep.cue("tinnitus.mp3", 0, 0.5)

# ---------------------------------------------------------------- S02 Minneapolis — a chamber covered in foam spikes: walls, ceiling, even under the floor
s, e = cut(14), cut(28)
html = '<div class="lbl" id="s02-l" style="top:1080px;color:#F2EEEA;font-size:52px;">MINNEAPOLIS</div>'
ep.scene("s02", s, e, chamber("c2"), html, origin="50% 58%", drift=0.02)
ep.pop("#s02-l", W(14) - 0.05, 0.2, 1.3, "power3.out")
for sel, t in (("#c2-left, #c2-right", W(22)), ("#c2-ceil", W(23)), ("#c2-floor", W(25) - 0.05)):
    ep.js(f'tl.fromTo("{sel}",{{opacity:0,scale:1.1,transformOrigin:"50% 50%"}},{{opacity:1,scale:1,duration:0.25,ease:"power3.out",immediateRender:false}},{t - 0.05:.3f});')
    ep.js(f'gsap.set("{sel}",{{opacity:0}});')
    ep.cue("pop.mp3", t, 0.4)
ep.js(f'tl.fromTo("#c2-mesh",{{opacity:0}},{{opacity:1,duration:0.3,immediateRender:false}},{W(26) - 0.05:.3f});')
ep.js('gsap.set("#c2-mesh",{opacity:0});')
ep.floor(s, 0.0, 0.0)

# ---------------------------------------------------------------- S03 it swallows 99.99 percent of all sound
s, e = cut(28), cut(38)
rings = "".join(f'<circle class="s03-r" cx="540" cy="1130" r="40" fill="none" stroke="#F2EEEA" stroke-width="6" opacity="0"/>' for _ in range(6))
html = '<div class="num" id="s03-n" style="top:880px;font-size:170px;color:#F2EEEA;text-shadow:0 0 20px rgba(255,255,255,.5);">0%</div><div class="lbl" style="top:1070px;">OF SOUND ABSORBED</div>'
ep.scene("s03", s, e, chamber("c3", show=("ceil", "floor", "left", "right")) + rings, html, origin="50% 58%")
ep.js(f'tl.fromTo(".s03-r",{{scale:0.5,opacity:0.9,svgOrigin:"540 1130"}},{{scale:12,opacity:0,svgOrigin:"540 1130",duration:1.0,stagger:{{each:0.3,repeat:{int((e - s) / 1.8)}}},ease:"power1.out",immediateRender:false}},{s:.3f});')
ep.js(f'(function(){{var el=document.getElementById("s03-n");var o={{v:0}};tl.to(o,{{v:99.99,duration:{WE(37) - W(30):.3f},ease:"expo.out",onUpdate:function(){{el.textContent=o.v.toFixed(2)+"%";}}}},{W(30) - 0.1:.3f});}})();')
ep.floor(s, 0.0, 0.0)

# ---------------------------------------------------------------- S04 you step inside, the heavy door closes — and the world goes silent
s, e = cut(38), cut(50)
door = (f'<rect x="-100" y="560" width="1280" height="1140" fill="#060708"/>' + glow(N("M 300 700 L 780 700 L 780 1600 L 300 1600 Z", fill="none", sw=10, cw=3))
        + f'<rect id="s04-d" x="300" y="700" width="480" height="900" fill="#2a2c34" stroke="{FOAM_RIM}" stroke-width="8"/>' + f'<g id="s04-light"><rect x="306" y="706" width="468" height="888" fill="#E6E2D8" opacity="0.18"/></g>')
html = '<div class="num" id="s04-db" style="top:600px;font-size:110px;color:#F2EEEA;text-shadow:none;">40 dB</div>'
ep.scene("s04", s, e, door + sitter("m4", 540, 1560, 0.42), html, origin="50% 55%", fx=[(s, W(47), "ecg", dict(x0=80, x1=1000, y=1730, amp=80)),
                                                                                        (W(47), e, "ecg", dict(x0=80, x1=1000, y=1730, amp=0.5))])
ep.js(f'gsap.set("#s04-d",{{scaleX:0,transformOrigin:"0% 50%"}});')
ep.js(f'tl.to("#s04-d",{{scaleX:1,transformOrigin:"0% 50%",duration:0.6,ease:"power2.in"}},{W(42) - 0.2:.3f});')
ep.js(f'(function(){{var el=document.getElementById("s04-db");var o={{v:40}};tl.to(o,{{v:-9,duration:{WE(49) - W(45):.3f},ease:"expo.out",onUpdate:function(){{var n=Math.round(o.v);el.textContent=(n<0?"−":"")+Math.abs(n)+" dB";}}}},{W(45) - 0.1:.3f});}})();')
ep.shake("#s04-shake", W(42) + 0.4, 0.3, 12)
ep.cue("heavy_door.mp3", W(42) + 0.3, 1.0)
ep.floor(s, 0.0, 0.0)

# ---------------------------------------------------------------- S05 at first, it's peaceful
s, e = cut(50), cut(54)
ep.scene("s05", s, e, chamber("c5") + sitter("m5", 540, 1300, 0.75), origin="50% 55%", drift=0.02)
ep.js(f'tl.to("#m5-w",{{y:-6,duration:1.0,yoyo:true,repeat:{int((e - s) / 1.0)},ease:"sine.inOut"}},{s:.3f});')
ep.floor(s, 0.0, 0.0)

# ---------------------------------------------------------------- S06 then you start to hear things — your heartbeat, loud, like a drum
s, e = cut(54), cut(66)
hr = "".join(f'<circle class="s06-r" cx="540" cy="800" r="200" fill="none" stroke="#FF3B36" stroke-width="6" opacity="0"/>' for _ in range(3))
ep.scene("s06", s, e, hr + glow(N(HEART, fill="#2a0a0c"), gid="s06-h"), origin="50% 45%", fx=[(W(60), e, "ecg", dict(x0=60, x1=1020, y=1300, amp=160, period=420, speed=380))])
t = W(60) - 0.05
while t < e:
    ep.js(f'tl.fromTo("#s06-h",{{scale:1.25,svgOrigin:"540 780"}},{{scale:1,svgOrigin:"540 780",duration:0.4,ease:"power3.out",immediateRender:false}},{t:.3f});')
    ep.js(f'tl.fromTo(".s06-r",{{scale:0.8,opacity:0.8,svgOrigin:"540 800"}},{{scale:2.6,opacity:0,svgOrigin:"540 800",duration:0.7,stagger:0.1,immediateRender:false}},{t:.3f});')
    ep.shake("#s06-shake", t, 0.15, 8)
    ep.cue("heart.wav", t, 1.0)
    t += 0.8
ep.cue("tinnitus.mp3", s, 0.4)
ep.floor(s, 0.35, 0.0)

# ---------------------------------------------------------------- S07 blood rushing past your ears — your stomach — your joints creaking
s, e = cut(66), cut(80)
y0, sc = 1680, 1.4
r7 = random.Random(7)
cells = "".join(f'<circle class="s07-c" cx="{540 + r7.uniform(-30, 30):.0f}" cy="{y0 - r7.uniform(420, 520) * sc:.0f}" r="{r7.uniform(7, 12):.0f}" fill="#FF2A33" filter="url(#glowS)"/>' for _ in range(16))
stomach = f'<ellipse id="s07-st" cx="560" cy="{y0 - 330 * sc:.0f}" rx="70" ry="44" fill="#FF8A3A" opacity="0" filter="url(#glowO)"/>'
joints = "".join(f'<circle class="s07-j" cx="{540 + dx * sc:.0f}" cy="{y0 - dy * sc:.0f}" r="22" fill="#FFE08A" opacity="0" filter="url(#glowG)"/>' for dx, dy in ((-84, 340), (84, 340), (-36, 134), (36, 134)))
svg = mascot("m7", 540, y0, sc, style="xray") + cells + stomach + joints
html = ('<div class="lbl" id="s07-a" style="top:600px;color:#FF6A6A;">BLOOD</div><div class="lbl" id="s07-b" style="top:600px;color:#FFB070;">STOMACH</div>'
        '<div class="lbl" id="s07-c" style="top:600px;color:#FFE08A;">JOINTS</div>')
ep.scene("s07", s, e, svg, html, origin="50% 55%")
ep.js(f'tl.fromTo(".s07-c",{{y:200,opacity:0}},{{y:-60,opacity:1,duration:0.6,stagger:{{each:0.06,repeat:{int((W(71) - W(66)) / 1.0)}}},ease:"power1.out",immediateRender:false}},{W(66) - 0.05:.3f});')
ep.js(f'tl.to(".s07-c",{{opacity:0,duration:0.2}},{W(71) - 0.1:.3f});')
ep.js(f'tl.to("#s07-st",{{opacity:0.9,duration:0.2,yoyo:true,repeat:3}},{W(72) - 0.1:.3f});')
ep.js(f'tl.to(".s07-j",{{opacity:1,duration:0.08,stagger:0.25,yoyo:true,repeat:1}},{W(74):.3f});')
for sel, a, b in (("#s07-a", W(66), W(71)), ("#s07-b", W(71), W(73)), ("#s07-c", W(73), e)):
    ep.js(f'tl.set("{sel}",{{opacity:0}},0); tl.set("{sel}",{{opacity:1}},{a - 0.05:.3f}); tl.set("{sel}",{{opacity:0}},{b - 0.05:.3f});')
ep.cue("blood_rush.mp3", W(66), 0.9)
ep.cue("rock_scrape.mp3", W(74), 0.3)
ep.cue("wood_creak.mp3", W(75), 0.35)
ep.floor(s, 0.35, 0.0)

# ---------------------------------------------------------------- S08 without echoes your brain can't tell where you are — you lose your balance, you sit down
s, e = cut(80), cut(98)
svg = chamber("c8") + f'<g id="s08-m">{mascot("m8", 540, 1300, 0.75, pose=dict(uarmL=60, uarmR=-60))}</g>'
ep.scene("s08", s, e, svg, origin="50% 55%", custom_cam=True)
r8 = random.Random(8)
for k in range(int((W(95) - W(85)) / 0.5)):
    ep.js(f'tl.to("#s08-cam",{{rotation:{r8.uniform(-7, 7):.1f},duration:0.5,ease:"sine.inOut"}},{W(85) + k * 0.5:.3f});')
    if W(89) + k * 0.5 < W(95):
        ep.js(f'tl.to("#s08-m",{{rotation:{r8.uniform(-14, 14):.1f},svgOrigin:"540 1300",duration:0.5,ease:"sine.inOut"}},{W(89) + k * 0.5:.3f});')
ep.js(f'tl.to("#s08-cam",{{rotation:0,duration:0.4}},{W(95):.3f});')
ep.js(f'tl.to("#s08-m",{{rotation:0,y:60,svgOrigin:"540 1300",duration:0.4,ease:"power2.in"}},{W(95):.3f});')
for nm, a in SIT.items():
    ep.rot(f"#m8-{nm}", W(95), 0.4, a, "power2.in")
ep.cue("tinnitus.mp3", W(85), 0.5)
ep.cue("lid_knock.mp3", W(95) + 0.35, 0.5)
ep.floor(s, 0.0, 0.0)

# ---------------------------------------------------------------- S09 then your brain, starving for sound, starts making it up
s, e = cut(98), cut(108)
waves = "".join(f'<path class="s09-w" d="M {540 - 260 + k * 20} 1000 Q 540 {700 - k * 20} {540 + 260 - k * 20} 1000" fill="none" stroke="#FFE08A" stroke-width="5" opacity="0" filter="url(#glowG)"/>' for k in range(5))
ep.scene("s09", s, e, brain_svg(540, 1050, 520, 440, gid="s09-b", seed=9) + waves, origin="50% 55%")
ep.js(f'tl.fromTo(".s09-w",{{opacity:0,y:0}},{{opacity:1,y:-200,duration:0.8,stagger:{{each:0.15,repeat:{int((e - W(104)) / 1.5)}}},ease:"power1.out",immediateRender:false}},{W(104) - 0.1:.3f});')
ep.cue("glitch.mp3", W(104), 0.4)
ep.floor(s, 0.35, 0.0)

# ---------------------------------------------------------------- S10 some people hear music — some hear voices
s, e = cut(108), cut(115)
ghosts = "".join(f'<g class="s10-g"><ellipse cx="{x}" cy="{y}" rx="60" ry="80" fill="#9aa4b4" opacity="0.25" filter="url(#soft2)"/><ellipse cx="{x - 18}" cy="{y - 10}" rx="9" ry="14" fill="#010101"/><ellipse cx="{x + 18}" cy="{y - 10}" rx="9" ry="14" fill="#010101"/><ellipse cx="{x}" cy="{y + 30}" rx="12" ry="18" fill="#010101"/></g>' for x, y in ((220, 1000), (860, 940), (300, 1450), (800, 1500)))
ep.scene("s10", s, e, chamber("c10") + sitter("m10", 540, 1300, 0.75) + ghosts, origin="50% 55%",
         fx=[(W(110) - 0.1, e, "notes", dict(n=10, cx=540, cy=1000, h=420, drift=-80))])
ep.js(f'tl.fromTo(".s10-g",{{opacity:0,scale:0.6,transformOrigin:"50% 50%"}},{{opacity:1,scale:1,duration:0.4,stagger:0.15,immediateRender:false}},{W(113) - 0.1:.3f});')
ep.js('gsap.set(".s10-g",{opacity:0});')
ep.cue("muffled_voices.mp3", W(113), 0.7)
ep.floor(s, 0.0, 0.0)

# ---------------------------------------------------------------- S11 most visitors don't last long before they ask to get out
s, e = cut(115), cut(126)
door11 = f'<rect x="-100" y="560" width="1280" height="1140" fill="#060708"/><rect x="300" y="700" width="480" height="900" fill="#2a2c34" stroke="{FOAM_RIM}" stroke-width="8"/>'
fist = mascot("m11", 470, 1600, 0.75, pose=dict(uarmR=-150, farmR=-10, uarmL=20))
html = '<div class="num" id="s11-n" style="top:600px;font-size:110px;">LET ME OUT</div>'
ep.scene("s11", s, e, door11 + fist, html, origin="50% 55%")
for k in range(int((e - W(121)) / 0.35)):
    t = W(121) + k * 0.35
    ep.rot("#m11-uarmR", t, 0.12, -120, "power2.in")
    ep.rot("#m11-uarmR", t + 0.12, 0.2, -150, "power2.out")
    ep.shake("#s11-shake", t + 0.1, 0.12, 6)
    ep.cue("lid_knock.mp3", t + 0.1, 0.6)
ep.pop("#s11-n", W(122) - 0.05, 0.2, 1.4, "power3.out")
ep.floor(s, 0.3, 0.0)

# ---------------------------------------------------------------- S12 then someone turns off the lights
s, e = cut(126), cut(132)
svg = chamber("c12") + sitter("m12", 540, 1300, 0.75) + '<rect id="s12-off" x="-100" y="-100" width="1280" height="2200" fill="#010101" opacity="0"/>'
ep.scene("s12", s, e, svg, origin="50% 55%", drift=0.03)
ep.js(f'tl.to("#s12-off",{{opacity:0.97,duration:0.05}},{W(130) - 0.05:.3f});')
ep.cue("lid_knock.mp3", W(130) - 0.08, 0.4)
ep.floor(s, 0.0, 0.0)

# ---------------------------------------------------------------- ending
ep.ending(cut(132), 135)
ep.hook("THE *QUIETEST* ROOM", "ON EARTH")
ep.write(red=["quietest", "foam", "floor", "sound", "closes", "silent", "peaceful", "heartbeat", "drum", "ears", "creaking", "balance", "down", "music", "voices", "out", "lights"])
