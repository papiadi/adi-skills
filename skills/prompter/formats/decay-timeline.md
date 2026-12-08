# Format: decay timeline

The problem object getting worse over time, one script line per stage: minute 1 → hour 1 → hour 3 → hour 6 for a water bowl (B263), first month → six months → a year → years later (B302). The camera returns to the same object; each stage is subtly worse. Stage labels ("hour three") are added in the edit, never generated.

## When to use it

When the claim is "it looks fine but it isn't" and time is the villain. Usually LIVE track: photoreal phone b-roll, often cut with an a-roll speaker and inserts (a microscope dive, a scan overlay, a split screen).

## Structure and beats

- **Stage 0, clean:** a fresh object, often with the animal drinking. It must read clean.
- **Stages 1 to n:** the same object, same family of angles, residue growing only in the stated categories (hair and dust, more dust, a film you can feel, more particles while the water still looks clear).
- **Proof beats:** a finger along the film, tipping it into the sink, a surface-to-microscope dive.
- **Consequence beats:** the animal refusing, then lying ill by the object; B302 swiped a phone from the healthy animal to the same animal on an IV.
- **Split screen:** B263 h2.1, one sick animal in a clinic between two healthy ones at home.

## Build first

The object as a PROP block pasted word for word into every card, one room block with light continuity, the hero animal's block, and a written residue ladder (what each stage adds) before any prompt.

## Model routing

Stills on Nano Banana Pro with the GPT pair, each stage edited off the approved previous one. Held clips are silent b-roll: Gemini Omni Flash 1.2 or Kling 4 under current defaults (the sources used Seedance with a Kling switch). A description-only dive with no references is Seedance only.

## Locks it needs most

RESIDUE ("worsen only the amount already established … if in doubt, use less"), WATER (still unless touched), STILLNESS, NO-UI (no timestamp, date or REC dot), SAME-ANIMAL ("ill, not older"), WASTING and DIGNITY, CONTINUITY plus SINGLE-VIEW for dives, SPLIT for panels.

## Pitfalls already hit, as rules

- **An undescribed prop renders generic** (B263 b14 lost the white bowl). Paste the PROP block every time.
- **Worsen only what is there**: no new food bits or large debris.
- **A held clip must not decay on camera**: "nothing new appears and nothing grows, spreads or darkens".
- **The clean stage must read clean.** B302 h4 shows barely visible hair first ("it's not that bad"), then zooms in to the bacteria.
- **A dive is one camera move, not a transition**: start frame only, push then dive, CONTINUITY and SINGLE-VIEW.
- **Illness is health, not age**: same young animal, no grey muzzle.
- **One card per angle**; a single card for three refill angles was rejected.
- **A three-panel split with moving animals can fail**; fall back to one clip per panel.

## Worked example: B263 (the water bowl at hour 1, 3 and 6)

A vet nurse talks over a white bowl going bad; each stage is a top-down phone still with a held 5-second clip. Verbatim from the board (b4, image):

```
REFERENCES: @Image1 = b3 ref.png — the established hair, dust and bowl look to worsen from; use it only for contents, colours and light — not its camera height, framing or relationship to the bowl.

A plain white ceramic round bowl, same setting as b3 — light wood floor, window, baseboard — soft daylight. No cat present.

The water surface shows a visibly greater scatter of fine hair strands and dust particulate than b3, slightly more cloudiness beginning to form, but still a subtle, dusty, "slightly disgusting" read rather than an obviously dirty bowl. GROSS-OUT LOCK: worsen only the amount of dust and hair already established — no food bits, no large new debris, nothing that wasn't already present in b3's category of mess; "if in doubt, use less."

ANGLE: a new angle distinct from b3's exact top-down framing — a different camera position within the same A-OverheadFloor family.

LIGHTING: same daylight continuity as b3.

REALISM: shot on iPhone 15 Pro, natural smartphone macro-video look, slightly soft, no artificial smoothing, no filter, no glossy render.

NEGATIVE: no cat, no hand, no food bits, no exaggerated sludge, no product visible.
```

**What a current card would change:** tag the approved hour-one still (or the bowl's Element) by id instead of an `@Image1` upload, paste the full bowl PROP block instead of "same setting as b3", and name off-level framing, sensor noise and light direction rather than rely on the iPhone tail.

## How to adapt to another brand

Find the object that silently degrades (bowl, filter, tank, brush head) and the time scale the claim honestly supports. Write the residue ladder from the brand's claims, never past them, and keep one object, one set and one angle family so time is the only change.
