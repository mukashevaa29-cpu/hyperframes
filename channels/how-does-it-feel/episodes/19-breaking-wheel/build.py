"""Episode 19 — How does it feel? When they break you on the wheel."""
import math, os, random, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../kit"))
from lib import *  # noqa

ep = Episode(__file__)
W, WE, cut = ep.W, ep.WE, ep.cut
WOOD = "#2a1208"
LAMP, LAMP_CORE = "#E8B040", "#FFE08A"
X_POSE = dict(uarmL=135, farmL=0, uarmR=-135, farmR=0, thighL=28, shinL=0, thighR=-28, shinR=0)


def town(y=1500, seed=1, lit=True):
    r = random.Random(seed)
    out, x = "", -40
    while x < 1120:
        w, h = r.uniform(80, 150), r.uniform(160, 380)
        roof = f"L {x + w / 2:.0f} {y - h - r.uniform(40, 90):.0f}" if r.random() < 0.6 else ""
        out += f'<path d="M {x:.0f} {y} L {x:.0f} {y - h:.0f} {roof} L {x + w:.0f} {y - h:.0f} L {x + w:.0f} {y} Z" fill="#0a0606" stroke="#3a1612" stroke-width="4"/>'
        if lit:
            for k in range(int(h / 60)):
                if r.random() < 0.5:
                    out += f'<rect x="{x + r.uniform(12, w - 30):.0f}" y="{y - h + 30 + k * 60:.0f}" width="16" height="22" fill="{LAMP_CORE}" opacity="{r.uniform(0.4, 0.9):.2f}"/>'
        x += w + r.uniform(0, 20)
    spire = f'<path d="M 860 {y - 380} L 900 {y - 640} L 940 {y - 380} Z" fill="#0a0606" stroke="#3a1612" stroke-width="4"/><rect x="850" y="{y - 380}" width="100" height="380" fill="#0a0606" stroke="#3a1612" stroke-width="4"/>'
    return f'<g>{out}{spire}</g>'


def wheel(gid, cx, cy, r=300):
    spokes = "".join(line(cx + 40 * math.cos(a), cy + 40 * math.sin(a), cx + (r - 14) * math.cos(a), cy + (r - 14) * math.sin(a), RED, 12) +
                     line(cx + 40 * math.cos(a), cy + 40 * math.sin(a), cx + (r - 14) * math.cos(a), cy + (r - 14) * math.sin(a), CORE, 4)
                     for a in [k * math.pi / 6 for k in range(12)])
    rim = (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{RED}" stroke-width="30"/><circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{CORE}" stroke-width="6"/>'
           f'<circle cx="{cx}" cy="{cy}" r="40" fill="{WOOD}" stroke="{RED}" stroke-width="10"/>')
    return f'<g id="{gid}"><g filter="url(#glow)">{spokes}{rim}</g></g>'


def bound(mid, cx, cy, s, style="neon", ropes=True, mouth_open=False):
    """you, spread on the wheel; the body centre sits on the hub."""
    feet = cy + 330 * s
    m = mascot(mid, cx, feet, s, pose=X_POSE, style=style, mouth_open=mouth_open)
    rp = ""
    if ropes:
        for hx, hy in ((cx - 254 * s, feet - 628 * s), (cx + 254 * s, feet - 628 * s), (cx - 161 * s, feet - 28 * s), (cx + 161 * s, feet - 28 * s)):
            rp += f'<g class="{mid}-rope">' + line(hx - 26 * s, hy - 14 * s, hx + 26 * s, hy + 14 * s, LAMP, 8 * s + 4) + line(hx - 26 * s, hy + 14 * s, hx + 26 * s, hy - 14 * s, LAMP, 8 * s + 4) + '</g>'
    return f'<g id="{mid}-w">{m}<g filter="url(#glowG)">{rp}</g></g>'


