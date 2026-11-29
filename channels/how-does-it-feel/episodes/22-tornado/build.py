"""Episode 22 — How does it feel? When a tornado picks you up (Matt Suter, Missouri, 2006)."""
import math, os, random, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../kit"))
from lib import *  # noqa
from lib import brain as brain_svg

ep = Episode(__file__)
W, WE, cut = ep.W, ep.WE, ep.cut
STORM, STORM2 = "#0e1a12", "#24402a"
LAMP, LAMP_CORE = "#E8B040", "#FFE08A"
GRASS = "#4ACF7A"
FLAIL = dict(uarmL=150, farmL=40, uarmR=-120, farmR=-50, thighL=40, shinL=-60, thighR=-30, shinR=50)


def sky(gid, c0="#060a08", c1=STORM2):
    return (f'<defs><linearGradient id="{gid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c0}"/><stop offset="1" stop-color="{c1}"/></linearGradient></defs>'
            f'<rect id="{gid}-r" x="-100" y="-100" width="1280" height="2200" fill="url(#{gid})"/>')


def funnel(gid, x, top, bot, w0=520, w1=60, n=14):
    out = ""
    for k in range(n):
        f = k / (n - 1)
        y = top + (bot - top) * f
        w = w0 + (w1 - w0) * f ** 0.8
        out += f'<ellipse class="{gid}-e" cx="{x}" cy="{y:.0f}" rx="{w / 2:.0f}" ry="{18 + 10 * (1 - f):.0f}" fill="none" stroke="#9aa89a" stroke-width="{6 - 3 * f:.1f}" opacity="{0.4 + 0.5 * (1 - f):.2f}"/>'
    body = f'<path d="M {x - w0 / 2} {top} Q {x - w0 * 0.2} {(top + bot) / 2} {x - w1 / 2} {bot} L {x + w1 / 2} {bot} Q {x + w0 * 0.2} {(top + bot) / 2} {x + w0 / 2} {top} Z" fill="#2a322c" opacity="0.85"/>'
    return f'<g id="{gid}">{body}{out}</g>'


def trailer(gid, x, y, s=1.0, lit=True):
    box = N(f"M {x - 300 * s:.0f} {y - 220 * s:.0f} L {x + 300 * s:.0f} {y - 220 * s:.0f} L {x + 300 * s:.0f} {y:.0f} L {x - 300 * s:.0f} {y:.0f} Z", fill="#141614", sw=10, cw=3)
    wins = "".join(f'<rect class="{gid}-win" x="{x + dx * s:.0f}" y="{y - 170 * s:.0f}" width="{90 * s:.0f}" height="{70 * s:.0f}" fill="{LAMP_CORE if lit else "#1a1c1a"}" opacity="0.85"/>' for dx in (-240, -110, 150))
    door = f'<rect x="{x + 20 * s:.0f}" y="{y - 180 * s:.0f}" width="{80 * s:.0f}" height="{180 * s:.0f}" fill="#0a0c0a" stroke="#6a6a6a" stroke-width="4"/>'
    wheels = "".join(f'<circle cx="{x + dx * s:.0f}" cy="{y + 20 * s:.0f}" r="{24 * s:.0f}" fill="#0a0a0a" stroke="#6a6a6a" stroke-width="5"/>' for dx in (-160, 160))
    return f'<g id="{gid}">' + glow(box) + wins + door + wheels + '</g>'


def debris(cls, n, seed, cx, cy, spread=420):
    r = random.Random(seed)
    out = ""
    for _ in range(n):
        x, y = cx + r.uniform(-spread, spread), cy + r.uniform(-spread, spread)
        w, h = r.uniform(30, 120), r.uniform(10, 24)
        out += f'<rect class="{cls}" x="{x - w / 2:.0f}" y="{y - h / 2:.0f}" width="{w:.0f}" height="{h:.0f}" fill="#2a1a10" stroke="#8a6a4a" stroke-width="3" transform="rotate({r.uniform(0, 180):.0f} {x:.0f} {y:.0f})"/>'
    return out


