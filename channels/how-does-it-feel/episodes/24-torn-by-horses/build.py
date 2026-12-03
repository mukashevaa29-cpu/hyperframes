"""Episode 24 — How does it feel? When four horses tear you apart (Robert-François Damiens, Paris, 1757)."""
import math, os, random, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../kit"))
from lib import *  # noqa

ep = Episode(__file__)
W, WE, cut = ep.W, ep.WE, ep.cut
GOLD, GOLD_CORE = "#E8B040", "#FFE08A"
X_POSE = dict(uarmL=135, farmL=0, uarmR=-135, farmR=0, thighL=28, shinL=0, thighR=-28, shinR=0)
HORSE = ("M -150 -110 Q -150 -150 -100 -150 L 80 -150 Q 110 -160 140 -220 L 170 -260 Q 185 -275 200 -265 L 240 -205 Q 250 -190 235 -182 "
         "L 205 -190 Q 170 -190 150 -150 L 130 -100 Q 120 -70 110 -70 L 105 0 L 90 0 L 88 -60 L 70 -60 L 68 0 L 53 0 L 52 -62 L -90 -62 "
         "L -95 0 L -110 0 L -112 -65 L -128 -68 L -132 0 L -147 0 L -152 -80 Q -158 -95 -150 -110 Z")
MANE = "M 92 -150 Q 125 -200 168 -258"
TAIL = "M -148 -128 Q -205 -110 -196 -30"
HS = 0.8
# feet anchors and facing: top-left, top-right, bottom-left, bottom-right (each faces away from you)
HORSES = [(210, 820, -1), (870, 820, 1), (210, 1640, -1), (870, 1640, 1)]
CX, CY = 540, 1120


def limb_ends(cx, cy, s):
    feet = cy + 330 * s
    return [(cx - 254 * s, feet - 628 * s), (cx + 254 * s, feet - 628 * s), (cx - 161 * s, feet - 28 * s), (cx + 161 * s, feet - 28 * s)]


def horse(gid, x, y, face=1, s=HS):
    body = N(HORSE, fill="#140a08", red="#C88A5A", core="#F2D8C0", sw=10, cw=4)
    hair = f'<path d="{MANE}" fill="none" stroke="#C88A5A" stroke-width="10" stroke-linecap="round"/><path d="{TAIL}" fill="none" stroke="#C88A5A" stroke-width="12" stroke-linecap="round"/>'
    eye = '<circle cx="205" cy="-235" r="6" fill="#FF3B36"/>'
    harness = '<path d="M -60 -150 L -60 -62 M 60 -150 L 60 -62" stroke="#8a6a3a" stroke-width="8"/>'
    return f'<g id="{gid}"><g transform="translate({x:.0f},{y:.0f}) scale({face * s},{s})"><g filter="url(#glowO)">{body}{hair}</g>{harness}{eye}</g></g>'


def rear(k):
    x, y, face = HORSES[k]
    return x - face * 150 * HS, y - 110 * HS


def rig(gid, cx=CX, cy=CY, s=0.6, ropes=True, horses=True, style="neon", dist=None):
    """you spread in an X; a rope runs from each wrist and ankle to the harness of a horse facing away from you."""
    feet = cy + 330 * s
    you = f'<g id="{gid}-you">{mascot(gid + "-m", cx, feet, s, pose=X_POSE, style=style, mouth_open=True)}</g>'
    ropes_svg, horses_svg = "", ""
    for k, (lx, ly) in enumerate(limb_ends(cx, cy, s)):
        rx, ry = rear(k)
        if ropes:
            ropes_svg += f'<line class="{gid}-rope" id="{gid}-rope{k}" x1="{lx:.0f}" y1="{ly:.0f}" x2="{rx:.0f}" y2="{ry:.0f}" stroke="{GOLD}" stroke-width="7" stroke-linecap="round"/>'
        if horses:
            x, y, face = HORSES[k]
            horses_svg += f'<g class="{gid}-hz" id="{gid}-h{k}">' + horse(f"{gid}-hh{k}", x, y, face) + '</g>'
    pad = f'<rect x="{cx - 400}" y="{cy - 500}" width="800" height="1000" fill="none"/>'
    return f'<g id="{gid}"><g filter="url(#glowG)">{pad}{ropes_svg}</g>{horses_svg}{you}</g>'