def hooded(mid, x, y, s=1.0, bar_up=False):
    pose = dict(uarmR=-150 if bar_up else -40, farmR=-20 if bar_up else -20, uarmL=20)
    m = mascot(mid, x, y, s, pose=pose, style="dim")
    hood = f'<path d="M {x - 70 * s:.0f} {y - 500 * s:.0f} L {x:.0f} {y - 700 * s:.0f} L {x + 70 * s:.0f} {y - 500 * s:.0f} Z" fill="#0c0a0c" stroke="#555" stroke-width="5"/>'
    eyes = f'<ellipse cx="{x - 22 * s:.0f}" cy="{y - 560 * s:.0f}" rx="{10 * s:.0f}" ry="{6 * s:.0f}" fill="#FF3B36"/><ellipse cx="{x + 22 * s:.0f}" cy="{y - 560 * s:.0f}" rx="{10 * s:.0f}" ry="{6 * s:.0f}" fill="#FF3B36"/>'
    return f'<g id="{mid}-g">{m}{hood}{eyes}</g>'


def crowd(cls, y=1650, n=16, seed=3, eyes=True):
    r = random.Random(seed)
    out = ""
    for k in range(n):
        x = 40 + k * (1000 / (n - 1)) + r.uniform(-20, 20)
        yy = y + r.uniform(-20, 30)
        e = (f'<circle cx="{x - 10:.0f}" cy="{yy - 70:.0f}" r="5" fill="#FF3B36"/><circle cx="{x + 10:.0f}" cy="{yy - 70:.0f}" r="5" fill="#FF3B36"/>' if eyes else "")
        out += (f'<g class="{cls}"><path d="M {x - 60:.0f} {yy + 120:.0f} Q {x - 56:.0f} {yy - 20:.0f} {x:.0f} {yy - 20:.0f} Q {x + 56:.0f} {yy - 20:.0f} {x + 60:.0f} {yy + 120:.0f} Z" fill="#0a0606" stroke="#3a1612" stroke-width="4"/>'
                f'<circle cx="{x:.0f}" cy="{yy - 70:.0f}" r="40" fill="#0a0606" stroke="#3a1612" stroke-width="4"/>{e}</g>')
    return out


def pole(x, top, bottom=1600):
    return glow(N(f"M {x - 22} {bottom} L {x - 22} {top} L {x + 22} {top} L {x + 22} {bottom} Z", fill=WOOD, sw=10, cw=3))


def sky(gid, c0, c1):
    return (f'<defs><linearGradient id="{gid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c0}"/><stop offset="1" stop-color="{c1}"/></linearGradient></defs>'
            f'<rect x="-100" y="-100" width="1280" height="2200" fill="url(#{gid})"/>')


# ---------------------------------------------------------------- S01 cold open: bound on the wheel, the bar comes down → pull out
s, e = 0.0, cut(11)
svg = town(1700, 1) + wheel("w1", 540, 1000, 330) + bound("m1", 540, 1000, 0.75, mouth_open=True) + crowd("s01-c", 1760, 14, 1)
ep.scene("s01", s, e, svg, origin="50% 52%", custom_cam=True, fx=[(s, e, "embers", dict(n=30, x0=0, x1=1080, y0=600, y1=1700, sp=80))])
ep.js(f'tl.fromTo("#s01-cam",{{scale:2.2}},{{scale:2.3,duration:{W(4) - 0.15:.3f},ease:"none"}},0);')
ep.js(f'tl.to("#s01-cam",{{scale:1.0,duration:0.9,ease:"power2.inOut"}},{W(4) - 0.15:.3f});')
for t in (0.25, 1.35, 2.6):
    ep.flash(t, 0.35, 0.3)
    ep.shake("#s01-shake", t, 0.3, 16)
    ep.cue("bone_crack.mp3", t, 0.9)
ep.floor(0, 0.5, 0.2, 0.01)
ep.cue("crowd_murmur.mp3", 0, 0.5)
ep.cue("sub.wav", 0, 0.6)