def ground(y=1500, trees=True, fence=False):
    g = f'<rect x="-100" y="{y}" width="1280" height="{2100 - y}" fill="#0a140c"/>' + hline(y, sw=10, cw=3)
    if trees:
        g += "".join(f'<path d="M {x} {y} L {x} {y - 60} M {x - 50} {y - 60} Q {x} {y - 200} {x + 50} {y - 60} Z" fill="#0c1a10" stroke="{GRASS}" stroke-width="4"/>' for x in (80, 180, 900, 1010))
    if fence:
        g += "".join(line(x, y, x, y - 70, "#8a6a4a", 6) for x in range(560, 760, 40)) + line(560, y - 50, 720, y - 50, "#8a6a4a", 5)
    return g


# ---------------------------------------------------------------- S01 cold open: tumbling through the air in the debris → pull out
s, e = 0.0, cut(10)
svg = sky("s01") + funnel("f1", 540, 300, 1700, 900, 160) + debris("s01-d", 16, 1, 540, 1000) + f'<g id="s01-m">{mascot("m1", 540, 1250, 0.6, pose=FLAIL, mouth_open=True)}</g>'
ep.scene("s01", s, e, svg, origin="50% 52%", custom_cam=True, fx=[(s, e, "ash", dict(n=120, sp=700, color="#9aa89a"))])
ep.js(f'tl.fromTo("#s01-cam",{{scale:2.0}},{{scale:2.1,duration:{W(4) - 0.15:.3f},ease:"none"}},0);')
ep.js(f'tl.to("#s01-cam",{{scale:1.0,duration:0.9,ease:"power2.inOut"}},{W(4) - 0.15:.3f});')
ep.js(f'tl.fromTo("#s01-m",{{rotation:0,svgOrigin:"540 1060"}},{{rotation:720,svgOrigin:"540 1060",duration:{e:.3f},ease:"none",immediateRender:false}},0);')
ep.js(f'tl.fromTo(".s01-d",{{rotation:0,svgOrigin:"540 1000"}},{{rotation:-540,svgOrigin:"540 1000",duration:{e:.3f},ease:"none",immediateRender:false}},0);')
ep.js(f'tl.fromTo(".f1-e",{{x:-20}},{{x:20,duration:0.3,stagger:0.05,yoyo:true,repeat:{int(e / 0.3)},ease:"sine.inOut",immediateRender:false}},0);')
ep.floor(0, 0.0, 0.0, 0.01)
ep.cue("tornado_roar.mp3", 0, 1.0)
ep.cue("sub.wav", 0, 0.6)

# ---------------------------------------------------------------- S02 Missouri, 2006
s, e = cut(10), cut(12)
html = '<div class="num" id="s02-d" style="top:620px;font-size:140px;">MISSOURI, 2006</div>'
ep.scene("s02", s, e, sky("s02", "#060a08", "#141e16") + ground(1500), html, origin="50% 55%")
ep.pop("#s02-d", s + 0.02, 0.18, 0.8)

# ---------------------------------------------------------------- S03 you're nineteen, staying at your grandmother's trailer
s, e = cut(12), cut(19)
html = '<div class="num" id="s03-n" style="top:620px;font-size:150px;">19</div><div class="lbl" style="top:780px;">YEARS OLD</div>'
svg = sky("s03", "#060a08", "#141e16") + ground(1500) + trailer("t3", 540, 1480, 1.0) + mascot("m3", 330, 1430, 0.22)
ep.scene("s03", s, e, svg, html, origin="50% 65%", drift=0.02)
ep.pop("#s03-n", W(13) - 0.05, 0.2, 1.4, "power3.out")
ep.floor(s, 0.0, 0.0)

