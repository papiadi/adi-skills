# Format: cinematic concept hooks

High-concept attention hooks, many variants over one shared body. Each hook is one 4–5 second concept clip that dramatises its line: the product assembled by robotic arms in a forge, a museum press reveal, floating parts snapping together (B335); a vacuum sucking a rival's filter, an "EXHIBIT A" evidence bag, spotlit pedestals, a lid lifted onto hidden slime (B357).

## When to use it

Hook-iteration passes: the body is fixed and five to ten new lines each need a visual. The concept is a metaphor for the line. The register is cinematic or UGC (a phone inside the press crowd), as the brief says.

## Structure and beats

One clip per hook, one concept, one primary action, about 4–5 seconds. Built one of three ways: animate the editor's reference still as `@Image1`; interpolate start and end stills (build open → finished); or image first, then video, when the first step fixes product geometry or a new opening state. One generation can't cut between angles: pick one, or join them with one described camera move.

## Build first

Angle-matched product Elements for every frame showing it, rival products stripped to shape, and hero props described whole, including the part a hand grips (B335's vacuum lost its handle when written as "head unit").

## Model routing

Stills on Nano Banana Pro with the GPT pair. The sources ran Seedance with a Kling switch and called element-tag cards "Seedance only". Today video prompts never tag Elements: make the image first, then animate the wired `@Image1` on Gemini Omni Flash 1.2 or Kling 4.

## Locks it needs most

SHAPE naming look-alikes ("never a round pot, rice cooker, humidifier or vacuum"), GEOMETRY HOLD, EMPTY-ARM in a finished-build end frame, DRY for display pieces, STILLNESS, SUBJECT-COUNT, ORIENTATION for inserted parts.

## Pitfalls already hit, as rules

- **A good wrong result becomes the END frame.** The forge generation came out assembled; it became the end frame and a start frame was built. The finished-build arm holds nothing.
- **A lit start still can't show a light turning on.** Start dark; a museum piece is off, empty, dry.
- **Spell out hold beats**: "stays still for about 1–2 seconds, then it goes down rapidly".
- **Editing a reference inherits its polish.** "Regenerate" means a description-only fresh generation; a reference that keeps forcing the wrong result gets dropped.
- **Restrictor false positives**: teardown, motor, wires, cables, disassembled in a dark workshop, active burning and weapon words got blocked. Use clean named props.
- **Gestures can be added in the video** from hand-free stills; a bad middle frame can become a described push-in.
- **One asked-for edit is one prompt.** Flag concerns; don't restructure.

## Worked example: B357 H3 (a vacuum sucks the rival fountain's filter)

Ten Dyson-themed hooks over B335's body; H3 animates the editor's reference frame. Verbatim from the board:

```
GLOBAL STYLE: Photoreal handheld home footage, bright window light, UGC. Vertical 9:16.
FULL-BLEED LOCK: fills frame edge to edge as in @Image1 — no border.
SCENE: A cordless stick vacuum is pressed onto the top of a cat fountain, sucking at the flower spout and filter as water splashes; the nozzle gets stuck and wet.
CHARACTERS: None — only the vacuum and the fountain. No person fully in frame (a hand may hold the vacuum as in @Image1).
LOCATION: Exactly the room and objects in @Image1 — the blue-reservoir cat fountain on the wood floor by the window, the stick vacuum nozzle on top. Do not redesign any part of it.
FIRST FRAME AND BLOCKING: As attached — the vacuum nozzle pressed onto the fountain's flower top, mid-suck, water already spraying.
SHOT: Locked off or a faint handheld sway, close on the suction point. No zoom, no pan.
ACTION: One primary action — 0.0-2.0s the vacuum sucks hard at the flower spout and filter, water spraying sideways in droplets; 2.0-4.0s the nozzle stays stuck to the wet filter, dribbling water, the spray settling. The suck is forceful; droplets fly FASTER, erring energetic. Only the water and a slight nozzle wobble move.
WATER LOCK: water sprays and drips only around the suction point — no flooding the whole floor; the spray errs lively but stays local.
STILLNESS LOCK: the fountain body, floor and window stay fixed; only the water spray and the nozzle move.
SUBJECT-COUNT LOCK: one vacuum, one fountain. No cat, no second device.
LIGHTING: Unchanging — daylight from the window.
AUDIO: a loud vacuum whirr, wet sucking and splattering water. No music, no voice.
NEGATIVE: inconsistent style, oversaturated, watermark, camera zoom, text, a cat, a second vacuum, the fountain changing shape, the whole floor flooding.
```

**What a current card would change:** add GEOMETRY HOLD and SPEED locks, choose one camera behaviour (not "locked off or a faint sway"), route to Omni Flash, silent unless the editor wants the sound. By contrast B357's H8 evidence bag tagged two Elements inside its video prompt and rendered the label as text; today that is an image card with the tags, a video card on `@Image1` with none, and "EXHIBIT A" added in the edit.

## How to adapt to another brand

Turn the comparison in the hook line (the famous product, the old way, the evidence) into one physical event readable in two seconds. Strip rival brands to shape, keep the hero product accurate via an angle-matched Element, and pick the register per hook.