# ---------------------------------------------------------------- S02 accused of murder — the trial is short — guilty
s, e = cut(11), cut(20)
bench = glow(N("M 140 900 L 940 900 L 940 1080 L 140 1080 Z", fill=WOOD, sw=12, cw=4))
judges = "".join(hooded(f"j{k}", 300 + k * 240, 900, 0.42) for k in range(3))
stamp = f'<g id="s02-g"><rect x="250" y="940" width="580" height="120" fill="none" stroke="#FF3B36" stroke-width="10" transform="rotate(-6 540 1000)"/></g>'
gavel = f'<g id="s02-gv"><g transform="translate(860,860)">' + line(0, 0, -90, -60, LAMP, 12) + f'<rect x="-130" y="-100" width="70" height="44" rx="8" fill="{WOOD}" stroke="{LAMP}" stroke-width="6" transform="rotate(-34 -95 -78)"/></g></g>'
svg = judges + bench + gavel + mascot("m2", 540, 1560, 0.55, style="xray")
html = '<div class="num" id="s02-gt" style="top:948px;font-size:110px;transform:rotate(-6deg);">GUILTY</div><div class="lbl" id="s02-l" style="top:1115px;color:#FF6A6A;">ACCUSED OF MURDER</div>'
ep.scene("s02", s, e, svg + stamp, html, origin="50% 55%")
ep.show("#s02-l", W(12) - 0.05, 0.2)
ep.js(f'tl.fromTo("#s02-gt, #s02-g",{{scale:2.2,opacity:0,transformOrigin:"50% 50%"}},{{scale:1,opacity:1,duration:0.14,ease:"power4.in",immediateRender:false}},{W(19) - 0.12:.3f});')
ep.js('gsap.set("#s02-gt, #s02-g",{opacity:0});')
ep.js(f'tl.fromTo("#s02-gv",{{rotation:0,svgOrigin:"860 860"}},{{rotation:-35,svgOrigin:"860 860",duration:0.12,yoyo:true,repeat:1,ease:"power2.in",immediateRender:false}},{W(19) - 0.25:.3f});')
ep.shake("#s02-shake", W(19), 0.35, 16)
ep.cue("lid_knock.mp3", W(19) - 0.03, 1.0)
ep.cue("impact-bass-1.mp3", W(19), 0.8)
ep.floor(s, 0.3, 0.0)

# ---------------------------------------------------------------- S03 at dawn the whole town gathers in the square
s, e = cut(20), cut(29)
svg = sky("s03-sk", "#0a0606", "#5a1a08") + f'<circle cx="300" cy="1500" r="110" fill="#FFB040" opacity="0.8" filter="url(#glowO)"/>' + town(1520, 3) + crowd("s03-c", 1640, 18, 3)
html = '<div class="lbl" id="s03-l" style="top:620px;">EUROPE · 1500s–1800s</div>'
ep.scene("s03", s, e, svg, html, origin="50% 60%")
ep.js(f'tl.fromTo(".s03-c",{{y:260,opacity:0}},{{y:0,opacity:1,duration:0.3,stagger:{{each:0.12,from:"random"}},ease:"power2.out",immediateRender:false}},{W(22) - 0.1:.3f});')
ep.js('gsap.set(".s03-c",{opacity:0});')
ep.show("#s03-l", s + 0.1, 0.3)
ep.cue("crowd_murmur.mp3", W(22), 0.7)
ep.floor(s, 0.4, 0.2)

# ---------------------------------------------------------------- S04 in the middle stands a huge wooden wheel
s, e = cut(29), cut(37)
svg = sky("s04-sk", "#0a0606", "#3a1206") + town(1560, 4) + f'<g id="s04-wh">{wheel("w4", 540, 1080, 360)}</g>' + crowd("s04-c", 1720, 14, 4)
ep.scene("s04", s, e, svg, origin="50% 55%", drift=0.02)
ep.js(f'tl.fromTo("#s04-wh",{{scale:0.3,opacity:0,svgOrigin:"540 1080"}},{{scale:1,opacity:1,svgOrigin:"540 1080",duration:0.6,ease:"back.out(1.4)",immediateRender:false}},{W(34) - 0.2:.3f});')
ep.js('gsap.set("#s04-wh",{opacity:0});')
ep.js(f'tl.to("#w4",{{rotation:30,svgOrigin:"540 1080",duration:{e - W(34):.3f},ease:"power1.out"}},{W(34):.3f});')
ep.cue("wood_creak.mp3", W(34), 0.8)
ep.floor(s, 0.4, 0.0)