# ---------------------------------------------------------------- S04 the sky turns green — the sirens start to wail
s, e = cut(19), cut(28)
siren = (glow(N("M 820 1500 L 820 900", fill="none", red="#8a8a8a", core="#d8d8d8", sw=10, cw=3) + '<rect x="790" y="880" width="60" height="640" fill="none"/>', f="glowStone")
         + f'<path d="M 760 880 L 880 880 L 900 830 L 740 830 Z" fill="#2a2a2a" stroke="#d8d8d8" stroke-width="5"/>'
         + "".join(f'<path class="s04-r" d="M {900 + k * 40} {820 - k * 30} Q {960 + k * 50} 855 {900 + k * 40} {890 + k * 30}" fill="none" stroke="#FF3B36" stroke-width="6" opacity="0"/>' for k in range(4)))
svg = sky("s04", "#060a08", "#141e16") + ground(1500) + trailer("t4", 400, 1480, 0.8) + siren
ep.scene("s04", s, e, svg, origin="55% 60%")
ep.js(f'tl.to("#s04-r",{{attr:{{fill:"#3a6a3a"}},duration:{W(23) - W(20):.3f}}},{W(20):.3f});')
ep.js(f'tl.fromTo(".s04-r",{{opacity:0}},{{opacity:1,duration:0.15,stagger:0.12,yoyo:true,repeat:{int((e - W(24)) / 0.5)},immediateRender:false}},{W(24) - 0.1:.3f});')
ep.cue("siren_wail.mp3", W(24) - 0.2, 0.9)
ep.floor(s, 0.0, 0.0)

# ---------------------------------------------------------------- S05 then you hear it — like a freight train, right outside the door
s, e = cut(28), cut(40)
svg = sky("s05", "#0a120c", "#3a6a3a") + f'<g id="s05-f">{funnel("f5", 540, 560, 1500, 1000, 200)}</g>' + ground(1500) + trailer("t5", 540, 1480, 0.8)
ep.scene("s05", s, e, svg, origin="50% 65%", fx=[(s, e, "ash", dict(n=90, sp=500, color="#9aa89a"))])
ep.js(f'tl.fromTo("#s05-f",{{scale:0.3,svgOrigin:"540 1500",opacity:0.6}},{{scale:1.1,svgOrigin:"540 1500",opacity:1,duration:{e - s:.3f},ease:"power2.in",immediateRender:false}},{s:.3f});')
ep.js(f'tl.fromTo(".f5-e",{{x:-24}},{{x:24,duration:0.25,stagger:0.04,yoyo:true,repeat:{int((e - s) / 0.25)},ease:"sine.inOut",immediateRender:false}},{s:.3f});')
ep.shake("#s05-shake", W(32), e - W(32), 7)
ep.cue("tornado_roar.mp3", W(30), 1.0)
ep.cue("tornado_roar.mp3", W(30) + 4.6, 0.9)
ep.floor(s, 0.0, 0.0)

# ---------------------------------------------------------------- S06 the walls shake — the windows explode
s, e = cut(40), cut(46)
room = glow(N("M 120 700 L 960 700 L 960 1500 L 120 1500 Z", fill="#0c0e0c", sw=12, cw=4))
wins = "".join(f'<rect x="{x}" y="820" width="240" height="220" fill="#2a3a2a" stroke="#d8d8d8" stroke-width="6" class="s06-w"/>' for x in (200, 640))
svg = room + wins + mascot("m6", 540, 1480, 0.75, mouth_open=True, pose=dict(uarmL=120, farmL=60, uarmR=-120, farmR=-60))
tw = W(44) - 0.05
ep.scene("s06", s, e, svg, origin="50% 55%", fx=[(tw, tw + 0.8, "sparks", dict(cx=320, cy=930, n=40, r=420, dur=0.8, color="#E6EEFF", g=300)),
                                                 (tw, tw + 0.8, "sparks", dict(cx=760, cy=930, n=40, r=420, dur=0.8, color="#E6EEFF", g=300))])
