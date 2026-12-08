# Format: whiteboard time-lapse (and the board-flip hook)

## What it is and when to use it

A person, back to camera, writes a two-column comparison on a large whiteboard or flipchart: the villain product on the left in red, the product on the right in green. The board is built as checkpoint stills (CP0 blank to CP7 finished), and each pair of neighbouring checkpoints is joined by a sped-up "time-lapse writing" clip. Speed-up was chosen because it reads more organic than real-time writing, it hides AI flaws, and it lets the editor stretch or squeeze a clip to the voiceover (B358). Use it for a point-by-point "villain vs product" explainer read over voiceover. It doubles as a **template**: only the header word, the villain product photo and the villain-specific rows change between versions.

**Board-flip hook variant (B301).** A woman stands beside a two-sided easel, swivels it to reveal handwritten hook text, says the hook line on camera and taps the red words with a capped marker as she says them. It is a single spoken clip, not a checkpoint chain.

## Structure and beats

- **CP0** blank board, framed square-on and nearly full-frame, with the writer entering at the far left edge.
- **CP1** headers (VILLAIN / VS / PRODUCT) and the centre divider.
- **CP2** products row: a printed photo of each product taped on, a red dollar sign beside the villain and a green doodle beside the product.
- **CP3 to CP6** one comparison row each (left claim, right answer).
- **CP7** the call to action, in space reserved from CP0.
- **Clips V1 to V7**: start CP to end CP, one beat each, timed to the voiceover marks.

## Cast and references to build first

- The writer: one person, back to camera, described once (hair, shirt, sleeves) and repeated word for word.
- The board and room in CP0. Every later checkpoint is an edit of the previous one ("EXACT REFERENCE IMAGE OF the attached board — keep ... identical ... ONLY add").
- Product Elements for the CP2 photos. B358 attached the villain photo as an Element per version and typed the `@` tags by hand so they bound on Canvas.

## Model routing

- Checkpoints: the Nano and GPT pair, two results per checkpoint to choose from or tweak (B358 ran 2k, 9:16).
- Clips: start CP plus end CP, silent. B358 ran Seedance 2.5 at 720p by the editor's choice, with a parallel Kling node set. Durations followed the audio marks, 6 to 13s.
- Board flip: Seedance with audio on, 7s per hook (B301). B301 tested the voice first on VEO 3.1.

## Locks this format needs most

- **LAYOUT LOCK** (images): add only what this step names; everything below stays blank; keep content compact and high; leave a bottom margin. It must never list future content.
- **MATCH LOCK** (clips): the finished board equals the end frame; a mark not on the end frame is never made.
- **WRITING LOCK**: each mark appears only under the moving marker tip, in writing order; nothing pops or fades in.
- **PLACE vs DRAW**: photos are pressed on and taped, never drawn.
- **RAMP LOCK**: one uniform sped-up pace from first frame to last, bursts on the marks, SPACE between (he leans off so the board is readable).
- **POSTURE** ladder: stand, lean, slight crouch, clear crouch, near squat as the rows go down.
- **FRAMING**: partial at the left column, more of his back as he reaches right; the camera never moves.
- **IDLE TAIL**, **HAND**, **STILLNESS** (the easel only, never the man).
- Board flip: SPIN, LABEL, MARKER (cap on, taps only), MOUTH, CLARITY.

**Voice block (board flip):** "female, General American accent, tone calm, warm and explanatory, medium-low pitch around 190 Hz, slightly husky, about 145 words per minute."

## Pitfalls already hit, as rules

- Never lock a body still while its hand has to travel: the arm stretches and loses mass. Lower the whole body to the row instead ("that fixes the limb issue", B358).
- A LAYOUT LOCK that names future content makes the model draw the whole board early. Reserve space without naming what goes in it (B358).
- Plan CTA space from CP0; there is no room to improvise it at the end (B358).
- Strict per-clip prompts with an exact end-frame inventory beat one universal prompt, which let extra marks appear (a circled number, a second doodle). Add named negatives per clip (B358).
- One beat per clip. Split a dense clip (V6 became V6 and V7, B358).
- The header is the script's hook word ("AMERICAN", "STAINLESS STEEL"), not the brand name of the product photo (B358).
- Name cards plainly: "Villain — Image Prompt 3", not codes (B358).
- Board flip: speech starts at about 1.2s, during the flip, never after it; the tap lands on the emphasised word; the marker is capped from frame one (B301).
- Board flip: the close-up on a single word went to post because Seedance would make it inconsistent (B301).

## Worked example

**B358 (whiteboard comparison, four villain versions).** A man writes "VILLAIN vs JAPANESE" on a flipchart in an industrial room, eight checkpoints and seven clips, with versions for four villain products. Image Prompt 3, verbatim from the board:

