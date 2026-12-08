# Format: lander inserts

Short clips for a landing page (L02, a listicle lander): before-and-after loop clips per section, plus shorter inserts that slot between existing clips with matching first and last frames. Raw TikTok-style iPhone UGC, landscape 4:3, 1440×1080, silent.

## When to use it

A page needs a looping proof clip per reason (slime on the old product, filters in the bin, the cleaning chore, the animal refusing), and real product footage already exists. The product's own motion (draining, refilling) stays the editor's real footage; generate only the "before" halves and the animal and room beats.

## Structure and beats

- **One slot per section**, named by the brief's deliverable convention (`L02_<SLOT>`): hero (walks up, drinks, walks off), reasons 1–5 (old product before, ours after), one buy-box still.
- **A slot's file is often a cut of several working clips** (V2 and V6 were three each).
- **Inserts are cut-in beats**: "she just drinks, no head-lift and no exit, so it cuts in anywhere over the drinking beat."
- **Output:** MP4 H.264, 24 or 30 fps, no audio, under 2 MB; the still a JPG under 400 KB.

## Build first

The animal's block, one shared set (the same surface for before and after so they cut together), the rival product's accurate shape as an Element, the product's angle-matched Elements, and a TRUE first frame for any clip that starts with a move (card 25 existed so the walk-up didn't start mid-drink).

## Model routing

Stills on Nano Banana Pro with the GPT pair, sequential stills edited off the approved previous one. L02 animated on Seedance with a Kling switch; current defaults are Gemini Omni Flash 1.2 or Kling 4. One camera angle per clip: given two angles, Seedance invented a third.

## Locks it needs most

A UGC LOCK in every prompt body (so it travels with the copy), FRAMING (never tightens; the product stays readable), CHOICE (a still is a held state), WATER (moves only where touched), COAT, GEOMETRY HOLD, SUBJECT-COUNT, and SPEED for timelapses ("If in doubt FASTER").

## Pitfalls already hit, as rules

- **"Raw iPhone, filmed for TikTok"** means not film, not stock: write off-angle framing, handheld shake and uneven exposure into the body. The tail alone gave "movie shots".
- **State who holds the camera** (V4 had to be first person).
- **Match scale and distance to the neighbouring shot**, or the cut jumps.
- **If the product image is right, only swap the surface**; redrawn units came back "fat".
- **Two passes:** scene and framing first, then an edit that corrects only the rival product against its Element.
- **Slime subtle but present** (it went too pink, then vanished).
- **Merge actions that are one beat**; a timelapse shows many parts and every tool, not zoom-ins; a product is shown by rotating it, not played with.
- **Frame matching is a goal, not a blocker**: the editor fixes small mismatches in post.

## Worked example: L02 V1 (the hero drinking insert)

A close second angle that cuts in over the drinking beat of the hero clip. Verbatim from the board (card 20):

```
GLOBAL STYLE: Photoreal raw iPhone UGC, everyday handheld phone footage, natural light, slightly soft, off-angled. Landscape 4:3, 1440x1080. NOT cinematic, NOT a film or movie look, NOT stock footage, no colour grade, no shallow depth of field.
FULL-BLEED LOCK: the scene fills the frame edge to edge as in @Image1 — no border, no letterbox.
SCENE: Close on the cat's face, she drinks steadily from the AquaOne tray.
CHARACTERS: Exactly the animal in @Image1. One cat. Nobody else — no people, no hands, no second animal.
LOCATION: Exactly the scene in @Image1 — do not redesign, re-proportion or redraw any part of it.
FIRST FRAME AND BLOCKING: As attached.
SHOT: Locked off at the attached low three-quarter height. No camera movement, no zoom, no pan.
ACTION: One primary action — 0.0-5.0s she drinks: steady lapping at about two laps a second in short bursts of three or four, with a clear pause between bursts. Her tongue touches the surface and withdraws, the water dimpling only where it lands. Small secondary beats: one slow blink around 1.5s, an ear flick around 3.0s, the faintest shift of her shoulder. She stays drinking for the whole clip — she does not lift her head away or leave.
PACE LOCK: about two laps a second with pauses between bursts, never four, never continuous. If in doubt, err slower.
FRAMING LOCK: the framing never tightens — the tray, the cat-head spout and the top of the clear tank stay visible in frame for the whole clip, so it is always obvious what she is drinking from.
WATER LOCK: the water moves ONLY where her tongue touches it — small local dimples and rings at that point, nothing else. No swirl, no flow across the tray, no spill, nothing runs down the housing.
MOUTH LOCK: no people in frame and no speech; her mouth works only while lapping.
HAND LOCK: no hands enter frame at any point.
STILLNESS LOCK: the unit, floor, wall and background stay completely still.
SUBJECT-COUNT LOCK: exactly one cat, one unit. Nothing enters frame.
GEOMETRY HOLD LOCK: the AquaOne keeps the exact proportions of @Image1.
LIGHTING: Unchanging.
AUDIO: Silent.
NEGATIVE: inconsistent style, harsh edges, oversaturated, watermark, camera move, zoom, cinematic look, shallow depth of field, colour grade, frantic lapping, cat lifting head away, cat walking off, rippling water, spilling water, second animal, human hands, text, 3D render.
```

**What a current card would change:** very little: add a SPEED LOCK and route to Omni Flash. Its image card (19) already tagged an angle Element (`@p8-low-3-4-front-drinking`) by id, the current way. The 4:3 frame in place of 9:16 is deliberate; keep it.

## How to adapt to another brand

Map the page's sections to slots named by its deliverable convention. Generate only what real footage can't give (the "before" product, the animal or person, the room), build one shared set so before and after cut together, and carry the UGC LOCK and the page's aspect ratio in every prompt.
