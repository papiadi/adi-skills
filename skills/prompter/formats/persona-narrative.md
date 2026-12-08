# Format: persona narrative

**What it is.** A character with a strong identity and accent (an elderly foreign shelter keeper, a foreign doctor) tells a story to camera, over b-roll of their world. Use it when the persuasion rests on a place and a way of life ("in Japan, we…"). The persona's credibility and sound carry the ad.

## Structure and beats
- **Hooks:** the persona says the hook in a staged moment (pours your fountain out, tastes the basin water, stands proud over the yard), or a cinematic visual plays under their VO (a never-ending row of cats, a drone over the basin, a scroll lowered to reveal the basin).
- **Body:** standard a-roll lines alternate between two approved stills (B279's V board: an indoor table and a close-up on the veranda), intercut with location b-roll. Many batches are mostly silent b-roll under the persona's VO, with only one a-roll hook (B313: "there are NO V clips here, the only a-roll clip here is Hook 4").
- **Clip lengths:** spoken clips are words ÷ 2 + 1.5s (B279's V clips ran 4–8s). Split long lines at their pauses, because 12–14s clips risk lip-sync slip.

## Cast and references
- Build first: `char-<persona>`, a neutral full-body view, and the two standard a-roll stills. Run a voice test before the board.
- **One location, different corners:** a SAME-PLACE block (B279's SAME SHELTER) pasted verbatim, plus one PART line per card naming the corner. Every recurring prop gets one locked design (SAME-BASIN LOCK).
- Background extras get distinct ages, faces, hair and clothes. A reference gives identity only unless the editor says otherwise.

## Model routing
- A-roll: Seedance 2.5 `omni_reference`, audio on. The persona's accent failed on VEO 3.1 twice (B279, B305). B305 and B311 then ran 13–14s Seedance voice tests.
- B-roll: Omni Flash 1.2 i2v silent; Kling 4. A person "talking" in b-roll is silent lip movement unless the brief gives a line (B311).
- Fixing garbled last words: a short Seedance 2.5 edit prompt that names only the words to change, with MOUTH and HEAD locks (B279).

## Locks this format needs most
START and ENDING (the seam locks), PACE, CLARITY, MOUTH, HAND, STILLNESS (props and sleeping animals), GEOMETRY HOLD, GAZE (say where the speaker looks), OVERFLOW/OUTFLOW (the mechanism must be visible), SAME-PLACE.
**Split-line technique:** a sentence spread over two clips gets an ENDING LOCK on the first ("the last word holds a level tone — no falling full stop") and a START LOCK on the second ("opens on a soft connecting 'and', mid-sentence"). Pace is "two words a second, not three. If in doubt, err slower."
**Voice block pattern:** describe the accent by speech habits, never by nationality alone or a real name. Example: "older Japanese man, late sixties, heavy native Japanese accent in English — Japanese syllable timing, vowels added after consonants, L and R blurred, flat pitch; warm baritone about 110 Hz… every word still intelligible."

## Pitfalls already hit (rules)
- "Heavy accent" has to be written as where the speaker learned the language plus sound rules ("NOT a japanese living inside america", B305).
- Never name a real person for a voice (Pat Morita, Mr Miyagi). Describe the sound instead (B279, B313).
- A voice that is too deep for the face fails; match the pitch to the face (B279).
- Close-ups in the middle of a line are camera moves inside the clip, not new stills (B279).
- Adjacent lines that share one still become one clip in timed phases (B279).
- The product's mechanism must show in every prop ("the tsukubais arent having a pathway for water to flow out", B279; "water isnt flowing out again", B313).
- An unwanted animal baked into a still means rebuilding the clip as video-only from an identity-only reference (B313).
- State where the speaker's eyes go ("she looks like shes talking to the wall", B311).
- Size a clip from the words of its line, never from the number of shots ("u think this is 15 secondss?", B311).
- Subtle changes are clamped from both sides ("still exaggerated… fuckk", B313).

## Worked example: B279 · Yamamoto, the Japanese shelter keeper
An old Japanese shelter keeper retells a wrestler ad's script. Ten V lines alternate between two stills: him at a low table with two sleeping cats, and a close-up on the veranda by the stone basin. A green board holds the hooks and the body: the shelter, the 27-year-old calico, the basin with a visible overflow notch, and a competitor fountain. V1, verbatim from the board (it ends mid-sentence, so it carries the ENDING LOCK):

```
GLOBAL STYLE: Photoreal iPhone footage, natural light, slightly soft, real skin texture, no smoothing, neutral white balance. Vertical 9:16.
FULL-BLEED LOCK: the scene fills the frame edge to edge as in @Image1 — no white border, no ragged painted edge.
SCENE: The shelter keeper at his low table, one hand raised mid-gesture, speaks one line to camera.
CHARACTERS: Exactly the people and animals in @Image1. One man, two sleeping cats. Nobody else.
LOCATION: Exactly the scene in @Image1 — do not redesign, re-proportion or redraw any part of it.
FIRST FRAME AND BLOCKING: As attached.
SHOT: Handheld at the first frame's height and distance. One behaviour only: slight organic sway. No zoom, no pan.
ACTION: One primary action — he speaks the line to camera. 0.0–0.4s lips closed. 0.4–2.4s says "It is not genetics." 2.4–2.9s pause. 2.9–5.9s says "She is not a special breed," 5.9–7.0s lips closed, holds still. One blink, one nod.
PACE LOCK: two words a second, not three. If in doubt, err slower.
CLARITY LOCK: every word crisp, none added or dropped. If in doubt, err clearer rather than faster.
ENDING LOCK: the last word holds a level tone — no falling full stop.
MOUTH LOCK: only the man speaks; cats silent. Lips closed before the first and after the last word.
HAND LOCK: his raised hand keeps its loose curved shape, drifting only centimetres. No fanning, no splaying. Other hand out of frame.
STILLNESS LOCK: both cats stay asleep and motionless — no waking or walking. Cup, scroll and shoji stay fixed; only faint steam rises.
SUBJECT-COUNT LOCK: one man, two cats. Nothing enters frame.
GEOMETRY HOLD LOCK: his face, glasses, hair, navy jacket and the room keep the exact proportions of @Image1; gaze as in the first frame.
LIGHTING: Unchanging — soft window daylight from frame-right.
AUDIO: Dialogue, exact: "It is not genetics. She is not a special breed," Said once. VOICE: older Japanese man, late sixties, heavy native Japanese accent in English — Japanese syllable timing, vowels added after consonants, L and R blurred, flat pitch; warm baritone about 110 Hz, gentle gravel, short pause at each comma, sincere, never salesy; every word still intelligible. Faint garden water trickle beneath. No music.
NEGATIVE: inconsistent style, harsh edges, oversaturated, watermark, camera move, zoom, subtitles, text, 3D render, plastic skin, extra people, cats waking, fanned fingers, music.
```
*Today a current card would change little:* this already follows the Section 13 order. The start still would be wired and called `@Image1` (as it is here), and the card would run on Seedance 2.5 `omni_reference` with audio on, with no Kling `@Start Frame` variant. Its source stills uploaded the references as "Image 1, Image 2"; today they would tag `@char-yam` and the cat's element by id.

## Adapting to another brand
- Swap the persona for someone whose origin or job makes the brand's "different way" believable. Write their voice from speech habits and test it first.
- Swap the world (shelter, garden, basin) for the brand's. Write one SAME-PLACE block with PART lines, and one locked design for the hero prop with its mechanism visible.
- Decide early whether the body is a-roll (V clips on two stills) or silent b-roll under VO, and number it that way.
- Keep the core: the seam locks on split lines, two words a second, and lengths from the words.
