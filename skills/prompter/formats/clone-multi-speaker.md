# Format: clone multi-speaker ("Who's Better?")

## What it is and when to use it

One actor is "duplicated" into two or three personas who stand side by side in one locked shot. Each persona is one product: the villain products and the product. In the hook each clone says one intro line in turn, then all of them say the last line together. The body is solo a-rolls, where one clone talks to camera alone. Use it for a comparison where every option gets a voice ("I'm a regular bowl / I'm an American fountain / I'm the product"). It is structurally a skit, but the performance is sincere and grounded, never comedy (B331: "its not a funny video even if i said skit ... its an organic tiktok video").

## Structure and beats

1. **Hook (three-shot).** One continuous tripod shot with no cuts. Intro lines run back to back, each clone starting the instant the last one finishes. Then all clones turn to the lens and say the last line in unison. Several hooks share the intros and differ only in the unison line.
2. **Body (solos).** Each persona speaks its part of the script alone, in its own solo frame. Gestures and object actions land on named words.
3. **CTA (optional).** Back to the wide, with the product persona answering the others (B337).
4. **STITCH (only on the code).** One persona's routine told across several stills with hard cuts and one continuous line (B380 V51).

## Cast and references to build first

- **The control image** is the approved hook wide. Every other still is generated off it, so wardrobe, hair, props and their sizes carry over. Never patch separately generated stills to "match" each other.
- **Hook 2 and 3 wides** are edits of the control image (stance, camera height, or what is held), never fresh generations.
- **Two stills per persona:** a base solo and a tilt (camera slightly higher, pitched down a few degrees, same spot). Push-ins are done in the edit. Lifting, flipping and handling happen in the video, not in extra stills.
- **Special action stills** (holding a part, gloves and a sponge) only when the line truly needs a different opening frame, and built off the approved solo plus the product's parts reference.

## Model routing

- Stills: the Nano and GPT pair. Products are tagged by Element id in image prompts.
- All talking clips: Seedance in `omni_reference` mode, audio on, the start still wired in as `@Image1`. Seedance takes up to 15s per hook here (B380 V27 ran 15s, "the maximum").
- Duration: the line at natural pace plus about 0.5s, with "finished within X seconds" written in the prompt.

## Locks this format needs most

