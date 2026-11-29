"""Episode 20 — How does it feel? When you wake up in the middle of surgery (anesthesia awareness)."""
import math, os, random, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../kit"))
from lib import *  # noqa
from lib import brain as brain_svg

ep = Episode(__file__)
W, WE, cut = ep.W, ep.WE, ep.cut
TEAL, TEAL_CORE = "#2FD3C0", "#D8FFF8"
STEEL = "#BDB5B5"


def doctor(x, y, s=1.0, rot=0):
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})"><circle r="90" fill="#0c1a1a" stroke="{TEAL}" stroke-width="8"/>'
            f'<path d="M -66 -4 L 66 -4 L 56 58 Q 0 76 -56 58 Z" fill="#9ad8d0" opacity="0.9"/><path d="M -50 14 L 50 14 M -50 28 L 50 28 M -48 42 L 48 42" stroke="#5a8a84" stroke-width="3"/>'
            f'<ellipse cx="-30" cy="-30" rx="12" ry="9" fill="#F2EEEA"/><ellipse cx="30" cy="-30" rx="12" ry="9" fill="#F2EEEA"/>'
            f'<circle cx="-30" cy="-30" r="5" fill="#0a0a0a"/><circle cx="30" cy="-30" r="5" fill="#0a0a0a"/></g>')


def table(gid, s=1.0, x=540, y=1200):
    """top-down: you lie on the table under the lamp, doctors around."""
    slab = glow(N(f"M {x - 230 * s:.0f} {y - 560 * s:.0f} L {x + 230 * s:.0f} {y - 560 * s:.0f} L {x + 230 * s:.0f} {y + 560 * s:.0f} L {x - 230 * s:.0f} {y + 560 * s:.0f} Z", fill="#0c1416", red=TEAL, core=TEAL_CORE, sw=10, cw=3), f="glowS")
    you = mascot(gid + "-m", x, y + 330 * s, s, style="xray", pose=dict(uarmL=8, uarmR=-8))
    sheet = f'<rect x="{x - 200 * s:.0f}" y="{y - 80 * s:.0f}" width="{400 * s:.0f}" height="{520 * s:.0f}" rx="20" fill="#2a6a64" opacity="0.75"/>'
    return f'<g id="{gid}">{slab}{you}{sheet}</g>'


def lamp(gid, x, y, r=170, op=0.9):
    bulbs = "".join(f'<circle cx="{x + r * 0.55 * math.cos(a):.0f}" cy="{y + r * 0.55 * math.sin(a):.0f}" r="{r * 0.22:.0f}" fill="#FFFFFF"/>' for a in [k * math.pi / 3 for k in range(6)])
    return f'<g id="{gid}" opacity="{op}"><circle cx="{x}" cy="{y}" r="{r * 1.6:.0f}" fill="#E6FFFA" opacity="0.18" filter="url(#soft)"/><circle cx="{x}" cy="{y}" r="{r}" fill="#0c1416" stroke="{TEAL_CORE}" stroke-width="10"/>{bulbs}<circle cx="{x}" cy="{y}" r="{r * 0.22:.0f}" fill="#FFFFFF"/></g>'


def lids(gid, cx=540, cy=1100):
    out = ""
    for sx in (-1, 1):
        ex = cx + sx * 200
        out += (f'<g class="{gid}-lid"><path d="M {ex - 150} {cy} Q {ex} {cy - 120} {ex + 150} {cy} Q {ex} {cy + 20} {ex - 150} {cy} Z" fill="#2a1416" stroke="{RED}" stroke-width="10" filter="url(#glow)"/>'
                + "".join(line(ex - 120 + k * 30, cy + 6 + abs(k - 4) * 2, ex - 126 + k * 30, cy + 40, CORE, 5) for k in range(9)) + '</g>')
    return out


def bigx(gid, x, y, r=70, w=16):
    return f'<g id="{gid}" filter="url(#glow)">' + line(x - r, y - r, x + r, y + r, "#FF3B36", w) + line(x + r, y - r, x - r, y + r, "#FF3B36", w) + '</g>'


