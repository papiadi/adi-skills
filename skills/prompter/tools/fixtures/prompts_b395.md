# B395v2 — Mogobaba teardown · prompts

Test rerun of B395 under the board guide. Hooks are h*, body is b*.

## Elements

- `@b395v2-aroll-woman-fountain`: a-roll still: woman in her kitchen holding the cat fountain (start still for h2, h3, b2; identity for b1, b3)
- `@b395v2-pump-housing-biofilm`: white pump housing with pink biofilm
- `@b395v2-pump-impeller-held`: pump impeller with biofilm, held in hand
- `@b395v2-sink-pour-sponge`: sink with pour and sponge (sink/counter look)
- `@b395v2-filter-pink-stained`: used fountain filter, pink stained (b4)
- `@b395v2-jars-dirty-vs-clean`: two jars, dirty vs clean water (b6)
- `@b395v2-reservoir-pink-topdown`: reservoir with pink water and pump, top-down (b7 base)
- `@b395v2-toilet-rust-ring`: toilet bowl with a rust ring (b8 start still)

## h2 — pump manual / pulls pump out · video · a-roll · 8s
**Start still:** `@b395v2-aroll-woman-fountain` (place its image as the start still, wired into start_image)
**Video prompt** (1750 chars)
```
GLOBAL STYLE: Photoreal iPhone a-roll footage, natural kitchen daylight, slightly soft amateur phone look. Vertical 9:16.
FULL-BLEED LOCK: the scene fills the frame edge to edge as in @Image1 — no border.
SCENE: a woman in her kitchen talks to camera holding a cat fountain, then takes its lid off and lifts a white pump out.
CHARACTERS: exactly the one woman in @Image1. No one else.
LOCATION: exactly the kitchen in @Image1 — do not redesign or redraw it.
FIRST FRAME AND BLOCKING: As attached.
SHOT: tripod, locked off as in the first frame. No camera movement, no zoom, no pan.
ACTION: timed phases — 0.0-4.5s she talks to camera holding the fountain in one hand, lips moving on the line; 4.5-8.0s on "Then I did" she lifts the lid off and draws a white pump up out of the fountain toward camera, lips closed during the action. The pump — white housing, spiral impeller, pink biofilm, a black filter; unbranded (blank LABEL LOCK).
DIALOGUE, exact (the woman, lip-synced): "My cat's fountain manual said don't take the pump apart. So I didn't. Then I did."
VOICE (assumed): warm natural American woman 38-55, mid-low conversational pitch, a touch tired, like talking to a friend.
CLARITY LOCK: every word crisply articulated, nothing slurred; if in doubt, clearer not faster.
HAND LOCK: fingers curl naturally around the fountain and lid, not fanned.
SPEED LOCK: real-time, 1x, no slow motion, no speed ramp.
SUBJECT-COUNT LOCK: one woman only; no cat, no second person.
LIGHTING: unchanging natural kitchen daylight.
AUDIO: her voice saying the line, quiet kitchen room tone, a soft click as the lid comes off. No other voice.
NEGATIVE: slow motion, speed ramp, inconsistent style, watermark, text, 3D render, a second person, a cat, brand logos.
```

## h3 — "Then I opened the pump" · video · a-roll · 7s
**Start still:** `@b395v2-aroll-woman-fountain` (place its image as the start still, wired into start_image)
**Video prompt** (1625 chars)
```
GLOBAL STYLE: Photoreal iPhone a-roll footage, natural kitchen daylight, slightly soft amateur phone look. Vertical 9:16.
FULL-BLEED LOCK: the scene fills the frame edge to edge as in @Image1 — no border.
SCENE: a woman in her kitchen talks to camera holding the cat fountain, then opens its lid.
CHARACTERS: exactly the one woman in @Image1. No one else.
LOCATION: exactly the kitchen in @Image1 — do not redesign or redraw it.
FIRST FRAME AND BLOCKING: As attached.
SHOT: tripod, locked off as in the first frame. No camera movement, no zoom, no pan.
ACTION: timed phases — 0.0-4.5s she talks to camera holding the fountain, lips moving naturally on the line; 4.5-7.0s on "Then I opened the pump" she lifts the lid off the fountain she is holding, lips closed during the action.
DIALOGUE, exact (the woman, lip-synced): "I scrubbed mine every Sunday for two years. Then I opened the pump."
VOICE (assumed): warm natural American woman 38-55, mid-low conversational pitch, a touch tired, talking to a friend across her kitchen, not an announcer.
CLARITY LOCK: every word crisply articulated, nothing slurred; if in doubt, clearer not faster.
HAND LOCK: fingers curl naturally around the fountain and lid, not fanned or splayed.
SPEED LOCK: real-time, 1x, no slow motion, no speed ramp.
SUBJECT-COUNT LOCK: one woman only; no cat, no second person.
LIGHTING: unchanging natural kitchen daylight.
AUDIO: her voice saying the line, quiet kitchen room tone, a soft click as the lid comes off. No other voice.
NEGATIVE: slow motion, speed ramp, inconsistent style, watermark, text, 3D render, a second person, a cat, brand logos.
```

