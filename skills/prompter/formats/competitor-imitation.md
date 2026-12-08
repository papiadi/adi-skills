# Format: competitor imitation

Rebuild a winning competitor ad's structure with our product: break the reference down shot by shot, then make our version beat for beat with our cast, set and claims. Borrow the script skeleton, shot order, camera register and acting energy; never their product, branding or footage.

## When to use it

When a competitor ad is working and the brief says imitate it. Archive cases: B233 (a sumo-wrestler ad's script skeleton retold as a talking shelter cat), B251 (a symptom ad: UGC owner voiceover, CCTV night hooks, a scent-trail insert), B317 (a couple comparing two fountains at a counter), B270 (a reception call POV; see `chained-pov-clip.md`).

## Structure and beats

1. **Textify the script** (hooks with captions, then the hold).
2. **Break the reference down shot by shot.** B317 had a breakdown PDF and the video (watched picture-only). Per shot: framing, who speaks, what hands do, camera behaviour, energy ("talk super realistically … just like how u analyzed the reference video").
3. **Map each shot to our card** in the editor's plan and numbering. Frames grabbed from the reference are composition guides, not finished stills.
4. **Build:** elements, then hook stills and a-roll, then body b-roll.

## Build first

An Element per recurring person, the rival product and key props, each with its own creation card naming its source image (B317: `@man-b317`, `@woman-b317`, `@bf-b317`, `@filter-b317`); one written room block on every card; one voice block per speaker, word for word.

## Model routing

Stills on Nano Banana Pro with the GPT pair. Spoken clips: B317 used Seedance 2 plus one VEO 3.1 alternative; the current a-roll default is Seedance 2.5 `omni_reference` with audio on. Silent b-roll: Gemini Omni Flash 1.2 or Kling 4.

## Locks it needs most

MOUTH and CLARITY on every spoken clip, an idle-listener lock (nods, glances, never a statue), FACE on hand-only shots, ORIENTATION (which way the product faces in a POV), BACKGROUND, HAND (MASCULINE HAND where hands drifted), LABEL on any branded rival, CHORUS for shared lines.

## Pitfalls already hit, as rules

- **A style reference is the look only**: not its framing, caption or timestamp, and the effect sits in our set. A one-card effect (a fish-eye) stays on that card.
- **A scene reference swaps the subject into its photo.** For a shared location, describe it fully, attach only the character, give each shot its own angle.
- **Background inconsistency "instantly loses trust."** Simplify the room (plain cabinets, slight blur as in the original); prefer a background-only edit of a good reference to a fresh generation.
- **A location element stripped from a photo looks "too AI."** Describe depth cues instead.
- **Faceless hand b-roll still speaks** the line in the same voice, with a FACE LOCK; dropping a visual never drops its line.
- **Don't invent beats or filenames.** Ask.
- **Simultaneous speech renders as turns** (about 30 failed attempts); use the prompter's Section 7 ladder, silent mouthing plus two tracks in the edit as the reliable fallback.
- **The editor's ideas come first** (B233's invented cold open was removed); real brands are stripped to shape.

## Worked example: B317 (couple, rival stainless fountain against our two-tank unit)

The competitor's two-shot hooks became our couple at a white counter; its POV hand b-roll became the man's hands with his voice and no face. Verbatim from the board (card 28v, body b1):

```
GLOBAL STYLE: Photoreal iPhone footage, natural light, real handheld shake. Vertical 9:16.
FULL-BLEED LOCK: the scene fills the frame edge to edge as in @Image1, no border.

SCENE: The juice-covered BF keeps running while his open hand rests on the counter and the man says the first body line.

CHARACTERS: Only one man's bare forearm and hand, as in @Image1. He talks from behind the phone, never seen.

LOCATION: Exactly the scene in @Image1 - do not redesign, re-proportion or redraw any part.

FIRST FRAME AND BLOCKING: As attached.

SHOT: Handheld phone, same height and distance as @Image1: a slow steady drift and sway with a fine tremor, and once or twice a brief natural re-adjustment - a small reframe over about half a second, then settling; if in doubt, smaller. CAMERA LOCK: a real human hold, not a gimbal, never a whip, never nauseating. No zoom, no pan, no cut.

ACTION: One primary action - the stream keeps falling and rippling while the camera drifts slightly closer (under ten percent) and holds. Nothing else moves, including his resting hand. He says, exactly: 0.2-2.8s "So with the American fountain, as you can tell," 2.8-5.0s "it doesn't actually filter the water well." Matter-of-fact, a little unimpressed.

OUTFLOW LOCK: juice runs one way - gooseneck tip, onto the surface, into the slot - never stops, never reverses, no splashing or bubbles; it keeps the colour it has in @Image1.

HAND LOCK: his open hand rests palm up at the lower left exactly as in @Image1, completely still, five fingers total, never touches the unit or the juice.

FACE LOCK: nothing above his forearm enters frame - no face, head, torso or mouth.

STILLNESS LOCK: nothing not named above moves; cabinets stay a soft blur. GEOMETRY HOLD LOCK: fountains keep the proportions of @Image1.

LIGHTING: Unchanging.

AUDIO: His voice comes from just behind the phone, close, with a faint natural kitchen reverb, saying exactly the line above. VOICE (man): American, early 30s, warm baritone near 115 Hz, relaxed, dry, quick natural pace about 3.3 words a second, crisp consonants. CLARITY LOCK: every word crisp, none slurred; if in doubt, clearer rather than faster. Fountain sounds, room tone, no music.

NEGATIVE: inconsistent style, harsh edges, watermark, tripod-static frame, gimbal-smooth motion, zoom, whip pan, cut, subtitles, on-screen text, microwave, fridge, 3D render, plastic skin, face, head, torso, mouth, second hand, extra fingers
```

**What a current card would change:** route to Seedance 2.5 `omni_reference`, slow the voice to "two words a second, not three. If in doubt, err slower" with closed lips at each end (not 3.3 words a second), add a SPEED LOCK, and drop the Kling wording since Canvas wires `@Image1`.

## How to adapt to another brand

Keep the competitor's skeleton (hook pattern, shot order, who speaks, camera register) and swap everything else: our cast as Elements, our room as a written block, our product's true geometry, claims only from our brand pack. Where their ad shows their product, show ours.