def crowd(cls, y=1650, n=16, seed=3):
    r = random.Random(seed)
    out = ""
    for k in range(n):
        x = 40 + k * (1000 / (n - 1)) + r.uniform(-20, 20)
        yy = y + r.uniform(-20, 30)
        out += (f'<g class="{cls}"><path d="M {x - 60:.0f} {yy + 120:.0f} Q {x - 56:.0f} {yy - 20:.0f} {x:.0f} {yy - 20:.0f} Q {x + 56:.0f} {yy - 20:.0f} {x + 60:.0f} {yy + 120:.0f} Z" fill="#0a0606" stroke="#3a1612" stroke-width="4"/>'
                f'<circle cx="{x:.0f}" cy="{yy - 70:.0f}" r="40" fill="#0a0606" stroke="#3a1612" stroke-width="4"/><circle cx="{x - 10:.0f}" cy="{yy - 70:.0f}" r="5" fill="#FF3B36"/><circle cx="{x + 10:.0f}" cy="{yy - 70:.0f}" r="5" fill="#FF3B36"/></g>')
    return out


def pull(gid, t, dur, amt, ease="power2.out", cx=CX, cy=CY, s=0.8):
    """horses step outward by amt px (0 = back to rest); the ropes stay hooked to the harness."""
    for k in range(4):
        face = HORSES[k][2]
        dx, dy = face * amt, (-1 if k < 2 else 1) * amt * 0.25
        rx, ry = rear(k)
        ep.js(f'tl.to("#{gid}-h{k}",{{x:{dx:.0f},y:{dy:.0f},duration:{dur:.3f},ease:"{ease}"}},{t:.3f});')
        ep.js(f'tl.to("#{gid}-rope{k}",{{attr:{{x2:{rx + dx:.0f},y2:{ry + dy:.0f}}},duration:{dur:.3f},ease:"{ease}"}},{t:.3f});')


def hand_svg(gid, x, y, s=1.4):
    H = ("M -70 120 L -70 0 Q -70 -20 -55 -24 L -55 -150 Q -55 -170 -38 -170 Q -22 -170 -22 -150 L -22 -40 L -12 -40 L -12 -185 Q -12 -205 5 -205 Q 22 -205 22 -185 "
         "L 22 -40 L 32 -40 L 32 -165 Q 32 -185 49 -185 Q 66 -185 66 -165 L 66 -30 L 76 -30 L 76 -120 Q 76 -140 92 -140 Q 108 -140 108 -120 L 108 40 Q 108 80 90 120 Z")
    return f'<g id="{gid}"><g transform="translate({x},{y}) scale({s})">' + glow(N(H, fill="#2a0a0c", sw=12, cw=4)) + '</g></g>'


# ---------------------------------------------------------------- S01 cold open: four horses straining, you in the middle → pull out
s, e = 0.0, cut(10)
ep.scene("s01", s, e, rig("r1", dist=0.7), origin="50% 50%", custom_cam=True, fx=[(s, e, "ash", dict(n=50, sp=60, color="#6a5a50"))])
ep.js(f'tl.fromTo("#s01-cam",{{scale:2.2}},{{scale:2.3,duration:{W(4) - 0.15:.3f},ease:"none"}},0);')
ep.js(f'tl.to("#s01-cam",{{scale:1.0,duration:0.9,ease:"power2.inOut"}},{W(4) - 0.15:.3f});')
r1 = random.Random(1)
for k in range(int(e / 0.12)):
    ep.js(f'tl.set("#r1-you",{{x:{r1.uniform(-6, 6):.0f},y:{r1.uniform(-6, 6):.0f}}},{k * 0.12:.3f});')
pull("r1", 0.2, 1.2, 30, "sine.inOut")
ep.floor(0, 0.4, 0.2, 0.01)
ep.cue("hooves_strain.mp3", 0, 0.8)
ep.cue("horse_neigh.mp3", 0.6, 0.7)

# ---------------------------------------------------------------- S02 Paris, 1757
s, e = cut(10), cut(12)
towers = glow(N("M 300 1500 L 300 1000 L 440 1000 L 440 1500 M 640 1500 L 640 1000 L 780 1000 L 780 1500 M 440 1150 L 640 1150 M 440 1500 L 440 1150 Q 540 1080 640 1150", fill="#0c0a0c", sw=8, cw=3))
html = '<div class="num" id="s02-d" style="top:620px;font-size:150px;">PARIS · 1757</div>'
ep.scene("s02", s, e, towers + hline(1500, sw=8, cw=3), html, origin="50% 60%")
ep.pop("#s02-d", s + 0.02, 0.18, 0.8)