## b1 — POV washing the lid · image
**Image prompt** (1290 chars)
```
EXACT REFERENCE IMAGE OF a kitchen-sink POV. Vertical 9:16 photo, UGC phone-look.
An over-the-shoulder POV from BEHIND a woman standing at her kitchen sink, rinsing a round fountain lid under the tap. Use @b395v2-aroll-woman-fountain for her identity (hair, build, white blouse) seen from behind — not her face, not the fountain she held there.
On the counter beside the sink: a cleaning kit — a bottle of vinegar, two small scrub brushes, a few cotton buds — and the white fountain pump (@b395v2-pump-impeller-held + @b395v2-pump-housing-biofilm: white housing, spiral impeller, pink biofilm, black filter; unbranded, blank LABEL LOCK). The stainless sink and counter texture match the pump refs' sink.
She holds the round fountain lid in both hands over the sink, mid-rinse under running water.
CHOICE LOCK: settled over the sink, lid in hand — not mid-stride.
HAND LOCK: fingers curled around the lid, not fanned.
SUBJECT-COUNT LOCK: one woman only, from behind; no cat, no second person.
LIGHTING: natural kitchen daylight, directional, about one stop of falloff.
Shot on iPhone 15 Pro, natural phone look, slightly soft, realistic amateur footage, no smoothing, no filter, no glossy render; slightly off-level framing, faint sensor noise in shadows; neutrally white-balanced — no tint.
```

## b1 — POV washing the lid · video · b-roll
**Start still:** the approved b1 image
**Video prompt** (1437 chars)
```
GLOBAL STYLE: Photoreal handheld iPhone POV footage, natural kitchen daylight, slightly soft amateur phone look. Vertical 9:16.
FULL-BLEED LOCK: the scene fills the frame edge to edge as in @Image1 — no border.
SCENE: an over-the-shoulder POV behind a woman at her kitchen sink, rinsing a fountain lid under the tap, a cleaning kit on the counter.
CHARACTERS: exactly the one woman in @Image1, seen from behind. No one else.
LOCATION: exactly the sink scene in @Image1 — do not redesign or redraw it.
FIRST FRAME AND BLOCKING: As attached.
SHOT: handheld POV from behind her, a slow steady drift and fine tremor, no big move. No zoom, no pan.
ACTION: 0.0-6.0s she scrubs and rinses the fountain lid under running tap water with a small brush, turning it in her hands; the pink pump and cleaning kit sit on the counter beside the sink, still.
SPEED LOCK: real-time, 1x, no slow motion, no speed ramp.
STILLNESS LOCK: the counter, cleaning kit and pink pump stay put; only her hands, the lid and the running water move.
HAND LOCK: fingers curl naturally around the lid and brush, not fanned or splayed.
SUBJECT-COUNT LOCK: one woman only; no cat, no second person.
LABEL LOCK: the pump and lid unbranded — no text or logos.
LIGHTING: unchanging natural kitchen daylight.
AUDIO: Silent.
NEGATIVE: slow motion, speed ramp, inconsistent style, watermark, text, 3D render, a cat, a second person, brand logos, her face turning fully to camera.
```

