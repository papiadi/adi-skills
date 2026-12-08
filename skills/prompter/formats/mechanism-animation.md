# Format: mechanism animation

How-it-works cutaways that show why the problem happens and how the product differs: a recirculating loop, one-way flow, a "design flaw" explainer, or a microscope callout on a real photo. 2D (pencil and watercolour, hand-inked flat colour, flat vector) or 3D.

## When to use it

On the script line that explains the mechanism ("same water, round and round", "used water never goes back"), and on the bacteria line when real footage shows only grime. ANIM track; one style world per cutaway set.

## Structure and beats

- **Villain cutaway:** semi-transparent shell, one body of murky water (hair, crumbs, sediment), pump centred under the spout, arrows tracing one loop. Clips: the loop runs, the grime gathers a little, a push-in under 5%.
- **Product cutaway:** two chambers, water moving one way, levels changing (clean down, used up).
- **Transform** (B302 b15, 7 seconds in five phases): loop, lid lifts away, arrows fade, a wall drops, one side turns clear.
- **Callout:** a circular microscope window on a real interior photo, a plain line (no arrowhead) to the dirtiest spot, a living colony inside.

## Build first

The style line, one cutaway still per unit in that style with the true pump position and loop route, and colour coding (clean cool and clear, used warm and clouded, slime pink, hair dark strands). For callouts, approve one hero still before deriving the rest.

## Model routing

Stills on Nano Banana Pro with the GPT pair. The sources animated on Seedance with a Kling switch; current defaults send silent cutaways to Gemini Omni Flash 1.2, then Kling 4. A no-reference text-to-video version is Seedance only.

## Locks it needs most

FLOW (one direction, one closed circle), WATER (never freezes, never turbulent), GEOMETRY HOLD, STILLNESS (outlines and paper still), POLLUTION or SLIME (one way, never sludge), SHAPE naming the look-alike ("never a rice cooker"), LABEL if labels exist, MENACE plus INSET for callouts.

## Pitfalls already hit, as rules

- **The water itself must visibly move** (streaks, travelling ripples, specks at visible speed, "err faster"); arrows alone don't read as flow (B302 b4 vs b7).
- **A tiny arrow clamp kills arrow motion** ("<2% of frame", B358 items 4–5). When arrows should move, say they flow along their shafts the way they point.
- **Troublesome arrows come out of the still** and go in post; drop the word "arrows" even from negatives, since naming seeds it (B265).
- **Falling water renders as stiff columns.** Write thin wavering streams breaking into drips.
- **Colour comes from the still** ("the same murky colour as the lower water"), and timing goes in seconds ("slowly" meant a few seconds).
- **A derived callout borrows parts** when the target looks like the hero; use a fresh generation.
- **Callout video has two layers:** a subtle phone push on the photo, a lively colony that never crosses the ring.

## Worked example: B283 (the "design flaw" loop)

A grief testimonial needed one recirculating tank explained in 2D: three 3-second clips off one still (loop, slime, push-in), plus a Seedance no-reference version. Verbatim from the board (b12A):

```
GLOBAL STYLE: Clean hand-inked 2D explainer illustration, flat colour, fine dark ink outline, warm paper-white background, steady line weight. Vertical 9:16.
FULL-BLEED LOCK: the drawing fills the frame edge to edge as in @Image1 — no white border, no ragged painted edge.
SCENE: A 2D explainer drawing of a traditional fountain whose one body of water loops round and round, exactly as drawn.
CHARACTERS: Exactly the drawn elements in @Image1. Nothing new is drawn.
LOCATION: Exactly the drawing in @Image1 — do not redesign, re-proportion or redraw any part of it.
FIRST FRAME AND BLOCKING: As attached.
SHOT: Locked off. No camera movement, no zoom, no pan.
ACTION: One primary action — 0.0–3.0s the drawn water and its small flow arrows travel steadily once around the drawn loop at an even, calm speed. If in doubt, err slower.
PACE LOCK: a calm even drift, not a rush; one lap takes longer than the clip.
FLOW LOCK: the water loops in the exact direction drawn in @Image1 and keeps going round; it never reverses, never splits, never leaves the loop.
LABEL LOCK: the handwritten caption "same water, round and round" keeps its exact wording, size and weight, in place, never rewritten or animated into other words.
STILLNESS LOCK: everything not named in ACTION stays exactly as drawn. Brightness stays constant.
SUBJECT-COUNT LOCK: only the drawn elements. Nothing enters frame.
GEOMETRY HOLD LOCK: every drawn part keeps the exact proportions of @Image1.
LIGHTING: Unchanging.
AUDIO: Silent.
NEGATIVE: inconsistent style, harsh edges, oversaturated, watermark, camera move, zoom, text, 3D render, glossy skin, photoreal, extra elements, distorted label text, mismatched elements.
```

**What a current card would change:** the still would carry no caption (the editor later asked for a text-free version, and current cards generate no text), so the LABEL LOCK goes; a WATER LOCK is added; and "err slower" becomes "err faster", after B302 found calm loops read as still.

## How to adapt to another brand

Draw the brand's mechanism as one path: what goes in, where it goes, what never comes back. Use the competitor's real interior geometry stripped of branding, the product's true geometry from the brand pack, and one style world for the set.