ep.shake("#s06-shake", W(41), e - W(41), 14)
ep.js(f'tl.to(".s06-w",{{attr:{{fill:"#010101"}},duration:0.05}},{tw:.3f});')
ep.flash(tw, 0.5, 0.3)
ep.cue("glass_burst.mp3", tw - 0.05, 1.0)
ep.floor(s, 0.0, 0.0)

# ---------------------------------------------------------------- S07 a lamp flies across the room and hits you in the head
s, e = cut(46), cut(58)
lampg = f'<g id="s07-l"><path d="M -60 0 L 60 0 L 40 -80 L -40 -80 Z" fill="{LAMP}" opacity="0.9"/>' + line(0, 0, 0, 120, "#d8d8d8", 8) + line(-40, 120, 40, 120, "#d8d8d8", 8) + '</g>'
svg = room + f'<g id="s07-m">{mascot("m7", 540, 1480, 0.75, mouth_open=True, pose=dict(uarmL=60, uarmR=-60))}</g>' + f'<g transform="translate(140,900)">{lampg}</g>'
th = W(56) - 0.05
ep.scene("s07", s, e, svg, origin="50% 55%", fx=[(th, th + 0.5, "sparks", dict(cx=540, cy=1080, n=30, r=200, dur=0.5, color="#FFE08A", g=0))])
ep.js(f'tl.fromTo("#s07-l",{{x:0,y:0,rotation:0,svgOrigin:"140 900"}},{{x:380,y:120,rotation:540,svgOrigin:"140 900",duration:{th - W(48):.3f},ease:"power1.in",immediateRender:false}},{W(48):.3f});')
ep.js(f'tl.to("#s07-l",{{x:600,y:500,rotation:700,svgOrigin:"140 900",duration:0.5,ease:"power2.out"}},{th:.3f});')
ep.js(f'tl.to("#s07-m",{{rotation:-80,svgOrigin:"540 1480",duration:0.5,ease:"power2.in"}},{th + 0.1:.3f});')
ep.flash(th, 0.8, 0.4)
ep.shake("#s07-shake", th, 0.4, 18)
ep.cue("impact-bass-1.mp3", th, 1.0)
ep.cue("whoosh-short.mp3", W(48), 0.6)
ep.floor(s, 0.0, 0.0)

# ---------------------------------------------------------------- S08 and the tornado lifts you off the floor
s, e = cut(58), cut(66)
svg = sky("s08", "#0a120c", "#3a6a3a") + funnel("f8", 540, 300, 1700, 1100, 300) + debris("s08-d", 14, 8, 540, 1300, 380) + f'<g id="s08-m">{mascot("m8", 540, 1600, 0.55, pose=dict(uarmL=170, uarmR=-170, thighL=10, thighR=-10))}</g>'
ep.scene("s08", s, e, svg, origin="50% 60%", fx=[(s, e, "ash", dict(n=100, sp=-600, color="#9aa89a"))])
ep.js(f'tl.fromTo("#s08-m",{{y:0}},{{y:-700,duration:{e - W(60):.3f},ease:"power2.in",immediateRender:false}},{W(60):.3f});')
ep.js(f'tl.fromTo(".s08-d",{{y:0}},{{y:-900,duration:{e - s:.3f},ease:"power1.in",immediateRender:false}},{s:.3f});')
ep.cue("tornado_roar.mp3", s, 1.0)
ep.cue("whoosh-cinematic.mp3", W(60), 0.7)
ep.floor(s, 0.0, 0.0)

# ---------------------------------------------------------------- S09 you spin through the air with broken wood, glass and metal
s, e = cut(66), cut(77)
svg = sky("s09", "#0a120c", "#2a4a2a") + debris("s09-d", 22, 9, 540, 1050, 480) + f'<g id="s09-m">{mascot("m9", 540, 1250, 0.7, pose=FLAIL, mouth_open=True)}</g>'
ep.scene("s09", s, e, svg, origin="50% 55%", fx=[(s, e, "ash", dict(n=140, sp=900, color="#9aa89a")),
                                                 (W(74), e, "sparks", dict(cx=540, cy=1050, n=40, r=500, dur=1.0, color="#E6EEFF", g=0))])