# ---------------------------------------------------------------- S03 you tried to stab the King of France
s, e = cut(12), cut(20)
knife = f'<g id="s03-kn"><g transform="translate(420,1150) rotate(70)"><rect x="-8" y="0" width="16" height="70" rx="4" fill="#4a2a1a"/><path d="M -9 0 L 0 -110 L 9 0 Z" fill="#E6E2D8"/></g></g>'
svg = mascot("m3k", 680, 1600, 1.0, crown=True) + mascot("m3", 260, 1600, 0.9, style="xray", pose=dict(uarmR=-80, farmR=-10)) + knife
html = '<div class="lbl" id="s03-l" style="top:640px;color:#FFE08A;font-size:46px;">KING LOUIS XV</div>'
ep.scene("s03", s, e, svg, html, origin="50% 55%")
ep.js(f'tl.fromTo("#s03-kn",{{x:0}},{{x:180,duration:0.25,ease:"power3.in",immediateRender:false}},{W(15) - 0.15:.3f});')
ep.show("#s03-l", W(17) - 0.05, 0.2)
ep.cue("whoosh-short.mp3", W(15) - 0.15, 0.7)
ep.floor(s, 0.35, 0.0)

# ---------------------------------------------------------------- S04 you barely scratched him — it doesn't matter
s, e = cut(20), cut(27)
skin = '<rect x="-100" y="600" width="1280" height="1300" fill="#5a2a24"/>' + f'<path id="s04-sc" d="M 420 1100 L 660 1080" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1" stroke="#FF1E2E" stroke-width="10" stroke-linecap="round" filter="url(#glow)"/>'
html = '<div class="num" id="s04-n" style="top:1240px;font-size:120px;">A SCRATCH</div>'
ep.scene("s04", s, e, skin, html, origin="50% 55%", drift=0.04)
ep.js(f'tl.to("#s04-sc",{{strokeDashoffset:0,duration:0.4}},{W(22) - 0.1:.3f});')
ep.pop("#s04-n", W(22) + 0.2, 0.2, 1.3, "power3.out")
ep.js(f'tl.to("#s04-n",{{color:"#FF3B36",scale:1.2,duration:0.2}},{W(26) - 0.1:.3f});')
ep.cue("impact-bass-2.mp3", W(26), 0.6)
ep.floor(s, 0.3, 0.0)

# ---------------------------------------------------------------- S05 in front of a huge crowd, they burn your hand with sulfur
s, e = cut(27), cut(39)
svg = hand_svg("s05-h", 540, 1080, 1.6) + crowd("s05-c", 1660, 16, 5)
ep.scene("s05", s, e, svg, origin="50% 55%", fx=[(W(34), e, "fire", dict(cx=540, base=1050, w=300, h=320, n=7, amp=1.0, sp=8, grow=0.4)),
                                                 (W(34), e, "smoke", dict(n=10, cx=540, base=900, w=200, h=500, r0=50, r1=160, life=2, alpha=0.35, rgb="190,190,120"))])
ep.js(f'tl.fromTo(".s05-c",{{y:200,opacity:0}},{{y:0,opacity:1,duration:0.3,stagger:{{each:0.06,from:"random"}},immediateRender:false}},{s + 0.1:.3f});')
ep.js(f'tl.to("#s05-h path",{{attr:{{fill:"#6a3a0a"}},duration:{e - W(34):.3f}}},{W(34):.3f});')
ep.cue("crowd_murmur.mp3", s, 0.7)
ep.cue("fire_ignite.mp3", W(34) - 0.1, 0.9)
ep.cue("sizzle.wav", W(35), 0.7)
ep.floor(s, 0.5, 0.6)