# ---------------------------------------------------------------- S01 cold open: top-down on the table, the scalpel comes in → pull out
s, e = 0.0, cut(13)
scal = f'<g id="s01-sc"><g transform="translate(700,900) rotate(-30)"><rect x="-10" y="0" width="20" height="200" rx="6" fill="{STEEL}"/><path d="M -10 0 L 0 -80 L 10 0 Z" fill="#F2EEEA"/></g></g>'
svg = table("t1", 1.0) + lamp("l1", 540, 560, 150, 0.6) + doctor(170, 900, 0.9, 80) + doctor(910, 1300, 0.9, -80) + scal
ep.scene("s01", s, e, svg, origin="50% 46%", custom_cam=True, fx=[(s, e, "ecg", dict(x0=60, x1=1020, y=1700, amp=90, period=260, speed=520))])
ep.js(f'tl.fromTo("#s01-cam",{{scale:2.4}},{{scale:2.5,duration:{W(4) - 0.15:.3f},ease:"none"}},0);')
ep.js(f'tl.to("#s01-cam",{{scale:1.0,duration:0.9,ease:"power2.inOut"}},{W(4) - 0.15:.3f});')
ep.js(f'tl.fromTo("#s01-sc",{{x:120,y:-120}},{{x:-120,y:60,duration:{e:.3f},ease:"power1.inOut",immediateRender:false}},0);')
r1 = random.Random(1)
for k in range(int(e / 0.3)):
    ep.js(f'tl.set(".t1-m-pup, #t1-m-eyes",{{x:{r1.uniform(-6, 6):.0f}}},{k * 0.3:.3f});')
t = 0
while t < e:
    ep.cue("beep.wav", t, 0.12)
    t += 0.42
ep.floor(0, 0.0, 0.0, 0.01)
ep.cue("muffled_voices.mp3", 0, 0.6)
ep.cue("sub.wav", 0, 0.5)

# ---------------------------------------------------------------- S02 on the operating table — the doctor smiles — count back from ten
s, e = cut(13), cut(25)
iv = f'<g><rect x="830" y="600" width="110" height="160" rx="18" fill="#123" stroke="{TEAL_CORE}" stroke-width="5"/>' + line(885, 760, 885, 1000, TEAL, 4) + line(885, 1000, 620, 1040, TEAL, 4) + '</g>'
svg = table("t2", 0.95) + lamp("l2", 540, 600, 140, 0.8) + iv + f'<g id="s02-doc">{doctor(300, 760, 1.2, 20)}</g>'
html = '<div class="lbl" id="s02-l" style="top:1640px;color:#D8FFF8;">"COUNT BACK FROM TEN"</div>'
ep.scene("s02", s, e, svg, html, origin="45% 45%", drift=0.02)
ep.js(f'tl.fromTo("#s02-doc",{{x:-300,y:-200}},{{x:0,y:0,duration:0.7,ease:"power2.out",immediateRender:false}},{W(18) - 0.3:.3f});')
ep.js('gsap.set("#s02-doc",{x:-300,y:-200});')
ep.show("#s02-l", W(21) - 0.05, 0.2)
ep.cue("surgery_tools.mp3", s + 0.3, 0.5)
ep.cue("beep.wav", s, 0.1)
ep.floor(s, 0.0, 0.0)

# ---------------------------------------------------------------- S03 ten. nine. eight...
s, e = cut(25), cut(28)
html = "".join(f'<div class="num" id="s03-n{k}" style="top:800px;font-size:380px;color:#D8FFF8;text-shadow:0 0 30px rgba(47,211,192,.9);">{n}</div>' for k, n in enumerate((10, 9, 8)))
vign = '<rect id="s03-v" x="-100" y="-100" width="1280" height="2200" fill="#010101" opacity="0"/>'
ep.scene("s03", s, e, "", html + '<div id="s03-vv" style="position:absolute;inset:0;background:#010101;opacity:0;"></div>', origin="50% 50%")
for k in range(3):
    t = W(25 + k) - 0.05
    ep.js(f'tl.fromTo("#s03-n{k}",{{opacity:1,scale:1.2}},{{opacity:0,scale:0.9,duration:{(W(26 + k) if k < 2 else e) - t:.3f},ease:"power2.in",immediateRender:false}},{t:.3f});')
    ep.js(f'gsap.set("#s03-n{k}",{{opacity:0}});')
ep.js(f'tl.to("#s03-vv",{{opacity:0.9,duration:{e - W(27):.3f},ease:"power2.in"}},{W(27):.3f});')
ep.cue("riser.mp3", s, 0.3)