# ---------------------------------------------------------------- S05 they tie you to it — you pull against the ropes, they only get tighter
s, e = cut(37), cut(56)
svg = wheel("w5", 540, 1100, 380) + bound("m5", 540, 1100, 0.95, mouth_open=True)
ep.scene("s05", s, e, svg, origin="50% 57%", drift=0.02)
ep.js(f'tl.fromTo(".m5-rope",{{scale:0,opacity:0,transformOrigin:"50% 50%"}},{{scale:1,opacity:1,duration:0.2,stagger:0.18,ease:"back.out(3)",immediateRender:false}},{W(38) - 0.1:.3f});')
ep.js('gsap.set(".m5-rope",{opacity:0});')
r5 = random.Random(5)
for k in range(int((W(52) - W(47)) / 0.1)):
    ep.js(f'tl.set("#m5-w",{{x:{r5.uniform(-10, 10):.1f},y:{r5.uniform(-8, 8):.1f}}},{W(47) + k * 0.1:.3f});')
ep.js(f'tl.set("#m5-w",{{x:0,y:0}},{W(52):.3f});')
ep.js(f'tl.to(".m5-rope line",{{attr:{{"stroke-width":18}},stroke:"#FF6A1A",duration:0.4}},{W(55) - 0.2:.3f});')
ep.cue("wood_creak.mp3", W(47), 0.6)
ep.cue("impact-bass-2.mp3", W(55) - 0.1, 0.5)
ep.floor(s, 0.45, 0.0)

# ---------------------------------------------------------------- S06 the executioner lifts a heavy iron bar
s, e = cut(56), cut(63)
bar = f'<g id="s06-bar"><g transform="translate(870,1080)">' + line(0, 0, 0, -460, "#BDB5B5", 22) + line(0, 0, 0, -460, "#F2EEEA", 6) + '</g></g>'
svg = wheel("w6", 380, 1100, 300) + bound("m6", 380, 1100, 0.75) + hooded("x6", 860, 1640, 1.0) + bar
ep.scene("s06", s, e, svg, origin="55% 55%")
ep.js(f'tl.fromTo("#x6-g, #s06-bar",{{x:420}},{{x:0,duration:0.6,ease:"power2.out",immediateRender:false}},{s:.3f});')
ep.js(f'tl.fromTo("#s06-bar",{{rotation:60,svgOrigin:"870 1080"}},{{rotation:-10,svgOrigin:"870 1080",duration:{W(62) - W(58) + 0.3:.3f},ease:"power2.inOut",immediateRender:false}},{W(58) - 0.1:.3f});')
ep.js(f'gsap.set("#s06-bar",{{rotation:60,svgOrigin:"870 1080"}});')
ep.cue("rock_scrape.mp3", W(58), 0.3)
ep.floor(s, 0.45, 0.0)

# ---------------------------------------------------------------- S07 and breaks your bones — one by one — shins, thighs, arms
s, e = cut(63), cut(76)
cs = 0.95
feet = 1100 + 330 * cs
marks = {
    "shin": [(540 + sx * (36 + 200 * math.sin(math.radians(28))) * cs, feet - 80 * cs) for sx in (-1, 1)],
    "thigh": [(540 + sx * (36 + 70 * math.sin(math.radians(28))) * cs, feet - 200 * cs) for sx in (-1, 1)],
    "arm": [(540 + sx * (84 + 120 * math.sin(math.radians(135))) * cs, feet - (458 + 120 * math.cos(math.radians(45))) * cs) for sx in (-1, 1)],
}
crk = ""
for k, pts in marks.items():
    crk += f'<g id="s07-{k}" opacity="0" filter="url(#glowS)">' + "".join(f'<path d="M {x - 22:.0f} {y - 16:.0f} L {x + 4:.0f} {y + 4:.0f} L {x - 6:.0f} {y + 10:.0f} L {x + 22:.0f} {y + 22:.0f}" fill="none" stroke="#FFFFFF" stroke-width="7"/><circle cx="{x:.0f}" cy="{y:.0f}" r="30" fill="#FF2A33" opacity="0.5"/>' for x, y in pts) + '</g>'
