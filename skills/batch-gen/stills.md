# Stage 2 · Stills

**Done when** every clip of every line has a still the editor approved. A good still shows what its line says, matches its references from any angle, and looks different from the frames beside it.

When the look is new, try a few frames before the whole round. `generate_image_batch` takes up to 12 per call.

## What makes a frame go wrong
- **Neighbours that look alike.** Give each frame its own place and its own named camera (low floor, over the shoulder, top-down, through a foreground object…). One room reference on most prompts pins them all to one view, so use a reference per place.
- **Extra things.** A prop sheet brings all its props along: say "the only fountain in the frame is …". Name the full cast: "the only cat is …", "no person anywhere".
- **A product in the wrong shape.** Tag its Element and spell its shape out, in words that don't contradict the Element. Fix it with a fresh draw from the Element or with pasted pixels, not with another edit.
- **A filter drawn as a car filter.** Tag the shared `cat-fountain-filter-round` Element (a flat round felt pad, a cross dividing it, a hole in the middle) and say "NOT a car or machine filter: no pleats, no cylinder, no plastic frame".
- **A board or sign whose writing moves.** Make its first shot, then each later one as an edit of the one before.
- **An old ad's look leaking into the new one.** Describe the old frame in words and never attach it.
- **Edits piling up.** After two edits in a row, draw it fresh: small faults such as eyes add up.

## Look at every result before you add it
Beside its source and its references, product cropped at full size, part by part. Drop the plain misses and give the checker the rest with `--ref` for each reference.
- Check it against its line, not only against the note: steps over time (Day 1 to Day 3) visibly differ, the face carries the line's mood, the body is possible (count arms and hands, nothing passes behind something flat on a wall).
- After a blanket edit ("make every AquaOne simpler"), what the line says still happens.

## When the editor sends one back
Change only what the note names: a GPT Image 2.6 edit with the picked image's `job` in `medias` (role `image_references`), or a fresh prompt when the note asks for a new composition. Add it as a new version with `change` saying what changed, `status: "review"`, and `pick` on it.

## The cards
- **One document in `cards` per clip, and the page puts the clips of one line in one card.** The line's first clip is `2_1`, the next ones `2_1_2`, `2_1_3`. Each has `line_id` (the line's document, `2_1`), `clip` (1, 2, 3 …) and `at` (the seconds into the line where it starts, as `lines.py page` or `lines.py split` prints it; the first has none). `label` is "2.1", or "2.1 clip 2".
- **Two still models** go in the same document, as two versions with their `model`, so a line never shows more clips than it has.
- A picture that belongs to no line (the end card) has no `line_id` and gets its own card.
- Fields: `order`, `status: "review"`, `needs_clip: true` on every shot that will get a clip, `line` and `idea` (the page's search reads both), `adi_notes` (the editor's own words, shown behind "Show my notes"), `video_settings {model or models, mode, duration, resolution, aspect, audio}`, `versions: [{model, change, takes: [{img: "/_blob/…", job}]}]`.
- All the images of one request that passed go in one version's `takes`. The choice comes back as `pick` (version) and `pick_take` (image).
- A shot waiting for a reference: `status: "waiting_ref"`, no versions. A card only there to be seen (the look, the editor's own pictures): `info: true`, and check skips it.