# ---------------------------------------------------------------- S04 then you hear voices — the beep of a monitor — the clink of metal
s, e = cut(28), cut(42)
glow_lid = '<ellipse cx="540" cy="1000" rx="700" ry="900" fill="#3a0a0c" opacity="0.5" filter="url(#soft)"/>'
html = ('<div class="lbl" id="s04-a" style="top:760px;color:#D8FFF8;font-size:44px;">VOICES…</div>'
        '<div class="lbl" id="s04-b" style="top:1000px;color:#FF6A6A;font-size:44px;">BEEP · BEEP · BEEP</div>'
        '<div class="lbl" id="s04-c" style="top:1240px;color:#BDB5B5;font-size:44px;">CLINK</div>')
ep.scene("s04", s, e, glow_lid, html, origin="50% 50%", fx=[(W(29), e, "ecg", dict(x0=80, x1=1000, y=880, amp=70)),
                                                            (W(33), e, "ecg", dict(x0=80, x1=1000, y=1120, amp=120, period=300, speed=420))])
ep.show("#s04-a", W(29) - 0.05, 0.3)
ep.show("#s04-b", W(33) - 0.05, 0.2)
ep.show("#s04-c", W(39) - 0.05, 0.1)
ep.cue("muffled_voices.mp3", W(29), 0.8)
t = W(33)
while t < e:
    ep.cue("beep.wav", t, 0.15)
    t += 0.45
ep.cue("surgery_tools.mp3", W(39) - 0.1, 0.8)

# ---------------------------------------------------------------- S05 you try to open your eyes — you can't
s, e = cut(42), cut(50)
ep.scene("s05", s, e, lids("s05") + bigx("s05-x", 540, 1400, 80, 18), origin="50% 55%", drift=0.03)
r5 = random.Random(5)
for k in range(int((W(48) - W(44)) / 0.12)):
    ep.js(f'tl.set(".s05-lid",{{y:{r5.uniform(-6, 2):.0f}}},{W(44) + k * 0.12:.3f});')
ep.js(f'tl.set(".s05-lid",{{y:0}},{W(48):.3f});')
ep.pop("#s05-x", W(49) - 0.05, 0.18, 1.6, "power3.out")
ep.cue("impact-bass-2.mp3", W(49), 0.6)
ep.floor(s, 0.3, 0.0)

# ---------------------------------------------------------------- S06 a drug has paralyzed every muscle in your body
s, e = cut(50), cut(59)
html = '<div class="lbl" id="s06-l" style="top:600px;color:#FF6A6A;font-size:46px;">MUSCLES: OFF</div>'
ep.scene("s06", s, e, f'<g id="s06-b">{mascot("m6", 540, 1700, 1.35, style="neon")}</g>', html, origin="50% 55%")
ep.js(f'tl.to("#m6 path, #m6 line, #m6 ellipse",{{attr:{{stroke:"#4a4a52"}},duration:{WE(58) - W(53):.3f},stagger:{{each:0.01,from:"end"}},ease:"none"}},{W(53) - 0.1:.3f});')
ep.show("#s06-l", W(53), 0.3)
ep.cue("sub.wav", W(53), 0.5)
ep.floor(s, 0.3, 0.0)
ep.floor(W(55), 0.1, 0.0, 1.0)

# ---------------------------------------------------------------- S07 but the anesthesia didn't put you to sleep
s, e = cut(59), cut(67)
html = '<div class="num" id="s07-n" style="top:1360px;font-size:150px;">AWAKE</div>'
ep.scene("s07", s, e, brain_svg(540, 1000, 520, 440, gid="s07-b", seed=7), html, origin="50% 50%")
t = s
while t < e:
    ep.js(f'tl.fromTo("#s07-b",{{scale:1.08,svgOrigin:"540 1000"}},{{scale:1,svgOrigin:"540 1000",duration:0.35,ease:"power2.out",immediateRender:false}},{t:.3f});')
    t += 0.5
ep.pop("#s07-n", W(65) - 0.05, 0.2, 1.5, "power3.out")
ep.flash(W(65), 0.3, 0.3)
ep.cue("impact-bass-1.mp3", W(65), 0.7)
ep.floor(s, 0.45, 0.2)