# ---------------------------------------------------------------- S06 they pour molten lead and boiling oil into your wounds
s, e = cut(39), cut(49)
ladle = f'<g id="s06-ld"><g transform="translate(700,700) rotate(0)">' + line(0, 0, 260, -160, "#8a8a8a", 14) + f'<path d="M -70 -10 Q 0 90 70 -10 Z" fill="#3a3a3a" stroke="#BDB5B5" stroke-width="6"/></g></g>'
drops = "".join(f'<circle class="s06-d" cx="{700 + k * 4}" cy="760" r="{10 + k % 3 * 3}" fill="#FFB040" filter="url(#glowO)"/>' for k in range(10))
svg = mascot("m6", 540, 1700, 1.1, style="xray", mouth_open=True) + ladle + drops
ep.scene("s06", s, e, svg, origin="50% 55%", fx=[(W(41), e, "smoke", dict(n=12, cx=600, base=1150, w=200, h=500, r0=40, r1=150, life=1.8, alpha=0.4))])
ep.js(f'tl.to("#s06-ld",{{rotation:-30,svgOrigin:"700 700",duration:0.4}},{W(40) - 0.2:.3f});')
ep.js(f'tl.fromTo(".s06-d",{{y:0,opacity:1}},{{y:420,opacity:0,duration:0.6,stagger:{{each:0.12,repeat:{int((e - W(40)) / 1.2)}}},ease:"power2.in",immediateRender:false}},{W(40):.3f});')
ep.js('gsap.set(".s06-d",{opacity:0});')
ep.shake("#s06-shake", W(41), e - W(41), 8)
ep.cue("sizzle.wav", W(41), 0.9)
ep.cue("steam_hiss.mp3", W(44), 0.8)
ep.floor(s, 0.5, 0.7)

# ---------------------------------------------------------------- S07 then they tie a horse to each of your arms and legs
s, e = cut(49), cut(61)
ep.scene("s07", s, e, rig("r7"), origin="50% 50%")
ep.js(f'tl.fromTo(".r7-hz",{{opacity:0,scale:0.5,transformOrigin:"50% 50%"}},{{opacity:1,scale:1,duration:0.3,stagger:0.25,ease:"back.out(2)",immediateRender:false}},{W(53) - 0.1:.3f});')
ep.js('gsap.set(".r7-hz, .r7-rope",{opacity:0});')
ep.js(f'tl.to(".r7-rope",{{opacity:1,duration:0.15,stagger:0.25}},{W(55):.3f});')
ep.cue("horse_neigh.mp3", W(53), 0.6)
ep.cue("rope_snap.mp3", W(56), 0.2)
ep.floor(s, 0.4, 0.0)

# ---------------------------------------------------------------- S08 the executioner whips them forward — in four directions
s, e = cut(61), cut(69)
arrows = "".join(f'<g class="s08-ar" filter="url(#glow)">' + N(f"M {CX + dx * 430} {CY + dy * 560} L {CX + dx * 520} {CY + dy * 680}", fill="none", sw=10, cw=3) + '</g>' for dx, dy in ((-1, -1), (1, -1), (-1, 1), (1, 1)))
ep.scene("s08", s, e, rig("r8") + arrows, origin="50% 50%")
ep.flash(W(63), 0.3, 0.2)
ep.cue("whip_crack.mp3", W(63) - 0.03, 1.0)
pull("r8", W(63) + 0.05, 0.5, 60, "power3.out")
ep.js(f'tl.fromTo(".s08-ar",{{opacity:0}},{{opacity:1,duration:0.15,stagger:0.08,immediateRender:false}},{W(66) - 0.1:.3f});')
ep.js('gsap.set(".s08-ar",{opacity:0});')
ep.shake("#s08-shake", W(63) + 0.1, 0.4, 14)
ep.cue("horse_neigh.mp3", W(63) + 0.2, 0.8)
ep.cue("hooves_strain.mp3", W(65), 0.7)
ep.floor(s, 0.45, 0.2)

# ---------------------------------------------------------------- S09 but the human body is stronger than anyone expected
s, e = cut(69), cut(78)
sc = 1.25
joints = "".join(f'<circle class="s09-j" cx="{CX + dx * sc:.0f}" cy="{1720 - dy * sc:.0f}" r="26" fill="#FFE08A" filter="url(#glowG)"/>' for dx, dy in ((-84, 458), (84, 458), (-36, 262), (36, 262)))
svg = mascot("m9", CX, 1720, sc, style="xray", pose=X_POSE) + joints
ep.scene("s09", s, e, svg, origin="50% 55%")
ep.js(f'tl.fromTo(".s09-j",{{scale:0.6,transformOrigin:"50% 50%"}},{{scale:1.3,transformOrigin:"50% 50%",duration:0.5,yoyo:true,repeat:{int((e - s) / 0.5)},ease:"sine.inOut",immediateRender:false}},{s:.3f});')
ep.cue("hooves_strain.mp3", s, 0.8)
ep.floor(s, 0.4, 0.0)

