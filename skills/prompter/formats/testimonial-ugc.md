# Format: testimonial UGC

**What it is.** An owner tells a personal story (grief over a lost pet, a rescue, a refund or return) in raw phone a-roll, cut with home b-roll that re-enacts it. Use it when the brand's case is emotional proof from "someone like you", not authority. Everything must read as iPhone footage of a real life.

## Structure and beats
- **Hooks:** the owner says the confession or twist to camera ("I did everything right… and I still lost her", "I'm definitely returning this viral cat fountain"). Or a candid moment plays: an off-lens look, the urn, a box handed back at the door.
- **Body:** the story chronologically. Normal life, warning signs, the vet, care at home (fluids, renal food), the reveal (the old product torn apart), the loss or the twist, then the new pet or new purchase with the product. A 2D mechanism explainer is a separate ANIM sequence.
- **Size:** B283 ran 27 stills and 33 clips. Spoken clips are words ÷ 2 + 1.5s. Lip-sync breaks at a mid-line action or past about 7s (B265); the fallback is to split.

## Cast and references
- Build first: the owner, each pet at each age (`char-<pet>-kitten` and `-adult`) as neutral portraits, recurring humans (vet, partner), the villain product as one PROP block, and the home rooms.
- **Wardrobe follows the story day:** the same day means the same outfit; every other scene gets a distinct outfit, and none matches the a-roll reference (B283).
- A body a-roll for an avatar tool can be a single still with a neutral closed mouth and no video prompt (B265, HeyGen).

## Model routing
- A-roll: Seedance 2.5 `omni_reference`, audio on. In the archive, VEO 3.1 was used for 8s voice tests, then the a-rolls were converted to Seedance (B283).
- B-roll: Omni Flash 1.2 i2v silent; Kling 4. A clip where an object leaves frame mid-clip needs Seedance, because Kling has no end frame (B278).
- Text on screens (an add-to-cart page, a phone) is built as a still first, or left blank for the edit.

## Locks this format needs most
VIBE scope (emotion pinned to the line), TEAR, MOUTH, CLARITY, HAND, OBJECT (urn, props keep shape and size), STEPS or POV (only the hand in frame), SPOUT (the default water state, always stated), PROPORTION on the product, NO-UI, WASTING plus DIGNITY on a death scene.
**Voice block pattern:** a plain voice plus a tone line that changes per card. Example: "Voice: female, General American accent, warm mid-register, natural, early 40s. Tone tearful, thick with held-back tears, slightly nasal, slower than usual, with a small crack on the last words."

## Pitfalls already hit (rules)
- Candid beats posed: look off to the side, use an off-angle camera, and keep the emotion subtle ("should be more candid and less scripted", B283).
- The expression matches the line ("she shouldnt be smiling… the line is 'spend hundreds a year on filters'", B265).
- A reference leaks its size and angle. An adult reference made the kitten full-sized, so references are neutral portraits (B283).
- Repeated settings change location, light and action ("looking too similar to all vet clips", B283). Drinking shots use drastically different iPhone angles, never cinematic ones.
- The hero object sits in the safe zone at the centre ("she should hug the urn to her face", B283).
- A death scene is realistic and sad: a cardboard box and a blanket, thin, not plump and asleep (B283).
- Residue is trace-level and inside the part, the prop is hand-sized, and the camera looks into the opening (B283 spout).
- Angle and competitor screenshots are described, never attached, because the model copies their interior (B278, B265).
- Two-person scenes read as a recorded interaction, not a photo ("not in a 'staged for a photo taking' style", B265).
- Lift-and-drop wording reads as a throw. Add "never thrown, dropped or released" (B265).
- Staging must make physical sense (a kitten needs steps to reach the fountain; cats would escape through an open door).
- Always state the default water state ("aquaone water shouldnt flow out", B278).

## Worked example: B283 · Jess, Maple and Biscuit
Jess lost her indoor cat Maple to kidney disease. The a-roll is Jess crying with Maple's urn, and Jess in the kitchen with a food bag. The b-roll covers vet visits, nightly fluids, the teardown of a stainless "villain" fountain with trace pink slime, a 2D loop explainer, the death scene, and the new kitten Biscuit climbing pet steps to drink from the product. Hook 3, verbatim from the board:

```
GLOBAL STYLE: Photoreal iPhone footage, natural light, slightly soft, mild sensor noise. Vertical 9:16.
FULL-BLEED LOCK: the scene fills the frame edge to edge as in @Image1 — no black bars, no border.
SCENE: Jess, tearful on her bedroom bed, wipes her eyes, then speaks to camera while hugging a small cat-shaped urn to her cheek.
CHARACTERS: Exactly the woman and the urn in @Image1. One woman, one urn. Nobody else.
LOCATION: Exactly the scene in @Image1 — do not redesign, re-proportion or redraw any part of it.
FIRST FRAME AND BLOCKING: As attached.
SHOT: Locked off, centred, waist-up, at the height of @Image1. No camera movement, no zoom, no pan, no cuts.
ACTION: One primary action — 0.0–1.6s both hands rise and wipe one tear from each eye with one index finger each, then drop; a wet sniffle. 1.7–7.4s she speaks the line. On "please listen" (about 4.4–5.4s) she lifts the urn in both hands and hugs it against her chest and cheek, cheek on its top, and holds it there to the end. Lips closed and still before and after the line.
TEAR LOCK: tears run slowly along the cheeks only.
URN LOCK: urn and face stay central, uncropped; the urn never covers her lips or eyes; it keeps its sitting-cat shape and size.
CLARITY LOCK: every word crisply articulated, nothing slurred. About 2.4 words per second; err clearer, not faster.
MOUTH LOCK: her lips move only on the dialogue. No one else speaks.
HAND LOCK: wiping uses single extended index fingers, the others curled; holding the urn, fingers wrap its sides softly. No fanned hand, no pointing.
STILLNESS LOCK: the bed, lamp, tissue box and framed photos do not move. Nothing enters frame.
SUBJECT-COUNT LOCK: one woman, one urn. Nothing enters frame.
GEOMETRY HOLD LOCK: the room and urn keep the exact proportions of @Image1.
LIGHTING: Unchanging.
AUDIO: Voice: female, General American accent, warm mid-register, natural, early 40s. Tone tearful, thick with held-back tears, slightly nasal, slower than usual, with a small crack on the last words. Language: English. Dialogue, exact: "If your cat has never been outside, please listen to what happened to mine." Faint quiet room tone under the voice. No music, no other voices.
NEGATIVE: inconsistent style, harsh edges, oversaturated, watermark, camera move, zoom, text, 3D render, glossy skin, subtitles, on-screen text, a second person.
```
*Today a current card would change little:* it already follows the Section 13 order, with the start still wired and called `@Image1`. It would run on Seedance 2.5 `omni_reference` with audio on, with no Kling `@Start Frame` variant. Its still uploaded Jess's photo as "Image 1"; today it would tag `@char-jess` by id. The action inside the line keeps the lip-stutter risk, so the fallback is to split the clip.

## Adapting to another brand
- Swap the story arc to the brand's real customer story (a loss, a rescue, a return, a switch). Keep the claims first-person ("my finger didn't even get slimy").
- Swap the villain product for a generic, brand-stripped version of what the customer used before, written once as a PROP block with a LABEL LOCK.
- Rebuild the owner, the pets at each age and the home rooms as neutral references, and plan outfits by story day.
- Keep the core: raw iPhone register, candid emotion that matches the line, the hero object centred in the safe zone, and the product's default state stated on every card.