ep.js(f'tl.fromTo("#s09-m",{{rotation:0,svgOrigin:"540 1030"}},{{rotation:900,svgOrigin:"540 1030",duration:{e - s:.3f},ease:"none",immediateRender:false}},{s:.3f});')
ep.js(f'tl.fromTo(".s09-d",{{rotation:0,svgOrigin:"540 1050"}},{{rotation:-720,svgOrigin:"540 1050",duration:{e - s:.3f},ease:"none",immediateRender:false}},{s:.3f});')
ep.cue("tornado_roar.mp3", s, 0.9)
ep.cue("glass_burst.mp3", W(74), 0.5)
ep.floor(s, 0.0, 0.0)

# ---------------------------------------------------------------- S10 over the trees, over a fence — four hundred meters
s, e = cut(77), cut(86)
path = f'<path id="s10-p" d="M 60 1300 Q 540 500 1020 1420" pathLength="1" stroke-dasharray="0.02 0.015" stroke-dashoffset="1" fill="none" stroke="{LAMP_CORE}" stroke-width="6" filter="url(#glowG)"/>'
html = '<div class="num" id="s10-n" style="top:600px;font-size:150px;">0 M</div>'
svg = sky("s10", "#0a120c", "#2a3a2a") + ground(1500, trees=True, fence=True) + path
ep.scene("s10", s, e, svg, html, origin="50% 60%")
ep.js(f'(function(){{var p=document.getElementById("s10-p");var o={{v:1}};tl.to(o,{{v:0,duration:{WE(85) - s:.3f},ease:"none",onUpdate:function(){{p.setAttribute("stroke-dasharray",(1-o.v)+" 1");p.setAttribute("stroke-dashoffset","0");}}}},{s:.3f});}})();')
ep.js(f'(function(){{var el=document.getElementById("s10-n");var o={{v:0}};tl.to(o,{{v:400,duration:{WE(85) - s:.3f},ease:"none",onUpdate:function(){{el.textContent=Math.round(o.v)+" M";}}}},{s:.3f});}})();')
ep.cue("whoosh-cinematic.mp3", s, 0.6)
ep.floor(s, 0.0, 0.0)

# ---------------------------------------------------------------- S11 then it drops you in a field
s, e = cut(86), cut(93)
grass = "".join(line(x, 1500, x + random.Random(x).uniform(-10, 10), 1500 - random.Random(x + 1).uniform(20, 50), GRASS, 4) for x in range(0, 1081, 22))
svg = sky("s11", "#0a120c", "#2a3a2a") + ground(1500, trees=False) + glow(grass, f="glowS") + f'<g id="s11-m"><g transform="translate(260,1480) rotate(90)">{mascot("m11", 0, 0, 0.5, pose=dict(uarmL=30, uarmR=-30))}</g></g>'
ti = W(88)
ep.scene("s11", s, e, svg, origin="50% 65%", fx=[(ti, ti + 0.8, "sparks", dict(cx=420, cy=1490, n=40, r=300, dur=0.8, color="#4ACF7A", g=400))])
ep.js(f'tl.fromTo("#s11-m",{{y:-1100}},{{y:0,duration:{ti - s:.3f},ease:"power2.in",immediateRender:false}},{s:.3f});')
ep.shake("#s11-shake", ti, 0.5, 20)
ep.cue("impact-bass-1.mp3", ti, 1.0)
ep.floor(s, 0.0, 0.0)