## b2 — "It wasn't. The pump sits in the water…" · video · a-roll
**Start still:** `@b395v2-aroll-woman-fountain` (place its image as the start still, wired into start_image)
**Video prompt** (1583 chars)
```
GLOBAL STYLE: Photoreal iPhone a-roll footage, natural kitchen daylight, slightly soft amateur phone look. Vertical 9:16.
FULL-BLEED LOCK: the scene fills the frame edge to edge as in @Image1 — no border.
SCENE: a woman in her kitchen opens the cat fountain's lid while telling the camera what she found.
CHARACTERS: exactly the one woman in @Image1. No one else.
LOCATION: exactly the kitchen in @Image1 — do not redesign or redraw it.
FIRST FRAME AND BLOCKING: As attached.
SHOT: tripod, locked off as in the first frame. No camera movement, no zoom, no pan.
ACTION: timed phases — 0.0-2.0s on "The pump.." she lifts the lid off the fountain, lips moving; 2.0-6.0s she holds the opened fountain toward camera and finishes the line, lips moving naturally.
DIALOGUE, exact (the woman, lip-synced): "It wasn't. The pump sits in the water she drinks."
VOICE (assumed): warm natural American woman 38-55, mid-low conversational pitch, a touch tired, talking to a friend across her kitchen, not an announcer.
CLARITY LOCK: every word crisply articulated, nothing slurred; if in doubt, clearer not faster.
HAND LOCK: fingers curl naturally around the fountain and lid, not fanned or splayed.
SPEED LOCK: real-time, 1x, no slow motion, no speed ramp.
SUBJECT-COUNT LOCK: one woman only; no cat, no second person.
LIGHTING: unchanging natural kitchen daylight.
AUDIO: her voice saying the line, quiet kitchen room tone, a soft click as the lid comes off. No other voice.
NEGATIVE: slow motion, speed ramp, inconsistent style, watermark, text, 3D render, a second person, a cat, brand logos.
```

## b3 — POV scrubbing the tank · image
**Image prompt** (1190 chars)
```
EXACT REFERENCE IMAGE OF a kitchen-sink POV. Vertical 9:16 photo, UGC phone-look.
An over-the-shoulder POV from BEHIND a woman at her kitchen sink, scrubbing the inside of a fountain tank with a sponge. Use @b395v2-aroll-woman-fountain for her identity (hair, build, white blouse) seen from behind — not her face. Sink and counter match @b395v2-sink-pour-sponge (use it for the sink/counter look only, not its camera).
She holds the open fountain tank in one hand and works a sponge around its inner wall with the other; a faint pink film on the inside wall. The tank is unbranded (blank LABEL LOCK).
CHOICE LOCK: settled over the sink, tank and sponge in hand — not mid-stride.
HAND LOCK: fingers curled around the sponge and tank, not fanned.
SUBJECT-COUNT LOCK: one woman only, from behind; no cat, no second person.
Gross-out: the pink film is a thin stain on the inner wall, not sludge.
LIGHTING: natural kitchen daylight, directional, about one stop of falloff.
Shot on iPhone 15 Pro, natural phone look, slightly soft, realistic amateur footage, no smoothing, no filter, no glossy render; slightly off-level framing, faint sensor noise in shadows; neutrally white-balanced — no tint.
```

## b3 — POV scrubbing the tank · video · b-roll
**Start still:** the approved b3 image
**Video prompt** (1397 chars)
```
GLOBAL STYLE: Photoreal handheld iPhone POV footage, natural kitchen daylight, slightly soft amateur phone look. Vertical 9:16.
FULL-BLEED LOCK: the scene fills the frame edge to edge as in @Image1 — no border.
SCENE: an over-the-shoulder POV behind a woman at her kitchen sink, scrubbing the inside of the fountain tank with a sponge.
CHARACTERS: exactly the one woman in @Image1, seen from behind. No one else.
LOCATION: exactly the sink scene in @Image1 — do not redesign or redraw it.
FIRST FRAME AND BLOCKING: As attached.
SHOT: handheld POV from behind her, a slow steady drift and fine tremor. No zoom, no pan.
ACTION: 0.0-6.0s she works a sponge around the inside wall of the fountain tank in steady circular strokes under the tap, water running; a faint pink film smears and thins where she scrubs.
SPEED LOCK: real-time, 1x, no slow motion, no speed ramp.
STILLNESS LOCK: the counter and background stay put; only her hands, the sponge, the tank and the running water move.
HAND LOCK: fingers curl naturally around the sponge and tank, not fanned or splayed.
SUBJECT-COUNT LOCK: one woman only; no cat, no second person.
LABEL LOCK: the tank unbranded — no text or logos.
LIGHTING: unchanging natural kitchen daylight.
AUDIO: Silent.
NEGATIVE: slow motion, speed ramp, inconsistent style, watermark, text, 3D render, a cat, a second person, brand logos, her face turning fully to camera.
```