# ---------------------------------------------------------------- S10 the horses pull — again — and again
s, e = cut(78), cut(84)
ep.scene("s10", s, e, rig("r10", dist=0.8), origin="50% 50%", fx=[(s, e, "ash", dict(n=60, sp=80, color="#6a5a50"))])
for t in (W(79), W(81), W(83)):
    pull("r10", t - 0.05, 0.2, 50, "power3.out")
    pull("r10", t + 0.2, 0.4, 0, "power2.in")
    ep.shake("#s10-shake", t, 0.3, 16)
    ep.cue("whip_crack.mp3", t - 0.08, 0.8)
    ep.cue("impact-bass-2.mp3", t, 0.5)
ep.cue("horse_neigh.mp3", W(80), 0.6)
ep.floor(s, 0.45, 0.2)

# ---------------------------------------------------------------- S11 for almost an hour, nothing gives
s, e = cut(84), cut(90)
ep.timer("s11", s, e, s + 0.1, WE(87) + 0.2, 0, 55, "n", "MINUTES", 1.0)
ep.cue("hooves_strain.mp3", s, 0.6)
ep.floor(s, 0.4, 0.0)

# ---------------------------------------------------------------- S12 finally, the executioner takes a knife and cuts through your joints
s, e = cut(90), cut(101)
cuts = "".join(f'<g class="s12-c" id="s12-c{k}" opacity="0" filter="url(#glow)">' + line(CX + dx * sc - 40, 1720 - dy * sc - 26, CX + dx * sc + 40, 1720 - dy * sc + 26, "#FFFFFF", 12) + '</g>' for k, (dx, dy) in enumerate(((-84, 458), (84, 458), (-36, 262), (36, 262))))
svg = mascot("m12", CX, 1720, sc, style="xray", pose=X_POSE) + cuts
ep.scene("s12", s, e, svg, origin="50% 55%", drift=0.03)
for k in range(4):
    t = W(97) + k * 0.28
    ep.js(f'tl.to("#s12-c{k}",{{opacity:1,duration:0.05}},{t:.3f});')
    ep.flash(t, 0.25, 0.15)
    ep.cue("scalpel.mp3", t - 0.03, 0.7)
ep.floor(s, 0.5, 0.4)

# ---------------------------------------------------------------- S13 on the next pull, your arms and legs tear away
s, e = cut(101), cut(111)
ep.scene("s13", s, e, rig("r13", dist=0.8), origin="50% 50%", fx=[(W(109), W(109) + 1.0, "sparks", dict(cx=CX, cy=CY, n=60, r=600, dur=1.0, color="#FF3B36", g=200))])
tt = W(109) - 0.05
ep.cue("whip_crack.mp3", W(104) - 0.05, 0.9)
pull("r13", W(104), tt - W(104), 40, "power1.in")
pull("r13", tt, 0.6, 700, "power3.in")
ep.js(f'tl.to(".r13-rope",{{opacity:0,duration:0.2}},{tt + 0.15:.3f});')
ep.js(f'tl.to("#r13-you",{{opacity:0.25,duration:0.3}},{tt:.3f});')
ep.flash(tt, 1.0, 0.7)
ep.shake("#s13-shake", tt, 0.6, 26)
ep.cue("bone_crack.mp3", tt - 0.03, 1.0)
ep.cue("impact-bass-1.mp3", tt, 1.0)
ep.cue("horse_neigh.mp3", tt + 0.2, 0.8)
ep.floor(s, 0.5, 0.4)

# ---------------------------------------------------------------- S14 witnesses said you were still alive
s, e = cut(111), cut(117)
svg = crowd("s14-a", 1000, 8, 14) + crowd("s14-b", 1300, 9, 15)
ep.scene("s14", s, e, f'<g transform="translate(540,1150) scale(1.3) translate(-540,-1150)">{svg}</g>', origin="50% 55%",
         fx=[(W(114), e, "ecg", dict(x0=80, x1=1000, y=640, amp=60, period=520, speed=300))])
ep.cue("crowd_murmur.mp3", s, 0.6)
ep.cue("heart.wav", W(115), 0.6)
ep.floor(s, 0.3, 0.0)

# ---------------------------------------------------------------- ending
ep.ending(cut(117), 120)
ep.hook("TORN BY *4 HORSES*", "PARIS · 1757")
ep.write(red=["horses", "apart", "king", "scratched", "sulfur", "lead", "oil", "legs", "directions", "stronger", "again", "hour", "joints", "away", "alive"])