```
EXACT REFERENCE IMAGE OF the attached board — keep the man, easel, headers, divider, both taped product photos, the red dollar sign and the green cat face all identical; do not redesign, re-proportion, recolour or move anything already there. ONLY add: a single straight horizontal rule in black marker across the full width below the product row, then in the LEFT column in red marker capitals two lines — 1 LOOP on the first line, SAME WATER FOR DAYS on the second — and in the RIGHT column in green marker capitals two lines — 2 TANKS on the first line, FRESH WATER on the second. The man has leaned in and bent slightly to meet this mid-board row, his writing arm bent at a natural angle rather than reaching down straight, his back to the camera. Keep handwriting slightly uneven and clearly legible, neutrally white-balanced, no green or cyan cast. LAYOUT LOCK: add ONLY what this step names and NOTHING else — any other row, line, text, list, tick-box, checkmark, feature or CTA must be ABSENT, and every part of the sheet below the current content stays blank white paper. This board is NOT a checklist: no tick-boxes, no checkmarks, no bulleted feature list, no 'WHICH ONE WOULD YOU CHOOSE' box. The board is filled gradually over many later steps, so keep what you add compact and high — headers and rows small and tightly spaced near the top, the two product photos small (about one-sixth of the sheet height each) — and always leave a clear blank margin at the bottom of the sheet. Never enlarge, re-space, recentre or spread content to fill the page or reach the bottom edge. Realistic amateur phone photo look, slightly soft, no glossy render.
```

Today a current card would keep this wording and report its count. The open question is text: this format generates legible marker text, which prompter Section 5 caps at two or three labels spelled letter by letter. See the deep dive.

## How to adapt to another brand

Rewrite the rows from the brand's script, one claim pair per row, short enough to fit compact and high. Change the header word to the script's villain word and swap the villain photo. Keep CP0, the shared lower rows, the CTA and the locks unchanged, so the version-specific cards (headers, products row, and the clips V1 and V2) are the only ones bundled per version.

---

## Deep dive

### 1. The checkpoint chain

- **CP0 is the root** and the only checkpoint with no image wired in. It sets the board nearly full-frame ("the paper fills almost the entire frame ... so anything written on it would be large and clearly legible"), the writer as a narrow strip at the far left with the marker poised, and a LAYOUT PLAN that says only "filled gradually from the top downward". B358's CP0 passed first try ("Cpo works").
- **Each later CP** is "EXACT REFERENCE IMAGE OF the attached board" plus an inventory of everything already there, then "ONLY add" plus the exact new marks with colour, column and line order, then the writer's new posture and hand position, then the LAYOUT LOCK.
- **Posture ladder by row:** standing tall (headers), standing with arm bent (products), leaning in (row 2), slight crouch (row 3), clear crouch (row 4), near squat (CTA).
- **Sizing the plan:** headers and rows small and tightly spaced near the top, product photos about one-sixth of the sheet height, a blank margin always left at the bottom.

### 2. The clip prompt

Each clip runs from its start CP to its end CP and carries, in order: what the start and end show, TIMED ACTION on the voiceover marks, the named "DO NOT add" list, RAMP, WRITING, MATCH, POSTURE, FRAMING, HAND, STILLNESS, the light line and "No audio". Video Prompt 3, verbatim from the board:

```
Animate from the start frame (products row) to the end frame (row 2 added). Keep everything already on the board and the room identical; he adds ONLY what the end frame shows, on these marks. TIMED ACTION (clip = 13s): at ~0s he draws a single horizontal rule across the full width under the products row in one quick stroke, then immediately, in the LEFT column in red capitals, writes two lines — 1 LOOP, then directly below it SAME WATER FOR DAYS — all finished by 3.14s; 3.14–7s is SPACE; 7–11s, in the RIGHT column in green capitals, he writes two lines — 2 TANKS, then directly below it FRESH WATER; 11–13s is SPACE. DO NOT add anything else: no circles, no cat, no symbols, no further text or doodles. RAMP LOCK: the whole clip is ONE uniform time-lapse — a real human writing pace evenly sped up in post, the SAME speed first frame to last, never fast-then-slow-then-fast, never superhuman. He does NOT write continuously to fill the time; he writes each column in a quick burst on its mark, and every SPACE is him leaning off to the side and stepping back so the whole board and both columns are fully visible, glancing over what he wrote — the viewer's reading time — at that same sped-up rate, adding nothing. WRITING LOCK: each mark appears only under the moving marker tip, in writing order — left to right, letter after letter, each line finished before the one below it; nothing appears before the tip reaches it, no letter out of order, nothing pops or fades in, no jumping across the board mid-word. MATCH LOCK: the finished board equals the end frame exactly — if a mark is not on the end frame, he does not make it. POSTURE: he leans in and bends slightly to meet this mid-board row, arm naturally bent, never a straight downward reach. FRAMING: man at the far left edge, back to camera; on the LEFT red column only his shoulder and arm are in frame; reaching the RIGHT green column he leans and rotates across so more of his back and torso enter frame; he settles into the end-frame pose; the camera never moves. HAND LOCK: natural three-finger grip, never fanned, fused or over five fingers. STILLNESS LOCK: the easel and everything already on the start frame stay still; only the man moves. Even left daylight, neutrally white-balanced, no colour cast. Final frame matches the end frame exactly. Realistic amateur phone-video look, slightly soft. No audio.
```