CHORUS (the unison line), MOUTH (only the speaker's lips move during intros), VOICE MAP (one shared voice, each clone only on her own line), IDLE (listeners nod, blink and look at the speaker), EXPRESSION (each phrase gets its own feeling tag; no smile on pain-point personas), PACE, CLARITY, PRONUNCIATION, HAND, OBJECT (objects stay on the counter), SIZE, ORIENTATION, WARDROBE, SUBJECT-COUNT, GEOMETRY HOLD.

**Voice block pattern:** one measured block pasted word for word into every clip, for example "Young adult American woman in her twenties, mid-range warm voice around 216 Hz with natural lift up to about 290 Hz on emphasis, about 155 words per minute, short breaths of about a fifth of a second between phrases, conversational and slightly dry." All clones share it, since they are one actor.

## Pitfalls already hit, as rules

- The hook's last line is always said by all clones in unison. This carries over between batches (B337).
- A unison line often collapses to one voice, or a clone's voice lands on the wrong line. After one failure, offer the fallback of a clip with all mouths moving and no audio, with voices laid in the edit.
- Dead air between speakers is fixed mostly by a shorter clip, not by more wording (B331).
- About five words a second came out "rapping". Use a normal conversational pace with no pauses (B331).
- Objects stay on the counter in every still; leftover "she holds her object" text overpowers a later "set it down" line, so delete it rather than counter-instruct (B380).
- Size props against the body and hands, err smaller, never toy-sized. Phrases like "as wide as her two hands" inflate objects (B337, B380).
- Spell hard words phonetically and acronyms letter by letter with full stops ("U. T. I.s", "E. coal-eye", "pump-less"), then scan the whole set after any fix (B337).
- Patting or hitting a prop causes artifacts; point instead (B331).
- A lid-off shot needs the unit switched off and dry (B337).
- When rotation wording fails, copy the turn from a real frame and drop the Element that keeps forcing the frontal view (B380).
- No extra props and no on-screen text in the stills; labels go in post (B337).
- Personas are a per-batch choice: B337 used exaggerated personas, B380 used one voice and one energy with wardrobe as the only difference. Ask, or carry the right precedent.

## Worked example

**B380 (Sandra three-clone).** One woman as three clones: a ceramic bowl, a stainless pump fountain (the villain) and the two-tank product, in a kitchen. Three hooks with a unison last line, solo a-rolls, cleaning action stills, and one STITCH clip. Hook 1 clip, verbatim from the board:

```
GLOBAL STYLE: Photoreal TikTok iPhone footage, natural window light. Vertical 9:16.
FULL-BLEED LOCK: the scene fills the frame as in @Image1, no black bar.
SCENE: Three identical women behind a kitchen counter say what they are, then ask together.
CHARACTERS: Exactly the three women in @Image1: BOWL SANDRA (left), FOUNTAIN SANDRA (middle), AQUAONE SANDRA (right). Nobody else.
LOCATION: Exactly the kitchen, counter and three objects in @Image1 — do not redesign or redraw any part of it.
FIRST FRAME AND BLOCKING: As attached.
SHOT: ONE CONTINUOUS SHOT, tripod locked off at the height of @Image1. No cuts, no camera movement, no zoom, no pan.
ACTION: One primary action — four lines back to back within 10.5 seconds. In each intro the other two look at the speaker, who looks at the lens.
0.4–1.9s BOWL SANDRA: "I'm a water bowl." [even]
2.1–3.7s FOUNTAIN SANDRA: "I'm a cat fountain." [even]
3.9–5.4s AQUAONE SANDRA: "I'm a two-tank fountain." [even]
5.6–10.5s ALL THREE together, in unison, heads to the lens: "You want low maintenance. Only one of us actually is. Guess which." [dry, together]
After the last line all hold still.
PACE LOCK: normal pace, every word crisp; if in doubt, clearer rather than faster.
CHORUS LOCK: on the last line three layered voices say the same words, all audible, none dropped; if in doubt, the lower voice louder.
MOUTH LOCK: in the intros only the speaker's lips move; the other two keep lips closed.
VOICE MAP LOCK: one shared voice; each speaks only on her own line.
IDLE LOCK: listeners nod and blink, eyes on the speaker, never a frozen stare.
HAND LOCK: fingers together and curved, no fanned starfish.
STILLNESS LOCK: unmoved objects stay on the counter; no stream.
SUBJECT-COUNT LOCK: three women.
GEOMETRY HOLD LOCK: everything keeps the exact proportions of @Image1; the AquaOne stays one clear vessel with one seam.
LIGHTING: Unchanging.
AUDIO: Room tone and their voices only; all three share one voice — Young adult American woman in her twenties, mid-range warm voice around 216 Hz with natural lift up to about 290 Hz on emphasis, about 155 words per minute, short breaths of about a fifth of a second between phrases, conversational and slightly dry.
NEGATIVE: camera move, zoom, cuts, extra people, captions, on-screen text, 3D render, watermark.
```

Today a current card would keep this almost as is. It would wire the still into a Seedance `omni_reference` node on Canvas and report the character count, which the board did not show.

## How to adapt to another brand

Swap the personas for the brand's villain products and its product, one wardrobe per persona that contrasts on several axes. Write one PROP block per product sized against the actor's body, and one voice block. Keep the hook skeleton: intros, then a unison "two of us... guess which" style line. Keep the product persona free of whatever the villain is blamed for (no slime on the product, B380).

---

## Deep dive

### 1. Build order (the order is the method)

1. **Textify the script** into hooks (intros plus a unison line) and body parts, one block per persona.
2. **Control image first.** Generate hook wide 1 from the actor reference plus product Elements. Name each clone by position and wardrobe ("LEFT, BOWL SANDRA: rust-orange ribbed knit sweater, bare hands, the BOWL. She looks into the lens."). State who looks where: the speaker at the lens, the others at the speaker. Pin OBJECT, SIZE, ORIENTATION, WARDROBE, SUBJECT-COUNT, a CAPTION LOCK and FRAMING SAFETY. Get it approved before anything else.
3. **Other hook wides** are edits of the control image that change only stance, camera or what is held. Example, B380 card 2, verbatim:

```
EDIT. @Image1 = 1. wide - hook 1.png: your approved wide — keep the same three women: each one's face, hair, outfit and object exactly as shown (the bowl, the Mogobaba, the AquaOne with its turn), their left-to-right order, the kitchen and the light. Change ONLY the following. Keep everything else identical.
1. Camera: a little higher and farther back, looking slightly down so more of the counter shows.
2. Objects and hands: each has set her object on the counter in front of her and rests both hands flat on the counter either side of it, not touching it; BOWL SANDRA's head tilts a few degrees.
3. Gaze unchanged: BOWL SANDRA looks into the lens; the other two look at her.
OBJECT LOCK: nobody holds anything; all three objects stand on the counter.
ORIENTATION LOCK: the AquaOne stays turned exactly as in @Image1; never rotate it toward the lens.
SUBJECT-COUNT LOCK: exactly three women and nobody else.
WARDROBE LOCK: each keeps her own top and hands as in @Image1.
SIZE LOCK: every object keeps the size it has in @Image1; if in doubt, smaller, never toy-sized.
DRY LOCK: both fountains off, no stream, tray dry.
CAPTION LOCK: no text, subtitles or watermark anywhere.
FRAMING SAFETY: if the composition won't fit all three women and their objects, pull back until it does.
Shot on iPhone 15 Pro, natural smartphone look, slightly soft, realistic amateur phone frame, no artificial smoothing, no filter, no glossy render. Neutrally white-balanced as a phone would auto-correct — no green cast, no cyan cast, no global tint.
```

Today a current card would tag the products by Element id in this image prompt as B380 card 1 did; the edit itself needs no change.

4. **Solo base stills.** Two references with split jobs: the original actor photo gives the face, the room and the camera angle; the control image gives only that persona's wardrobe, hair and object ("use it ONLY for the LEFT woman's ... sweater and the bowl she holds ... not her face, and not its camera"). The object stands on the counter, hands rest beside it, lips together, no talking mouth.
5. **Solo tilt stills.** An edit off the base that changes only the camera: about three inches higher and tilted down about four degrees, distance unchanged, with an OVER-CORRECTION CLAMP ("a subtle move only ... If in doubt, smaller", B331 card 27). It is a pure tilt from the same spot, never a swing or a turn (B380).
6. **Background master.** If solo backgrounds drift, one approved solo is the background master and the others are fixed with short "change ONLY the background" edits (B331).
7. **Hook clips, then solo clips.** Alternate base and tilt across consecutive body lines, or run two lines on the same still, then switch (B331).

### 2. Writing the hook clip

- Name every clone in CHARACTERS by position and wardrobe, and use those names in ACTION.
- Give each line a time window and a feeling tag in brackets. Leave about 0.2s between windows, never more.
- Write the unison line as one shared quoted line, "ALL THREE together, in unison, heads to the lens", followed by "After the last line all hold still".
- Stack CHORUS, MOUTH, VOICE MAP and IDLE. VOICE MAP is what stops one clone's voice being reused on the wrong line.
- Object actions in hooks (B337 hooks 4 to 9: lift and put back, point with one finger, present with both hands, slide) are written per intro, with the listeners pointing toward a lifted object when the brief asks.
- Name the length: B380 hooks ran 12 to 15s, B331 hooks 8s.

**What changed between batches.** B331's hook 1 said "about five words a second ... if in doubt, faster", which Adi later called rapping. The body moved to about 4.5 words a second with "not rapped, not slow", and B380 used "normal pace, every word crisp; if in doubt, clearer rather than faster". A current card uses B380's wording plus prompter Section 7's pace rule.

### 3. Writing the solo clips

- Script verbatim, per-phrase windows, one gesture or object action per phrase, tied to a word ("lift off the lid as he says 'tank' and point inside it", B331 V12).
- Every phrase gets an emotion tag ("panicky" on pain points, "disappointed" on flaws, "disgusted" on gross details), and pain-point personas get an EXPRESSION LOCK with no smile, grin or smirk (B331).
- Some lines have no gesture at all: hands down or flat on the counter for emphasis (B331).
- Talking while lifting or turning can stutter the lip-sync. Regenerate once, then split the clip with lips closed during the move (B331).
- Mimed objects (pulling a pump with empty hands) can grow an object in the fingers; regenerate if they do (B331).
- Water needs an active cause to move. Passive "ripples" under a still-locked scene froze, so the fix gave the water a reason (active fizzing) and limited the stillness lock to the hands (B380).
- If a delivery comes out monotone, add a DELIVERY LOCK; if a scrub runs past its word, add a stop word ("she stops scrubbing on 'knife'", B380 V32).
- Don't change wording that produced an approved result (B331: the hooks kept "nothing flows" because the water was "moving just right").

### 4. STITCH inside this format

B380 V51 strung four approved stills (the solo, a wet tray, the tray with a towel, a pitcher and empty tank) with hard cuts at named times and one continuous line, finished within 13.9s. It held the camera fully locked ("no camera movement, zoom, pan, drift or tremor"), kept water clarity and lighting identical across the cuts, and pinned a CONTINUITY LOCK against blending, dissolve, morph or wipe. Kling could not take five references, so it was Seedance only. Build it only on the code STITCH. Today a current card would wire the stills into the Seedance node in order, the first as `@Image1`, and still tag no Elements.

### 5. Fallback ladder for the unison line

1. One shared quoted line with a CHORUS LOCK (and VOICE MAP when one voice is shared).
2. One clip with all mouths moving and no audio; two or three voice tracks laid in the edit, offset a few tenths. This is the fallback both B331 and B380 boards named.
3. Separate clips, one voice each.
