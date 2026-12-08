# Format: chained POV clip

One long first-person clip built by chaining short generations, each starting from the previous clip's last sharp frame (B270: hands holding a phone on a call at a front desk, a cat lying on the counter). All voices are added in post; the picture only carries believable hands and a living animal for the length of the script.

## When to use it

A dialogue-led script (a phone call, a voice note) where the picture is one continuous POV and the words sell. B270 imitated a competitor's reception-call video. LIVE track, photoreal phone footage.

## Structure and beats

1. **Intro** (8s): rings about 5s, timed to the first voice line, then the thumb taps Accept and the in-call screen shows.
2. **General** (15s, reused): listening, micro-adjustments, one grip change, the animal alive. Rerun off each last frame for the middle.
3. **Loop closer** (15s): ends on the opening "call accepted" still, so 3–4 general clips plus the closer can loop instead of a long chain.
4. **Audio in post:** two voice tracks, the caller band-passed to sound like a phone.

## Build first

The "accepting call" and "call accepted" stills with hands, wardrobe and animal fixed (the editor supplied them), and the screen layout in words: time top left, caller name a blur, six round buttons.

## Model routing

B270: intro on Seedance (Kling was expected to garble the call buttons), general and closer on Kling at 15s, its limit and the cheapest; a description-only intro fallback was Seedance only. Current defaults for silent b-roll are Gemini Omni Flash 1.2 or Kling 4; Kling's 15s ceiling is why it suits long chains.

## Locks it needs most

SCREEN (pixel-identical, the name "a soft unreadable blur, never sharpened into letters"), DECLINE/END (the exact button and its position; the thumb never returns), HAND, WARDROBE, ALIVE and PLACE for the animal, STILLNESS, SUBJECT-COUNT, GEOMETRY HOLD.

## Pitfalls already hit, as rules

- **Name the button and where it is.** The first intro pressed End (135 credits lost): the thumb sat over Decline and the card never said which side Accept is. Supply the after-state as an end frame.
- **A secondary subject freezes** while the model animates the primary action. Give the animal timed motion every second and name each move in the ALIVE LOCK.
- **Identical start and end poses freeze the subject.** The end frame must differ.
- **Blurs sharpen over a chain** into invented letters. Call the blur a blur ("if in doubt, blurrier"); zoom on each last frame before chaining and restart from the clean still if it drifted.
- **Don't lock against the reference** (a "no rings" line fought a visible ring).
- **A rejection read as a copyright filter**: "iPhone" was removed, but attachments (an iOS-style screen, logos) are likelier; isolate them one at a time.
- **On-screen captions morph**; the fallback removed them and locked the icon layout.

## Worked example: B270 (front-desk phone call)

Verbatim from the board (card 2, the general clip reused for every middle clip):

```
GLOBAL STYLE: Photoreal first-person smartphone footage, natural window light. Vertical 9:16.
FULL-BLEED LOCK: the scene fills the frame edge to edge as in @Image1.

SCENE: A front-desk worker, seen only as hands, listens to a phone call beside a ginger cat.

CHARACTERS: The two hands and ginger cat of @Image1. No face.

LOCATION: Exactly the scene in @Image1 — do not redesign or redraw any part of it.

FIRST FRAME AND BLOCKING: As attached. Call connected, in-call screen showing. The first frame's grip is Grip A.

SHOT: Handheld first-person, counter height, sway under 1%. No zoom, pan or push-in.

ACTION: One primary action — listening. 0.0–5.0s hold Grip A, micro-adjustments only. 5.0–8.5s switch grip: if both hands hold the phone, the right hand releases and rests palm down on the counter, lower foreground, clear of the cat; left hand keeps the phone raised; if one hand holds it, the free hand rises and joins on the phone's other edge. 8.5–15.0s hold the new grip, micro-adjustments only. Cat, always moving: breathing flank, ear twitches, tail tip flicks, slow blinks, head looks around and back every four to five seconds.

PACE LOCK: the grip switch takes about two seconds, no snatch. If in doubt, err slower. Cat head turns take about one second, not floaty. If in doubt, err faster. Not fidgety.
SCREEN LOCK: the in-call screen stays pixel-identical to the first frame: time at top left, the caller name a soft unreadable blur, never sharpened into letters (if in doubt, blurrier), six round buttons with captions unchanged. No hang-up, no banner, no new words.
HAND LOCK: fingers together, curved around the edges, thumbs on the sides. No fanning or waving.
WARDROBE LOCK: sage-green sleeves; hands and ring exactly as in the first frame.
ALIVE LOCK: the cat moves in every second — breathing, ears, tail, blinks; never a statue, never frozen.
PLACE LOCK: the cat stays lying at right, no standing or walking off; hands never touch her.
MOUTH LOCK: cat's mouth closed. No face.
STILLNESS LOCK: treat jar, pen, keyboard, cat tree, plants, window stay still.
SUBJECT-COUNT LOCK: two hands, one cat. Nothing enters frame.
GEOMETRY HOLD LOCK: counter, phone, hands and cat keep the exact proportions of @Image1.

LIGHTING: Unchanging.
AUDIO: Silent — voices added in post.

NEGATIVE: camera move, readable caller name, garbled screen text, hang-up, extra fingers, fanned hands, cat standing, face in frame.
```

**What a current card would change:** almost nothing. On Canvas each last-frame screenshot is wired as `@Image1` (`@Start Frame` is only for Kling outside Canvas), and a SPEED LOCK is added. This text is the live board's (pulled 2026-11-23); the batch archive's rebuilt copy differs slightly.

## How to adapt to another brand

Choose the POV the script's speaker would hold (a phone, a wheel, a counter) and one living secondary subject (a pet, a child's hand, steam from a cup). Fix the screen or object layout in words; make one intro, one reusable middle clip and one loop closer; voices in post.
