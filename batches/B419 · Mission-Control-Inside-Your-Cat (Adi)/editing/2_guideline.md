# B419 · Mission Control Inside Your Cat · Editor guideline

> **How it works:** For the editor: how this batch was made, the principles to keep, and every shot in order. Read it before making a batch like this one.

B419 is the first batch made start to finish with the reference-round method. Use it as the model for the next dialogue or song ad. The script is in `../strategy/brief.md`.

## How the batch was made
1. **Inputs first.** Put the script and every reference image in one place before anything is generated.
2. **The reference round.** First make the characters, the places (3 or 4 angles each) and the products, approve them on the review board, and save each one as a Higgsfield Element. They're all in `anchors/`. Every later prompt tags these Elements instead of describing them in words.
3. **The prompts overview.** Before the frame round, open one page with every frame's prompt and check it. Nothing is generated until you say go.
4. **Frames, then videos.** Make the stills, review them on the board, then make videos only from approved stills. Talking lines get one talking still per character and one lip-synced clip per line, which you cut in post.
5. **Delivery.** Clips go into `broll-in-order`, named by block and order, ready to drop into the edit.

## Principles you have to keep in mind yourself
The AI checks most mistakes for you (see `3_mistakes.md`). These are the ones only the editor can catch:
- **Read the script for its beats.** "So drink" or "the whole room cheers" each needs a shot. If the board is missing one, say so in your notes.
- **Problem half sad, product half happy.** Flag any smile in the problem half.
- **One voice per character.** When a clip has the voice you like, name it: "THIRST: B4". Claude then clones that voice onto all the others.
- **Mark up pictures.** For product parts or layout, circle the part on a screenshot and attach it to the note. Words alone took up to seven tries.
- **Listen to every talking clip to the end.** Lines can get cut off, and music can slip in.
- **Graphics go in the edit.** Arrows, labels and text are never generated.

## Every shot, in edit order
All 64 frames, with their codes, are on one sheet in Frame.io: [B419 shot sheet](https://next.frame.io/project/d5cd7ce5-649d-4632-843d-12ce4112e003/view/e71b9756-4770-4293-8fa0-4bf0311592b9).

| Code | Shot |
|---|---|
| AQ.1 | b-roll - cat drinks from the AquaOne in the kitchen |
| AQ.2 | b-roll - cat drinks from the AquaOne in the hallway |
| B02.1 | NOSE talks - I can smell this water |
| B02.2 | b-roll - cat sniffs in the hallway |
| B03.1 | b-roll - old fountain in the kitchen |
| B03.2 | THIRST talks - Why does the water smell |
| B03.3 | NOSE talks - same water as yesterday |
| B03.4 | b-roll - loop cutaway with arrows |
| B03.4-alt | b-roll - loop cutaway no arrows |
| B04.1 | THIRST pulls the lever - so drink |
| B05.1 | Mom - There you go all fresh |
| B05.1-alt | Mom - filter in, other take |
| B05.2 | NOSE talks - that filter catches hair |
| B05.2-wide | b-roll under NOSE's line - Mom places the filter on screen |
| B06.1 | BLADDER yawns - Im on nights again |
| B06.2 | NOSE talks - spit and crumbs |
| B07.1 | BLADDER and KIDNEYS - Kidneys put the coffee on |
| B08.1 | b-roll - workers slumped, red screen |
| B08.2 | KIDNEYS and BLADDER - a UTI can climb up here |
| B08.3 | b-roll - x-ray, kidneys pulse red |
| B09.1 | Mom - I scrub this pump every week |
| B10.1 | sound beat - alert, workers look up |
| B10.2 | b-roll - AquaOne glides in |
| B11.1 | b-roll - AquaOne name |
| B11.2 | THIRST talks - Who ordered a new fountain |
| B11.3 | NOSE talks - Mom did, the AquaOne |
| B12.1 | b-roll - zoom on the pump |
| B12.2 | NOSE talks - sealed tank, clean pump |
| B13.1 | b-roll - tray fills then drains |
| B13.2 | THIRST talks - the water we already drank |
| B13.3 | NOSE talks - drains into its own tank |
| B14.1 | b-roll - steel tray on screen |
| B14.2 | BLADDER talks - nothing sits three days |
| B14.3 | NOSE talks - empties every 6 9 12 hours |
| B15.1 | b-roll |
| B15.2 | KIDNEYS talks - the filter Mom keeps changing |
| B15.3 | NOSE talks - no filter to replace |
| B16.1 | sound beat - the whole room cheers |
| B16.2 | THIRST talks - who turned the fresh water on |
| B16.3 | NOSE talks - Mom did, 15,000 cats |
| B17.1 | THIRST talks - Where are you going |
| B17.2 | KIDNEYS - Home, no night shift |
| B18.1 | b-roll - workers at the desk, Mom on screen |
| B18.2 | BLADDER talks - never Moms fault |
| B18.3 | Mom - all those Sundays scrubbing |
| B19.1 | NOSE - click below CTA |
| H1A.1 | Mom on TV - I put a new filter |
| H1A.2 | NOSE talks - still making us sick |
| H1A.3 | bridge b-roll - THIRST turns to NOSE |
| H1A.4 | THIRST talks - How Mom just changed the filter |
| H1B.1 | b-roll - cat by the empty fountain |
| H1B.2 | THIRST talks - Why do we keep getting sick |
| H1B.3 | NOSE talks - pink slime is back |
| H1B.4 | bridge b-roll - Mom scrubs the pump on screen |
| H1B.5 | THIRST talks - Already only three days |
| H1C.1 | b-roll - cat drinks from the fountain |
| H1C.2 | NOSE talks - pink slime is bacteria |
| H1C.3 | bridge b-roll - THIRST points at the screen |
| H1C.4 | THIRST talks - Then why is it still in our water |
| PAIN.1 | b-roll - sick cat lying in the hallway |
| PAIN.2 | b-roll - sick cat curled by the old fountain |
| PAIN.3 | b-roll - sick cat on the kitchen floor |
| PAIN.4 | b-roll - close-up drinking, food bits and hair on the flower |
| PAIN.5 | b-roll - cat drinks from the old Catit, over the shoulder |

## What's in this folder
- `prompts/scenes/`: one skeleton per frame: the script line, what it shows, the slots it fills from `anchors/`, the scene and the camera.
- `prompts/all_prompts.md`: every prompt sent, by round.
- `anchors/`: every Element (characters, locations, products and the look), each a card with its Element id; the pictures are on the [references sheet](https://next.frame.io/project/d5cd7ce5-649d-4632-843d-12ce4112e003/view/36527601-d10b-4468-a94e-bc4e97c3ba0c).
- `3_mistakes.md`: what went wrong and the rule that now prevents it.
- `4_log.csv`: every round with its jobs, credits and $ cost at $0.065 per credit (about 1,780 credits, about $116, plus voice changes). B419 predates per-job logging, so its log is per round.
- `5_verdict.md`: Leonard's day-14 verdict, copied from the card, with the editing-side note.
- Images live in Frame.io, not here: [shot sheet](https://next.frame.io/project/d5cd7ce5-649d-4632-843d-12ce4112e003/view/e71b9756-4770-4293-8fa0-4bf0311592b9) · [references sheet](https://next.frame.io/project/d5cd7ce5-649d-4632-843d-12ce4112e003/view/36527601-d10b-4468-a94e-bc4e97c3ba0c).
