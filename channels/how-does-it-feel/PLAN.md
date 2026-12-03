# How does it feel? — production notes

Owner's brief (2026-11-26): remake the owner's 4 Russian shorts in English, better than the originals, every video opens with
"How does it feel?", no sponsor inserts, rendered with `npx hyperframes`. Voice: placeholder **Brian** (free key) until the
owner buys an ElevenLabs plan and picks a voice — then re-run `kit/tts.py` + build + mix + render (word timings drive every cut).

## Layout

- `STYLE.md` — the house style (measured from the 4 references, frame by frame).
- `reference/v1..v4/` — forensic reports + Russian transcripts of the originals (v1 Hiroshima, v2 electric chair, v3 brazen bull, v4 stake).
- `kit/lib.py` — shared builder (neon helpers, mascot rig, scene/camera, captions, FX canvas, grain, HTML template).
- `kit/tts.py` — ElevenLabs VO with word timestamps. `kit/mix.py` — VO + music + SFX at -14 LUFS. `kit/sfx/` — sound library.
- `episodes/NN-slug/` — `script.txt`, `build.py` (scenes), `sfx.py` (cue list), `audio/`, `project/` (HyperFrames project).

## Pipeline per episode

1. `python3 kit/tts.py episodes/NN [voice_id name]`
2. `python3 episodes/NN/build.py` → `episodes/NN/project/index.html` + `timing.json`
3. `python3 kit/mix.py episodes/NN` → `project/assets/mix.mp3`
4. `cd episodes/NN/project && npx hyperframes lint && npx hyperframes check --json`
5. `npx hyperframes render --output <scratchpad>/NN.mp4`, then QC every 5th frame on contact sheets.

## Gotchas learned on the pilot

- GSAP `svgOrigin` is in global SVG coords: rotate rigged joints with `attr:{transform:"rotate(a)"}` on a group whose parent holds the translate.
- Never GSAP-transform an element that already has a `transform` attribute: wrap it.
- SVG filters vanish on zero-height bboxes (horizontal lines): pad with a transparent rect (`N()` does this).
- `fromTo` later in the timeline needs `immediateRender:false`, or its from-state shows from frame 0.
- Captions at `top:300px` and gauges above y≈1250 keep the YouTube Shorts safe zone clean.

## Status

- Built and checked: 01 brazen bull, 02 hiroshima, 03 electric chair, 04 stake (placeholder voice: Brian).
- Next: the owner picks the channel voice, then re-voice, rebuild, remix and re-render all four.

## Batch 2 (owner picked 2026-11-27): not only executions — any "How does it feel?"

05 space without a suit · 06 dinosaur asteroid · 07 Everest death zone · 08 Titanic · 09 Chernobyl.
Same pipeline: Jax (w1ovTGXs1yF9qRmr8AO9), `kit/tts.py` → `kit/tighten.py` → `build.py` → `kit/music.py` (music.json) → `kit/mix.py` → render → agent QC.
Every script opens "How does it feel? When…" and ends "And then... comes darkness." (shared `ep.ending`).
Facts kept conservative (LeBlanc 1966 vacuum accident; Chicxulub 10 km / 20 km/s; death zone 8,000 m, 1/3 oxygen;
Titanic −2 °C, ~1,500 dead, 2:20 AM; Chernobyl 1:23 AM, 28 ARS deaths within months).

## Batch 3 (owner picked 2026-11-27): 10 Nutty Putty cave · 11 buried alive · 12 lava · 13 Titan submersible · 14 eleven days awake

Same pipeline. New ElevenLabs sound effects via `kit/sfxgen.py` (rock scrape, rope snap, dirt thuds, nails on wood, lava, sonar, hull creak, implosion, glitch).
Facts kept conservative: Nutty Putty 2009, ~25 cm passage, 27 h, >100 rescuers, cave sealed; coffin air ~5 h; lava ~1,200 °C and ~3× denser than a body;
Titan 18 June 2023, five aboard, comms lost at 1 h 45 min, implosion ~1 ms vs ~100 ms to perceive pain; Randy Gardner 1963–64, 264 h.

## Batch 4 (owner picked 2026-11-27): 15 ten-km fall · 16 elevator fall · 17 sinking car · 18 sucked out of a plane window

Facts kept conservative: Vulović 26 Jan 1972, 10,160 m, sole survivor of 28; Betty Lou Oliver 28 Jul 1945, 75 floors, coiled cable + air cushion;
sinking car floats ~1 min, door load ~500 kg, "seatbelt off, window open, get out"; BA 5390 10 Jun 1990, ~5.3 km, 84 of 90 bolts undersized, ~20 min, survived.
Gotcha: tweening x/y/rotation with svgOrigin on a group nested inside a translated/scaled group misplaces it; tween `attr:{transform:"translate() rotate(a cx cy)"}` instead.
ElevenLabs Music rejects plans that echo famous titles (e.g. "vertigo") as copyrighted_material_detected; reword the style.

## Batch 5 (owner picked 2026-11-29): 19 breaking wheel · 20 awake in surgery · 21 quietest room · 22 tornado

Owner asked for a story set-up ("предыстория") after the hook, like their Russian breaking-wheel short: 2-3 lines of
"you're accused / you're on the table / you step inside" before the ordeal. Keep "How does it feel? When…" in the first 2 s.
Facts: wheel used in Europe into the 1800s; anesthesia awareness up to ~1 in 1,000; Orfield anechoic chamber, Minneapolis,
99.99% absorption (no hard "45 minutes" claim); Matt Suter, Missouri 2006, ~398 m.

## Hook title (2026-11-29, after first analytics: 53.5% viewed vs 46.5% swiped)

Every episode now calls `ep.hook("TOPIC *KEYWORD*", "SUBLINE")` before `ep.write`: a big topic title under the
"HOW DOES IT FEEL?" caption from frame 0 (so the feed preview and thumbnail say what the video is) until the hook
sentence ends, plus a hard impact at t=0. Applied to 04–22 (01–03 were already published).

## Batch 6 (owner picked 2026-12-03): 23 blood eagle · 24 torn by four horses (Damiens, 1757)

The owner supplied their own music track (a SoundCloud hardtekk edit, ~143 BPM, drop at ~14 s). It is NOT stored in the repo
(likely third-party copyright). `kit/mix.py` now takes `[music [delay [volume [out]]]]` so a supplied track can be laid in with
its drop on a story beat. Each episode is delivered twice: with the owner's track, and with an ElevenLabs track in the same style
(`music.json`, safe from Content ID), muxed onto the same render.