## b4 — pulls the dirty filter
**Status:** PENDING. send the screenshot (register it as e.g. @b395v2-b4-lid-off-start) and I'll write the full clip — she pulls the pink-stained filter out of the open tank while saying the line.

## b5 — POV pump into bin · image
**Image prompt** (931 chars)
```
EXACT REFERENCE IMAGE OF a first-person kitchen POV. Vertical 9:16 photo, UGC phone-look.
A first-person POV in a kitchen: one hand holds the white fountain pump up near the lens, an open kitchen bin visible below/beside. The pump matches @b395v2-pump-impeller-held + @b395v2-pump-housing-biofilm: white housing, spiral impeller, a black filter — only SLIGHTLY pink and slightly wet this time (not heavily slimed); unbranded (blank LABEL LOCK).
CHOICE LOCK: the hand holds the pump up, settled — not mid-throw.
HAND LOCK: fingers curled around the pump, not fanned.
SUBJECT-COUNT LOCK: one POV hand only; no person in frame, no cat.
LIGHTING: natural kitchen daylight, directional, about one stop of falloff.
Shot on iPhone 15 Pro, natural phone look, slightly soft, realistic amateur footage, no smoothing, no filter, no glossy render; slightly off-level framing, faint sensor noise in shadows; neutrally white-balanced — no tint.
```

## b5 — POV pump into bin · video · b-roll
**Start still:** the approved b5 image
**Video prompt** (1388 chars)
```
GLOBAL STYLE: Photoreal handheld iPhone POV footage, natural kitchen daylight, slightly soft amateur phone look. Vertical 9:16.
FULL-BLEED LOCK: the scene fills the frame edge to edge as in @Image1 — no border.
SCENE: a first-person POV in a kitchen, one hand holding the white fountain pump, then dropping it into a bin.
CHARACTERS: none visible except the POV hand. No people in frame, no animals.
LOCATION: exactly the kitchen in @Image1 — do not redesign or redraw it.
FIRST FRAME AND BLOCKING: As attached.
SHOT: first-person handheld POV, a slow steady drift and fine tremor. No zoom, no pan.
ACTION: timed phases — 0.0-3.0s the hand holds up the white pump (white housing, spiral impeller, only slightly pink and slightly wet this time, a black filter), turning it once; 3.0-6.0s the hand moves over an open bin and drops the pump in, it falls out of frame.
SPEED LOCK: real-time, 1x, no slow motion, no speed ramp.
STILLNESS LOCK: the kitchen stays put; only the POV hand and the pump move.
HAND LOCK: fingers curl naturally around the pump, not fanned or splayed.
SUBJECT-COUNT LOCK: one POV hand only; no second person, no cat.
LABEL LOCK: the pump unbranded — no text or logos.
LIGHTING: unchanging natural kitchen daylight.
AUDIO: Silent.
NEGATIVE: slow motion, speed ramp, inconsistent style, watermark, text, 3D render, a cat, a second person, heavy pink slime, brand logos.
```

## b6 — two tanks poured into jars
**Status:** PENDING. (1) register the pouring + tank-comparison refs, or tell me to describe them; (2) confirm whether the real AquaOne unit appears (it's ONE moulded vessel with an internal seam, not two separate tanks — I'll build any real-unit shot from @purestream-aquaone-*). Then I'll write the image + 6s clip.