svg = wheel("w7", 540, 1100, 380) + bound("m7", 540, 1100, cs, mouth_open=True) + crk
ep.scene("s07", s, e, svg, origin="50% 57%", drift=0.02)
for t, k in ((W(64), None), (W(71), "shin"), (W(73), "thigh"), (W(75), "arm")):
    ep.flash(t - 0.03, 0.55, 0.3)
    ep.shake("#s07-shake", t - 0.03, 0.35, 20)
    ep.cue("bone_crack.mp3", t - 0.06, 1.0)
    if k:
        ep.show(f"#s07-{k}", t - 0.03, 0.05)
ep.floor(s, 0.55, 0.4)

# ---------------------------------------------------------------- S08 the crowd doesn't look away
s, e = cut(76), cut(81)
svg = sky("s08-sk", "#0a0606", "#2a0a04") + crowd("s08-c", 1300, 9, 8) + crowd("s08-d", 1560, 8, 18)
ep.scene("s08", s, e, f'<g transform="translate(540,1300) scale(1.6) translate(-540,-1300)">{svg}</g>', origin="50% 55%", drift=0.04)
ep.cue("crowd_murmur.mp3", s, 0.8)
ep.floor(s, 0.3, 0.0)

# ---------------------------------------------------------------- S09 then they raise the wheel on a tall pole, with you still on it
s, e = cut(81), cut(95)
svg = sky("s09-sk", "#0a0606", "#2a0a04") + town(1650, 9) + pole(540, 760, 1700) + f'<g id="s09-up">{wheel("w9", 540, 760, 230)}{bound("m9", 540, 760, 0.55)}</g>' + crowd("s09-c", 1760, 14, 9)
ep.scene("s09", s, e, svg, origin="50% 50%")
ep.js(f'tl.fromTo("#s09-up",{{y:900}},{{y:0,duration:{W(89) - W(83) + 0.4:.3f},ease:"power2.inOut",immediateRender:false}},{W(83) - 0.1:.3f});')
ep.cue("wood_creak.mp3", W(83), 0.9)
ep.cue("wood_creak.mp3", W(83) + 2.8, 0.7)
ep.floor(s, 0.3, 0.0)

# ---------------------------------------------------------------- S10 you hang above the square, all night, in the cold
s, e = cut(95), cut(105)
svg = sky("s10-sk", "#02040e", "#0a1430") + f'<circle cx="820" cy="700" r="70" fill="#E6EEFF" opacity="0.9" filter="url(#glowB)"/>' + town(1650, 10, lit=False) + pole(540, 780, 1700) + wheel("w10", 540, 780, 230) + bound("m10", 540, 780, 0.55, style="xray")
html = '<div class="num" id="s10-n" style="top:1720px;font-size:90px;color:#9FC8FF;text-shadow:0 0 18px rgba(90,120,255,.9);">-2°C</div>'
ep.scene("s10", s, e, svg, origin="50% 40%", drift=0.02, fx=[(s, e, "ash", dict(n=80, sp=120, color="#E6EEFF"))])
ep.js(f'tl.to("#w10",{{rotation:6,svgOrigin:"540 780",duration:1.2,yoyo:true,repeat:{int((e - s) / 1.2)},ease:"sine.inOut"}},{s:.3f});')
ep.cue("wood_creak.mp3", s + 0.5, 0.6)
ep.floor(s, 0.0, 0.0)

# ---------------------------------------------------------------- S11 in the morning people come back to stare — some throw stones
s, e = cut(105), cut(116)
svg = sky("s11-sk", "#0a0606", "#6a2408") + f'<circle cx="240" cy="1450" r="120" fill="#FFB040" opacity="0.85" filter="url(#glowO)"/>' + town(1560, 11) + pole(540, 780, 1700) + wheel("w11", 540, 780, 230) + bound("m11", 540, 780, 0.55) + crowd("s11-c", 1720, 16, 11)
ep.scene("s11", s, e, svg, origin="50% 50%", fx=[(W(113), e, "sparks", dict(cx=540, cy=1600, n=14, r=1000, dur=0.9, color="#D8D2CC", g=-400, sz=12)),
                                                 (W(114), e, "sparks", dict(cx=540, cy=1600, n=10, r=900, dur=0.8, color="#D8D2CC", g=-500, sz=10))])