# ---------------------------------------------------------------- S12 you wake up in the wet grass — bleeding, confused, alive
s, e = cut(93), cut(103)
svg = (glow(grass.replace("1500", "1300"), f="glowS") + f'<rect x="-100" y="1300" width="1280" height="900" fill="#0a140c"/>'
       + f'<g transform="translate(180,1240) rotate(90)">{mascot("m12", 0, 0, 0.75, pose=dict(uarmL=30, uarmR=-30))}</g>'
       + f'<g id="s12-bl" opacity="0">' + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#C2181E" opacity="0.85"/>' for x, y, r in ((610, 1250, 18), (640, 1230, 10), (420, 1220, 12))) + '</g>')
ep.scene("s12", s, e, svg, origin="50% 60%", fx=[(W(102), e, "ecg", dict(x0=80, x1=1000, y=760, amp=110, period=380, speed=380))])
ep.js(f'tl.fromTo("#m12-eyes",{{scaleY:0.1,transformOrigin:"50% 50%"}},{{scaleY:1,transformOrigin:"50% 50%",duration:0.4,immediateRender:false}},{W(94):.3f});')
ep.js('gsap.set("#m12-eyes",{scaleY:0.1,transformOrigin:"50% 50%"});')
ep.show("#s12-bl", W(100) - 0.05, 0.4)
for t in (W(102), W(102) + 0.62):
    ep.cue("heart.wav", t, 0.7)
ep.floor(s, 0.25, 0.0)

# ---------------------------------------------------------------- S13 it's the farthest anyone has ever been carried by a tornado and survived
s, e = cut(103), cut(116)
fields = "".join(f'<g class="s13-f"><rect x="{140 + k * 205}" y="1000" width="190" height="320" fill="#0c2a14" stroke="{GRASS}" stroke-width="5"/>' + line(140 + k * 205 + 95, 1000, 140 + k * 205 + 95, 1320, GRASS, 3) + '</g>' for k in range(4))
html = ('<div class="lbl" id="s13-l" style="top:620px;color:#FFE08A;font-size:46px;">WORLD RECORD</div>'
        '<div class="num" id="s13-n" style="top:1390px;font-size:120px;">398 M</div><div class="lbl" style="top:1520px;">≈ 4 FOOTBALL FIELDS</div>')
ep.scene("s13", s, e, glow(fields, f="glowS"), html, origin="50% 55%")
ep.js(f'tl.fromTo(".s13-f",{{opacity:0,y:40}},{{opacity:1,y:0,duration:0.25,stagger:0.25,immediateRender:false}},{s + 0.1:.3f});')
ep.js('gsap.set(".s13-f",{opacity:0});')
ep.pop("#s13-l", W(105), 0.2, 1.3, "power3.out")
ep.cue("impact-bass-2.mp3", W(105), 0.5)
ep.floor(s, 0.25, 0.0)

# ---------------------------------------------------------------- S14 you don't remember the flight — the lamp knocked you out first
s, e = cut(116), cut(127)
blank = '<rect id="s14-bk" x="280" y="760" width="520" height="440" rx="200" fill="#010101" opacity="0"/>'
html = '<div class="num" id="s14-n" style="top:1360px;font-size:120px;">NO MEMORY</div>'
ep.scene("s14", s, e, brain_svg(540, 980, 520, 440, gid="s14-b", seed=14) + blank, html, origin="50% 55%")
ep.js(f'tl.to("#s14-bk",{{opacity:0.92,duration:0.8,ease:"power2.in"}},{W(119) - 0.1:.3f});')
ep.pop("#s14-n", W(120) - 0.05, 0.2, 1.4, "power3.out")
ep.flash(W(123), 0.6, 0.3)
ep.shake("#s14-shake", W(123), 0.3, 14)
ep.cue("impact-bass-1.mp3", W(123), 0.7)
ep.floor(s, 0.3, 0.0)

# ---------------------------------------------------------------- ending
ep.ending(cut(127), 130)
ep.hook("PICKED UP BY A *TORNADO*", "MISSOURI · 2006")
ep.write(red=["tornado", "green", "wail", "train", "shake", "explode", "head", "floor", "metal", "fence", "field", "alive", "survived", "flight", "first"])
