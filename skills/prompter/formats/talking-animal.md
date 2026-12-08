# Format: talking animal

**What it is.** The pet itself is the narrator. It speaks to camera like a person (an AI lip-synced animal), and the story cuts to a new set on every beat. Use it for a first-person animal story ("I am a twenty-seven-year-old shelter cat…"), or to retell a competitor's person-led ad through the animal's eyes.

## Structure and beats
- **Hooks:** the animal speaks the hook in a striking set-up. Examples: sandwiched between cats eating while it alone talks, a walk-in that stops so the background reads, or one continuous shot with hands cued to words.
- **Body:** standard a-roll lines (B233's V1–V11) alternate between two approved stills, a wide one and a close-up. Spoken b-roll lines run in story locations, intercut with silent b-roll of the human cast and the product's world.
- **Size:** B233 ran 39 stills and 57 videos. V clips ran 5–6s, sized to the time it takes to say the line. Merged spoken clips ran about 10–11s.

## Cast and references
- Build first: `char-<animal>` (a neutral full-body view), plus an adult and a young version if the story spans ages. A young version keeps the same markings (and any notch or scar) and is shown at its real size. Build one recurring reference per human, with no de-ageing.
- Build the two standard a-roll stills (wide and close) before any V card.
- Keep word for word across the set: the animal block, the setting block, the recurring prop block (B233's TSUKUBAI), the voice block, ALIVE and PLACE.

## Model routing
- Spoken animal clips: Seedance 2.5 `omni_reference`, audio on, the line said inside the clip. In the archive, VEO 3.1 was used for voice (a per-card VEO button). VEO caps at 8s, so clips over 8s stayed on Seedance.
- Silent b-roll: Omni Flash 1.2 i2v 1080p, or Kling 4.
- Multi-beat hooks were written as one continuous Seedance shot with CUE LOCKs at the exact words.

## Locks this format needs most
SUBJECT-COUNT (exactly one animal), MOUTH (only the animal speaks, only in its windows), ALIVE, EXIT/PLACE, CLARITY (name any word that slurred), ZOOM if a push-in is used, ENGLISH LOCK if the set is abroad.
**Voice block pattern** (verbatim on every card for that speaker): age + sex + texture + pace in words a second + accent strength + mood. Example: "an elderly Japanese man in his seventies, low and gravelly, warm, slightly breathy, slow measured pace of about two and a half words a second… a gentle Japanese accent in English". Change only one word (gentle → thick) to shift the accent; any other edit breaks the match.

## Pitfalls already hit (rules)
- A line that mentions other animals summons them. The V cards said "OTHER CATS: blurred behind her" and random cats appeared, so lock the subject count to one.
- When a human is in frame beside the talking animal, the human gets the line. Crop the human out of frame before the line starts (B233 b27: "the vet is fucking talking not the cat").
- Size every clip to the time it takes to say its line ("u put 8s in some even tho they take 5s to say").
- Fragment lines get neutral connective filler ("And", "So now,") so the model speaks them naturally. Filler never adds a claim.
- A clip set abroad can drift into the local language ("sakura suddenly speaks japanese?"). Add an ENGLISH LOCK.
- Hold the shot while the animal talks so the background reads, instead of letting it walk out of frame (h6.2).
- Chain related stills as edits of the previous output, not as fresh generations from references (h3b and h3c).
- Hand-only shots attach no face reference ("just need a hand").
- Check the story logic of who can plausibly be where (a US vet has no clinic in Japan).

## Worked example: B233 · Sakura, the talking shelter cat
Sakura, a 27-year-old calico at a Japanese temple shelter, retells a sumo-wrestler ad's script. She speaks the V lines off two alternating stills, then spoken b-roll at the tsukubai stone basin, the vet and the roof. The b-roll covers the caretaker, a US cat at a recirculating fountain, and an American vet's visit. V1, Seedance version, verbatim from the board:

```
ATTACH: @Image1 - sakura aroll ref 1.png, the start frame.
GLOBAL STYLE: Photoreal documentary phone footage matching @Image1 - natural texture, slightly soft, no filter, no glossy render, no smoothing.
SCENE: Sakura alone says one line straight to the lens, then holds. The background is the shelter exactly as in @Image1, with no other animal in it.
CHARACTERS: SAKURA: adult calico exactly as in @Image1, healthy, alert, normal weight, no black eye patches.
LOCATION: Exactly the scene in @Image1 - do not redesign, re-proportion or redraw any part of it.
FIRST FRAME AND BLOCKING: Sakura seated as in @Image1, facing the lens, mouth closed, body still.
SHOT: Wide high angle (B-HighWide) - slow continuous zoom toward her face, never pausing; if in doubt, err slower. 0.0-0.4s stillness, zoom underway; 0.4-4.6s she speaks as it tightens; after, she holds, blinks once, turns her head ~15 degrees and back in one beat, zoom still creeping in - if in doubt, err faster on the head turn.
OPTICS: Phone lens with the first frame's depth of field, no flare, no bloom, faint sensor noise on the shadow side only.
PHYSICS: Jaw opens and closes with each syllable, whiskers shift with each word, ears stay forward, flanks rise with breath, tail tip flicks once.
LIGHTING: Unchanged from the first frame - morning overcast from frame-left, one stop of falloff, no flicker, no light changes.
AUDIO: Silent track - the line is dubbed in post. Lip-sync only. Sakura mouths 0.4-1.9s "It is not genetics,"; 2.3-4.6s "I am not a special breed,". Mouth fully closed from 4.6s to 6.0s.
MOUTH LOCK: only Sakura moves her mouth to speak, only in those windows; every other animal and person keeps a closed mouth; no yawn, no extra speech.
SUBJECT-COUNT LOCK: exactly one cat, Sakura, alone in the frame. The background stays the shelter exactly as in @Image1; no other cat, kitten or animal appears, enters, walks through or fades in at any point in the clip.
ALIVE LOCK: Sakura is moving from the very first frame - breathing, small ear and whisker shifts - never a statue.
EXIT LOCK: Sakura stays seated where she is; she does not stand, walk or leave the frame.
ZOOM LOCK: slow push, no stop or snap, no crop past tight by the last frame.
NEGATIVE: text, subtitles, logos, watermark, morphing faces, extra cats, extra people, cartoon look.
```
*Today a current card would change this:* AUDIO would carry the voice block and the exact line spoken in sync (audio on, Seedance `omni_reference`), as the board's VEO variant did, instead of a silent mouth-only track. The ATTACH line would go, because the start still is wired and called `@Image1`. OPTICS would fold into SHOT and PHYSICS into ACTION, and a FULL-BLEED LOCK would be added. There would be no Kling `@Start Frame` variant.

## Adapting to another brand
- Swap the animal for the brand's pet, and build its neutral sheet and the two standard a-roll stills (wide and close) first.
- Give the voice a persona that fits the story (old and wise, young and cheeky), and freeze its block word for word.
- Swap the hero prop (the stone basin) for the brand's natural "right way" object, and write its mechanism into a verbatim PROP block with a lock that keeps it visible.
- Keep the core: one animal in frame while it speaks, durations sized to the line, and no human beside it during its line.
