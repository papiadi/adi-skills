# Format: podcast

## What it is and when to use it

An expert (a vet, a doctor) tells a story into a studio microphone as if on a well-known podcast, and an off-camera host reacts now and then ("Mhm.", "Yeah."). The look is polished: a cinema camera, a crisp face, a dark background. It is not phone UGC. Use it for an authority-led story script (a patient story, a field trip, "the one rule"), with b-roll inserts cut over the talking head where the story moves elsewhere. The only batch so far, B244, has the host off camera. A set with both people on camera has no batch yet; for that, follow the multi-person rules in prompter Section 7.

## Structure and beats

1. **Hooks**: each hook line as one or two short talking clips (split at a natural comma).
2. **Body**: the expert's script split into 4s, 6s or 8s clips, mostly 8s, numbered `V# - first five words`.
3. **Host reactions**: one word placed in the last ~2s of the clip that ends a line, with silence either side, so the editor can trim it.
4. **Inserts (b-roll)**: image-to-video clips of the story's places and objects, cut over the talking head.

## Cast and references to build first

- **Two start frames of the expert** in the studio, different only in the hands (B244: `one hand.png` and `two hand.png`). Lines that continue each other stay on one frame; frames switch only at line boundaries.
- **Order clips by start frame** (all one-hand lines, then all two-hand lines), keeping the script numbering, so the editor doesn't swap references every clip.
- **Inserts** are built from the editor's stills; video prompts are matched to what each still actually shows (hands, camera direction, light).

## Model routing

- Talking clips in B244: VEO 3.1 (the editor asked for it), 4s, 6s or 8s, from the start frame, with its own SHOT / SUBJECT / SCENE / ACTION / LIGHTING / AUDIO / STYLE template. The current default for a-roll is Seedance in `omni_reference` mode with audio on; use VEO only when the brief asks.
- Inserts: silent image-to-video. B244 used Seedance by default with a per-card Kling switch, 5 to 8s.

## Locks this format needs most

- **Polished look** in STYLE: "Polished high-end podcast footage, cinema camera: crisp face, zero grain, zero sensor noise, natural colour." Always pair it with "Real skin texture with visible pores — not smoothed, not airbrushed, not a glossy CGI render", because no noise alone gives plastic skin.
- **Locked tripod**, no camera movement, no zoom, no cuts.
- **MOUTH**: her lips are closed and still while the host speaks.
- **HAND**: fingers softly curved as in the start frame; no splayed palm, no pointing at camera.
- **CLARITY** inside the voice block, **GEOMETRY HOLD**, a **TIMING** block for the host gap, and "Only one person visible".

**Voice block pattern:** measure the reference voice, then tune it to the editor's notes. B244's block in the clips: "Warm, mid-low voice, lower than a typical bright female VO, dry, close-mic. She talks quite quickly, about 185 wpm, no pauses, hesitation or filler — yet every word is crisply articulated and easy to follow, nothing slurred or swallowed; if in doubt, clearer rather than faster." Only the tone words change per clip ("dry, conclusive", "quiet, flat, blunt").

## Pitfalls already hit, as rules

- Raw-audio pauses are not part of the voice; drop them from the measured description (B244).
- Confident speed never costs clarity: the speed comes with a CLARITY LOCK (B244).
- A reusable template keeps every specific (gender, age, top, mic side, background items) in a bracket slot; only locks and style are fixed (B244: "it should be a template only").
- Describe the polished look in words and never name real shows, which pulls in their sets and hosts (B244).
- The host reaction never sits over, or right next to, the expert's line (B244).
- If a clip comes out too fast, split it, and confirm which line by its words before splitting (B244 V33).
- Inserts follow the story logic and the line's setting: a "takes years off" beat is healthy to sick, never young to old; a hook set in Japan is shot in Japan (B244).

## Worked example

**B244 (vet podcast, Japan story).** A vet tells a story of two cats to an off-camera host: 11 hook clips and 36 body clips on VEO, plus a b-roll board of her visit and a hooks b-roll board. Clip V4, verbatim from the board:

```
No subtitles. No captions. No on-screen text. No music.

SHOT — Exactly the framing of @Image1. Locked-off tripod: no camera movement, no zoom, no cuts.

SUBJECT — Exactly the woman in @Image1 — same face, hair, glasses, cardigan and scrubs. Expression: a brief tightening of the mouth, eyes steady. Talking to the host off camera right. Well-rested, healthy face.

SCENE — Exactly the studio in @Image1: the black backdrop, the desk and the microphone on its arm, all unchanged.

ACTION — Her right hand starts raised in front of her exactly as in @Image1 and keeps moving in small, relaxed gestures on key words, never fully dropping out of frame; her left arm stays down out of shot. Natural conversational body language, expressions following the line, natural blinking. Her lips stay closed and still while the host speaks.
HAND LOCK — Fingers stay softly curved and relaxed as in @Image1. No flat splayed palm, no fanned starfish hand, no pointing at the camera, no extra fingers.

LIGHTING — Exactly as in @Image1, unchanging. Neutral white balance, no tint.

AUDIO — Voice: female, American accent, tone quiet, flat, blunt. Warm, mid-low voice, lower than a typical bright female VO, dry, close-mic. She talks quite quickly, about 185 wpm, no pauses, hesitation or filler — yet every word is crisply articulated and easy to follow, nothing slurred or swallowed; if in doubt, clearer rather than faster. Completely sure of herself, like an expert who has explained this a hundred times, landing firmly on the key word. Not an announcer, not breathless, not breathy, no vocal fry. Language: English.
Dialogue, exact: "and Peanut still died of kidney failure at twelve."
Host (off camera, only in the gap): a man, relaxed low quiet voice, saying only "Mm."
TIMING — 0–0.2s: from the first-frame pose she begins. 0.2–3.5s: she speaks the line. 3.5–4.5s: lips closed, silence. 4.5–5.3s: the off-camera host says "Mm." once, quietly. 5.3–6s: silence, she listens with a small nod, hands settling. Never over or right next to her line.
Background: silent treated studio. No music, no other voices.

GEOMETRY HOLD LOCK — Do not redesign, re-proportion or redraw anything in @Image1.

STYLE — Polished high-end podcast footage, cinema camera: crisp face, zero grain, zero sensor noise, natural colour. Real skin texture with visible pores — not smoothed, not airbrushed, not a glossy CGI render. Only one person visible.
```

Today a current card would default to Seedance `omni_reference` (VEO only if the brief asks) and rewrite this into the Section 13 template order (GLOBAL STYLE, FULL-BLEED, SCENE ... NEGATIVE), keeping the voice block, TIMING and the polished STYLE line. It would also report the character count.

## How to adapt to another brand

Cast the brand's expert from a reference or a written description, with a top and a set that fit the authority (scrubs under a cardigan for a vet). Measure or describe one voice and paste it into every clip, changing only the tone words. Map each story location in the script to an insert. Keep the host's identity assumed and stated at the top, and keep reactions to single words in the last two seconds.