Today a current card would put this in the Seedance template order (Section 13) and count it. **Open point for the main file:** B358 found that `@Image1` and `@Image2` tokens did not bind when the frames came through the start and end slots, so it named "the start frame" and "the end frame" in words. Prompter Section 7 says the wired start still is `@Image1`. Which rule wins for start-plus-end clips is unresolved; flag it to the editor rather than pick silently.

### 3. Timing to the voiceover

The editor marks the audio (B358 used an annotated waveform screenshot; a phrase-level transcript was judged enough). Each column is written in one burst that finishes on its mark, and the gaps between marks are SPACE, where the writer leans off and the board is readable. The writing finishes about 1 to 2 seconds before the clip ends, and the IDLE TAIL keeps him alive (a weight shift, a breath, a glance) without adding marks.

### 4. Versions

Shared, brand-free cards (CP0, the lower rows, the CTA, clips V3 to V7) are written once. The version-specific cards (CP1 headers, CP2 products, V1 and V2) are bundled per version. In B358, Video 1 swapped the header word and Video 2 swapped the fountain name in "a printed photo of the ... fountain".

### 5. Generated text: the open conflict

This format's content is the writing, so B358 rendered dozens of legible words, and B301's LABEL LOCK listed every word on the board. Prompter Section 5 says no text is generated, with a cap of two or three labels. The main file should decide whether whiteboard formats are a named exception. Until then, keep every word inside the board, spell it exactly, and pin LAYOUT, MATCH and WRITING locks.

### 6. Board-flip hook (B301), verbatim

```
GLOBAL STYLE: Photoreal iPhone footage, natural light. Vertical 9:16.
FULL-BLEED LOCK: the scene fills the frame edge to edge as in @Image1 — no border, no ragged edge.

SCENE: A woman swivels an easel to reveal a whiteboard hook, says the line and taps its red words with a marker.

CHARACTERS: Exactly the woman in @Image2 (face and hair only), in the sage-green tee, cream cardigan and dark jeans of @Image1, white sneakers. One woman.

LOCATION: Exactly the room and pale pine easel in @Image1 — do not redesign or redraw any part of it. Not its framing.

FIRST FRAME AND BLOCKING: No first frame attached. Full body. She stands at left, chest turned 30° toward the easel, head to the lens. At right the easel shows its black chalkboard side to camera, white board turned away. Left hand on its top edge, right hand holding a capped red marker near its lower left side.

SHOT: Locked off at chest height. No camera movement, no zoom, no pan.

ACTION: One primary action, the flip. 0.0–1.2s she holds still, lips closed, eyes on lens. 1.2–2.8s she swings the easel round with her left hand until the white board faces the lens, stepping to its left edge, left hand ending on its top-left corner, marker low in her right. She says the line from 1.2s, as the flip starts. From 5.7s she taps the marker tip on KIDNEY then DISEASE as she says them, then lowers it.

SPIN LOCK: one brisk swivel, about 1.5s, no whip-spin. If in doubt, err slower.
LABEL LOCK: the board shows exactly "WHY", "1 IN 3", "CATS GET" in black, "KIDNEY", "DISEASE" in red, then three red dots, as in @Image1, every word fully inside the board. Nothing else written.
MARKER LOCK: cap on throughout; the marker only taps, never uncaps, writes or leaves ink.
MOUTH LOCK: lips closed and still until 1.2s and after the line. CLARITY LOCK: every word crisp; err clearer, not faster.
HAND LOCK: left-hand fingers together and curved, no fanning.
STILLNESS LOCK: only the easel turns. SUBJECT-COUNT LOCK: one woman. Nothing enters frame.
GEOMETRY HOLD LOCK: room and easel keep the proportions of @Image1.

LIGHTING: Unchanging, as @Image1.
AUDIO: Voice: female, General American accent, tone calm, warm and explanatory, medium-low pitch around 190 Hz, slightly husky, about 145 words per minute. Language: English. Dialogue, exact: "Why do one in three cats over ten end up with kidney disease?" No music.

NEGATIVE: watermark, camera move, zoom, garbled or extra letters, uncapped marker, ink marks, 3D render.
```

Today a current card would first build a start still (her pose with the easel's back to camera), wire it as `@Image1`, and drop the second reference. The board's own note named the opening as the likeliest miss without one. The board text itself came from an image edit that copied one board's writing onto another still. Lip-sync can slip while the easel moves; the fallback is the flip silent and the talking part separately, overlapped in the edit.