ep.js(f'tl.fromTo(".s11-c",{{y:260,opacity:0}},{{y:0,opacity:1,duration:0.3,stagger:{{each:0.1,from:"random"}},immediateRender:false}},{W(108) - 0.1:.3f});')
ep.js('gsap.set(".s11-c",{opacity:0});')
ep.shake("#s11-shake", W(114) + 0.3, 0.3, 10)
ep.cue("crowd_murmur.mp3", W(108), 0.6)
ep.cue("lid_knock.mp3", W(114) + 0.3, 0.6)
ep.floor(s, 0.3, 0.2)

# ---------------------------------------------------------------- S12 you can barely breathe — hours, sometimes days
s, e = cut(116), cut(126)
face = (f'<g id="s12-f"><ellipse cx="540" cy="1050" rx="260" ry="320" fill="#2A2426" stroke="{RED}" stroke-width="16" filter="url(#glow)"/>'
        + "".join(f'<path d="M {540 + sx * 105 - 55} 990 Q {540 + sx * 105} 1010 {540 + sx * 105 + 55} 990" fill="none" stroke="{CORE}" stroke-width="7"/>' for sx in (-1, 1))
        + f'<ellipse id="s12-mouth" cx="540" cy="1200" rx="40" ry="16" fill="#0a0505" stroke="{CORE}" stroke-width="5"/></g>')
html = '<div class="num" id="s12-n" style="top:1480px;font-size:120px;">1 HOUR</div>'
ep.scene("s12", s, e, face, html, origin="50% 55%", fx=[(s, e, "ecg", dict(x0=80, x1=1000, y=620, amp=100, period=380, period1=700, dur=e - s, speed=300))])
for k in range(int((e - s) / 1.4)):
    ep.js(f'tl.to("#s12-mouth",{{attr:{{ry:28}},duration:0.5,yoyo:true,repeat:1,ease:"sine.inOut"}},{s + k * 1.4:.3f});')
ep.js(f'(function(){{var el=document.getElementById("s12-n");var o={{v:1}};tl.to(o,{{v:72,duration:{WE(125) - W(120):.3f},ease:"power2.in",onUpdate:function(){{var n=Math.round(o.v);el.textContent=n<24?(n+(n==1?" HOUR":" HOURS")):(Math.floor(n/24)+(n<48?" DAY":" DAYS"));}}}},{W(120) - 0.1:.3f});}})();')
for t in (s, s + 1.4, s + 3.0, s + 4.8):
    ep.cue("heart.wav", t, 0.45)
ep.floor(s, 0.3, 0.0)

# ---------------------------------------------------------------- S13 your body stays up there for weeks, as a warning to everyone
s, e = cut(126), cut(140)
crows = "".join(f'<g class="s13-cr"><path d="M {x - 26} {y} Q {x - 12} {y - 14} {x} {y} Q {x + 12} {y - 14} {x + 26} {y}" fill="none" stroke="#0a0606" stroke-width="7"/></g>' for x, y in ((380, 660), (700, 620), (600, 600), (460, 720), (760, 710)))
svg = sky("s13-sk", "#1a0606", "#3a1206") + town(1650, 13) + pole(540, 860, 1700) + wheel("w13", 540, 860, 230) + bound("m13", 540, 860, 0.55, style="dim", ropes=False) + crows
html = '<div class="num" id="s13-n" style="top:1360px;font-size:100px;">A WARNING</div>'
ep.scene("s13", s, e, svg, html, origin="50% 45%", drift=0.025)
ep.js(f'tl.to(".s13-cr",{{rotation:360,svgOrigin:"540 860",duration:{e - s:.3f},ease:"none"}},{s:.3f});')
ep.pop("#s13-n", W(137) - 0.05, 0.2, 1.4, "power3.out")
ep.cue("wood_creak.mp3", s, 0.6)
ep.floor(s, 0.3, 0.0)

# ---------------------------------------------------------------- ending
ep.ending(cut(140), 143)
ep.hook("BROKEN ON THE *WHEEL*", "MEDIEVAL EXECUTION")
ep.write(red=["wheel", "murder", "guilty", "square", "tighter", "iron", "bones", "shins", "thighs", "arms", "away", "pole", "cold", "stones", "breathe", "days", "warning"])
