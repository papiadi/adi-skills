# Format: expert over b-roll

**What it is.** An expert (vet nurse, doctor, engineer) speaks to camera in a-roll, intercut with b-roll and inserts that show what the line describes. Use it when the claim needs authority ("fifteen years as a feline vet nurse…") and the problem is something the viewer can be shown (a bowl going bad, a dirty part, a scan).

## Structure and beats
- **Hooks (h1–h5):** expert says the hook to camera; or a cold visual (split screen, microscope field, CCTV) with the expert line over it; or the expert performing an action inside the line (throws the bowl, reaches for the product).
- **Body:** a-roll lines alternate with b-roll that proves each sentence (B263: minute 1, hour 1, 3 and 6 of a bowl), plus inserts (scan overlay, microscope, masked surgeon) and a product beat at the end.
- **Size:** B263 ran 27 video cards. Spoken clips run words ÷ 2 + 1.5s; b-roll 5–6s. Match shot count to line length: a short line gets one beat.

## Cast and references
- Build first: `char-<expert>` (neutral full-body, plain background), the pet if one recurs, and `scene-<room>` (kitchen, clinic) empty.
- Keep word for word across the set: the expert's identity and wardrobe block, the voice block, every recurring prop as a PROP block (the bowl, the fountain).
- When the expert narrates over many animals, different animals can be different patients; no cross-card animal lock is needed (B305).

## Model routing
- A-roll: Seedance 2.5 `omni_reference`, audio on, the line said inside the clip.
- B-roll: Omni Flash 1.2 i2v 1080p silent; Kling 4 as the second model. Inserts with a speed change (bowl to microscope) are flagged with two clips as the fallback.
- Run a voice test first. In the archive, VEO tests capped at 8s and failed on accents, and Seedance tests of 13–14s were used instead.

## Locks this format needs most
MOUTH, CLARITY, PACE (two words a second), HAND, WARDROBE, VIBE (healthy face), GEOMETRY HOLD, PLACE/ALIVE on any pet, SPEED, plus PRONUNCIATION for hard words.
**Voice block pattern** (repeat verbatim): who + age + accent + pitch + pace, e.g. "warm adult American woman, mid pitch, calm, about 150 wpm." Then the dialogue timed phrase by phrase, lips closed at both ends.

## Pitfalls already hit (rules)
- Every a-roll clip says its script line; never mouth-only with VO later ("I WASTED 80 CREDITS", B263).
- Check every earlier message for the lines before calling them "missing" (B263).
- An action inside a line stays one longer clip in timed phases with lips closed during the action; never A/B split (B263 h5.1, 12s).
- UGC expert a-roll is a front-camera selfie: deep focus, no bokeh, flat light; "too hi-fi" is fixed with texture (compression, noise), not exposure (B335).
- Flat light makes the expert look ill ("she looks like a zombie"); add a VIBE LOCK with catchlights and no dark circles (B335).
- Spell hard words phonetically in a PRONUNCIATION line ("fountain" came out "fluntin", B335).
- Describe a held prop completely, including the grip ("missing the handle", B335).
- Name hands by her side and screen side, name the acting finger, and say where her eyes go (B305 phone swipe; B335 reach).
- One card per angle; never "swap the ANGLE line" (B263 b10–b13).
- An accent is described by where the speaker learned the language and its sound habits, never by nationality alone (B305).

## Worked example: B263 · Bowl Hour 1, 3, 6
A feline vet nurse (Megan) does talking-head a-roll in a home kitchen and clinic. B-roll follows the cat (Peanut) and the bowl over minute 1 and hours 1, 3 and 6, with inserts: a three-way split screen, a microscope field, a kidney-scan overlay, a green night-vision CCTV shot and a masked surgeon. The rule that every a-roll clip carries its line came out of this batch. Hook 1 video, verbatim from the board:

```
REFERENCES: @Image1 = h1_megan_aroll_open.png — exactly the scene, character(s) and geometry shown in the attached first frame; do not redesign, re-proportion, or redraw any part of it. GEOMETRY HOLD LOCK: everything visible in the first frame stays exactly as shown throughout.

GLOBAL STYLE: real handheld phone footage continuing from the still, slightly soft, no cinematic polish, no slow motion.

SCENE: Megan speaks one line to camera at her kitchen counter while Peanut laps from the bowl beside her.

CHARACTERS: Megan and Peanut exactly as in the first frame. No one else.

LOCATION: same kitchen counter, no change.

FIRST FRAME AND BLOCKING: opens exactly on the attached still — Megan at three-quarter angle, open hand at chest height, lips just parting on the first word, gaze on the lens; Peanut head down in the bowl on the counter beside her.

SHOT: Megan speaks the line below in a natural conversational rhythm, lips moving with every word, gaze on the lens. Her open hand rises a little and settles once on "water". After the last word her lips close. Peanut keeps lapping at the bowl beside her.

DIALOGUE — Megan's voice: warm adult American woman, mid pitch, calm, about 150 wpm. 0.4-1.4s "Here's what happens" · 1.5-2.6s "to your cat's water" · 2.9-4.7s "after she drinks from it." Lips closed from 4.9s.

OPTICS: phone lens, organic handheld sway, no zoom, no pan, no tilt.

PHYSICS: the bowl water ripples only where Peanut's tongue touches it; every counter item stays still.

HAND LOCK: fingers loosely spread, never a fanned starfish.

MOUTH LOCK: only Megan's lips move, in sync with the words above and nothing else; Peanut's mouth only laps.

CLARITY LOCK: every word crisp, nothing slurred; if in doubt, err clearer rather than faster.

PACE LOCK: lapping at about two laps a second in short bursts with pauses, never faster. If in doubt, err slower.

COAT LOCK: Peanut stays silver-grey with dark tabby stripes and pale green eyes — never ginger, orange, tan or amber-eyed.

PLACE LOCK: she may shift, blink and turn her head but stays in her spot.

WARDROBE LOCK: Megan keeps the same cream knit cardigan over the sage-green scrub top, same hair and glasses, for the whole clip.

LIGHTING: identical to the first frame, no change.

AUDIO: Megan says the line in her own voice, in sync; faint lapping and room tone.

NEGATIVE: no extra words, no podcast mic, no black backdrop, no second person, no product, no camera movement.
```
*Today a current card would change this:* it would follow the Section 13 order (the REFERENCES line becomes the wired start still called `@Image1`, OPTICS folds into SHOT, PHYSICS into ACTION, the dialogue moves into ACTION and AUDIO, and a FULL-BLEED LOCK is added). It would run on Seedance 2.5 `omni_reference` with audio on, with no Kling `@Start Frame` variant. Its still would tag `@char-megan` instead of uploading the podcast photo as `@Image1`.

## Adapting to another brand
- Swap the expert's profession to one the brand's claims can credibly come from, and build their character sheet and voice block first.
- Swap the "problem object" b-roll for whatever the brand's product fixes. Keep it subtle and logical, and keep it a PROP block.
- Swap the inserts (scan, microscope) for the brand's mechanism. If an insert is animated, it is a separate ANIM sequence.
- Keep the core: the line is said inside every a-roll clip, the expert is in selfie register for UGC, and there is a voice test before the board.