# ---------------------------------------------------------------- S08 then you feel it — a cold scalpel, cutting into your skin
s, e = cut(67), cut(78)
skin = '<rect x="-100" y="600" width="1280" height="1300" fill="#5a2a24"/>' + "".join(f'<path d="M -100 {700 + k * 120} Q 300 {680 + k * 120} 540 {710 + k * 120} T 1180 {690 + k * 120}" fill="none" stroke="#6a3a32" stroke-width="4"/>' for k in range(10))
cutline = f'<path id="s08-cut" d="M 200 1150 Q 540 1110 880 1170" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1" fill="none" stroke="#FF1E2E" stroke-width="12" filter="url(#glow)"/>'
blade = f'<g id="s08-bl"><g transform="translate(200,1150) rotate(35)"><rect x="-14" y="-330" width="28" height="260" rx="8" fill="{STEEL}" stroke="#F2EEEA" stroke-width="4"/><path d="M -14 -70 L 0 0 L 14 -70 Z" fill="#F2EEEA"/></g></g>'
ep.scene("s08", s, e, skin + cutline + blade, origin="50% 58%", drift=0.03)
tc = W(73) - 0.1
ep.js(f'tl.to("#s08-cut",{{strokeDashoffset:0,duration:{WE(77) - tc:.3f},ease:"none"}},{tc:.3f});')
ep.js(f'tl.fromTo("#s08-bl",{{x:0,y:-300}},{{x:0,y:0,duration:{tc - s:.3f},ease:"power2.in",immediateRender:false}},{s:.3f});')
ep.js(f'tl.to("#s08-bl",{{x:680,y:20,duration:{WE(77) - tc:.3f},ease:"none"}},{tc:.3f});')
ep.cue("scalpel.mp3", tc, 0.9)
ep.cue("heart.wav", tc, 0.6)
ep.floor(s, 0.45, 0.3)

# ---------------------------------------------------------------- S09 you scream — but no sound comes out — not even a twitch
s, e = cut(78), cut(89)
rings = "".join(f'<circle class="s09-r" cx="540" cy="1100" r="60" fill="none" stroke="#FF3B36" stroke-width="8" opacity="0"/>' for _ in range(6))
head = (f'<clipPath id="s09-cp"><ellipse cx="540" cy="1100" rx="300" ry="370"/></clipPath>'
        f'<ellipse cx="540" cy="1100" rx="300" ry="370" fill="#2A2426" stroke="{RED}" stroke-width="16" filter="url(#glow)"/>'
        f'<g clip-path="url(#s09-cp)">{rings}</g>'
        + "".join(f'<path d="M {540 + sx * 120 - 60} 1040 Q {540 + sx * 120} 1056 {540 + sx * 120 + 60} 1040" fill="none" stroke="{CORE}" stroke-width="7"/>' for sx in (-1, 1))
        + f'<path d="M 480 1260 L 600 1260" stroke="{CORE}" stroke-width="8" stroke-linecap="round"/>')
html = '<div class="lbl" id="s09-l" style="top:1560px;color:#FF6A6A;font-size:44px;">NO SOUND</div>'
ep.scene("s09", s, e, head, html, origin="50% 55%")
ep.js(f'tl.fromTo(".s09-r",{{scale:0.5,opacity:1,svgOrigin:"540 1100"}},{{scale:6,opacity:0,svgOrigin:"540 1100",duration:0.9,stagger:{{each:0.15,repeat:{int((e - W(79)) / 1.8)}}},ease:"power2.out",immediateRender:false}},{W(79) - 0.1:.3f});')
ep.show("#s09-l", W(81), 0.2)
ep.cue("sub.wav", W(79), 0.6)
ep.floor(s, 0.4, 0.2)

# ---------------------------------------------------------------- S10 your heart is racing — nobody notices
s, e = cut(89), cut(95)
html = '<div class="num" id="s10-n" style="top:1180px;font-size:180px;">70</div><div class="lbl" style="top:1370px;">BPM</div>'
svg = doctor(220, 760, 0.8, 20) + doctor(860, 760, 0.8, -20)
ep.scene("s10", s, e, svg, html, origin="50% 55%", fx=[(s, e, "ecg", dict(x0=60, x1=1020, y=1000, amp=140, period=380, period1=150, dur=e - s, speed=520))])
ep.counter("#s10-n", s + 0.1, e - s - 0.2, 70, 160, "n", "power2.in")
t, g = s, 0.6
while t < e:
    ep.cue("beep.wav", t, 0.15)
    t += g
    g = max(0.25, g * 0.85)