## b7 — reservoir pink → Mogobaba stainless · image
**Image prompt** (588 chars)
```
EDIT built from @b395v2-reservoir-pink-topdown — keep the entire scene identical: the same top-down framing, the same pink-stained fluid, the same white pump with the black filter on the TOP-RIGHT of frame, the same composition and lighting. Change ONLY the tank/reservoir material: make it a brushed stainless-steel tank (the Mogobaba stainless look) — matte brushed metal walls in place of the current material — unbranded, no text or logos (blank LABEL LOCK). Keep the pink fluid, the white pump and the black filter in their exact positions. Vertical 9:16, photoreal, NOT a 3D render.
```

## b7 — reservoir push-in · video · b-roll
**Start still:** the approved b7 image
**Video prompt** (1648 chars)
```
GLOBAL STYLE: Photoreal handheld iPhone POV footage, slightly soft, realistic amateur phone look. Vertical 9:16.
FULL-BLEED LOCK: the scene fills the frame edge to edge as in @Image1 — no border.
SCENE: a top-down phone POV over a stainless tank of pink-stained fountain water, the white pump with its black filter at the top-right of frame; the phone leans in closer.
CHARACTERS: none — no people, no animals.
LOCATION: exactly the scene in @Image1 — do not redesign, re-proportion or redraw the stainless tank, pink fluid, white pump or black filter.
FIRST FRAME AND BLOCKING: As attached.
SHOT: handheld POV — a natural handheld camera shake and jitter, plus one slow move NEARER (a gentle push-in toward the pink water and the pump). No pan, no tilt beyond the handheld drift.
ACTION: 0.0–6.0s the handheld phone drifts and shakes naturally while pushing slowly closer to the pink fluid and the white-pump-and-black-filter; the pink water surface shimmers faintly. Nothing else moves.
SPEED LOCK: real-time, 1x speed, natural handheld motion — no slow motion, no speed ramp.
STILLNESS LOCK: the tank, pump and filter stay fixed — only the handheld camera moves and the fluid faintly shimmers.
WATER LOCK: the pink fluid is nearly still — a faint surface shimmer only, no flow, swirl or splashing.
SUBJECT-COUNT LOCK: no people or animals enter frame.
LABEL LOCK: unbranded — no text, logos or graphics.
LIGHTING: unchanging.
AUDIO: Silent.
NEGATIVE: slow motion, speed ramp, smooth gimbal move, inconsistent style, oversaturated, watermark, text, 3D render, a person or animal entering, the pump moving, water flowing or splashing, brand logos.
```

## b8 — toilet-bowl rust-ring focus hunt · video · b-roll
**Start still:** `@b395v2-toilet-rust-ring` (place its image as the start still, wired into start_image)
**Video prompt** (1478 chars)
```
GLOBAL STYLE: Photoreal handheld iPhone POV footage, slightly soft, realistic amateur phone look. Vertical 9:16.
FULL-BLEED LOCK: the scene fills the frame edge to edge as in @Image1 — no border.
SCENE: a phone POV peering down at a grimy, rust-ringed basin, the phone trying to focus on the dirt.
CHARACTERS: none — no people, no animals.
LOCATION: exactly the scene in @Image1 — do not redesign, re-proportion or redraw the basin or the rust-and-grime ring.
FIRST FRAME AND BLOCKING: As attached.
SHOT: handheld POV with natural camera shake; the phone leans in NEARER (zooms closer) on the rust ring while the autofocus hunts — the image goes soft and blurry then snaps sharp once or twice, the way a phone does focusing up close.
ACTION: 0.0–6.0s the handheld phone jitters and leans toward the rust and grime ring, zooming closer; focus pulses from blurry to sharp a couple of times before settling on the dirt. Nothing in the scene itself moves.
SPEED LOCK: real-time, 1x speed, natural handheld motion — no slow motion, no speed ramp.
STILLNESS LOCK: the basin and the rust ring stay fixed — only the handheld camera, the zoom and the focus change.
SUBJECT-COUNT LOCK: no people or animals enter frame.
LABEL LOCK: unbranded — no text, logos or graphics.
LIGHTING: unchanging.
AUDIO: Silent.
NEGATIVE: slow motion, speed ramp, smooth gimbal move, inconsistent style, oversaturated, watermark, text, 3D render, a person or animal entering, the basin changing, clean water.
```