ep.floor(s, 0.4, 0.3)

# ---------------------------------------------------------------- S11 doctors say this happens to up to one in a thousand patients
s, e = cut(95), cut(107)
dots = "".join(f'<circle cx="{140 + (k % 40) * 20.5:.1f}" cy="{800 + (k // 40) * 26}" r="7" fill="{"#FB2945" if k == 517 else "#2a4a48"}" {"id=" + chr(34) + "s11-one" + chr(34) if k == 517 else ""}/>' for k in range(1000))
html = '<div class="num" id="s11-n" style="top:1500px;font-size:130px;">1 IN 1,000</div>'
ep.scene("s11", s, e, dots + f'<circle id="s11-ring" cx="{140 + 37 * 20.5:.1f}" cy="{800 + 12 * 26}" r="30" fill="none" stroke="#FF3B36" stroke-width="5" opacity="0" filter="url(#glow)"/>', html, origin="62% 50%", drift=0.025)
ep.js(f'tl.fromTo("#s11-ring",{{scale:4,opacity:0,svgOrigin:"{140 + 37 * 20.5:.1f} {800 + 12 * 26}"}},{{scale:1,opacity:1,svgOrigin:"{140 + 37 * 20.5:.1f} {800 + 12 * 26}",duration:0.4,ease:"power3.out",immediateRender:false}},{W(102) - 0.1:.3f});')
ep.pop("#s11-n", W(102) - 0.05, 0.2, 1.4, "power3.out")
ep.cue("impact-bass-2.mp3", W(102), 0.5)
ep.floor(s, 0.25, 0.0)

# ---------------------------------------------------------------- S12 some of them feel everything, until the very end
s, e = cut(107), cut(116)
ep.timer("s12", s, e, s + 0.1, e - 0.2, 0, 180, "n", "MINUTES OF SURGERY", 1.0, ring_color=TEAL)
ep.cue("scalpel.mp3", W(110), 0.5)
ep.floor(s, 0.3, 0.0)

# ---------------------------------------------------------------- S13 finally, the drug pulls you under
s, e = cut(116), cut(122)
bag = f'<g filter="url(#glowS)"><rect x="440" y="620" width="200" height="300" rx="30" fill="#0c1a1a" stroke="{TEAL_CORE}" stroke-width="6"/><rect id="s13-lv" x="452" y="700" width="176" height="208" rx="22" fill="{TEAL}" opacity="0.6"/></g>' + line(540, 920, 540, 1500, TEAL, 5)
drops = "".join(f'<circle class="s13-d" cx="540" cy="940" r="10" fill="{TEAL_CORE}"/>' for _ in range(5))
vig = '<radialGradient id="s13-vg" cx="0.5" cy="0.5" r="0.5"><stop offset="0.3" stop-color="#010101" stop-opacity="0"/><stop offset="1" stop-color="#010101" stop-opacity="1"/></radialGradient>'
svg = bag + drops + f'<defs>{vig}</defs><rect id="s13-v" x="-400" y="-400" width="1880" height="2720" fill="url(#s13-vg)" opacity="0"/>'
ep.scene("s13", s, e, svg, origin="50% 50%")
ep.js(f'tl.fromTo(".s13-d",{{y:0,opacity:1}},{{y:540,opacity:0,duration:0.6,stagger:{{each:0.25,repeat:{int((e - s) / 1.25)}}},ease:"power1.in",immediateRender:false}},{s:.3f});')
ep.js(f'tl.to("#s13-v",{{opacity:1,scale:0.6,svgOrigin:"540 960",duration:{e - W(118):.3f},ease:"power2.in"}},{W(118):.3f});')
ep.cue("blood_rush.mp3", s, 0.5)
ep.floor(s, 0.0, 0.0)

# ---------------------------------------------------------------- ending
ep.ending(cut(122), 125)
ep.hook("AWAKE IN *SURGERY*", "BUT YOU CAN'T MOVE")
ep.write(red=["surgery", "ten", "voices", "monitor", "metal", "can't", "paralyzed", "sleep", "scalpel", "skin", "scream", "twitch", "racing", "notices", "everything", "end", "under"])
