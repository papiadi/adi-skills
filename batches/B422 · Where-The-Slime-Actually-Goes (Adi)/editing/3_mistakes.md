# B422 · Mistakes and the rules they left

> **How it works:** Everything that slowed delivery, added re-makes or cost extra credits, with the rule that now stops it. Claude reads this before a similar batch, and a mistake that repeats moves up to the shared `rules.md`.

This file is mainly for Claude. Before every batch, the skill reads it and checks each prompt against these rules before anything is generated, so no mistake is made twice. Editors read it to stay aware; the few rules an editor has to act on themselves are repeated in `2_guideline.md`.

Each entry gives what went wrong, what it cost, and the rule that now prevents it. Credits are priced at the batch's rates: GPT Image 2.6 at 0.75 a still, Omni Flash 1.2 at about 2.25 a second, and Seedance 2.5 at about 5.6 a second. One credit is about $0.065. Every rule below is also a line in `video_rules.md`, which each clip was checked against.

## The structural ones (the costliest)

1. **Long clips with objects that must hold still.** Video rounds 1 to 5 made each block as one clip of 9 to 15 s with several moving parts. The fountain drifted, parts were added, and the camera did things nobody asked for. Every round fixed one thing and broke another. Cost: rounds 2, 4 and 5 were mostly re-runs, about 900 credits (≈ $58). Rule: a clip is 5 s or shorter and starts from an approved still. A scene is covered by several short shots, cut on a shared frame or on matching action from a new angle, the way films do it.
2. **Slime described in words.** Four video rounds of written slime descriptions came back as confetti, gummy candy, bacon, smoke and fish. Cost: most of the slime re-makes in rounds 1 to 7 (several hundred credits) and about a day of back and forth. Rule: anything hard to describe in words gets a reference still first, made from the editor's real photos, and the editor picks one (here: look D). Every later still and clip attaches it and copies it.
3. **A fountain that stretched between two stills.** B4's climb from the pump up to the cat drinking was tried 32 times across Omni, Seedance and a Seedance edit. The fountain grew into a tall jug or a stack every time, because the start and end stills drew it at different sizes. B8's lid lift stretched its pipe the same way. Cost: about 430 credits on B4 (≈ $28), none of it used, and about 320 credits on B8 (≈ $21) before the two-shot cut. Rule: the start and end stills must agree on the object's size and shape, or the clip uses a start frame only. A long climb is split into short shots near one part each, or the shot is rethought so the full height is never on screen. B4 shipped as two macro shots joined by a cut (idea 10).
4. **Re-written prompts broke what already worked.** Early re-makes rewrote the whole prompt to add one note, and parts Adi had accepted came back wrong. Cost: extra re-makes in rounds 2 and 3. Rule: a note changes only what it names. Reuse the last prompt word for word and add only the note, or edit the existing output (a Seedance 2.5 `video_edit`, an image edit of the picked take).

## Stills

5. **Invented parts.** Omni and GPT added parts that aren't in the product: a carbon-bead cartridge in the Catit, a tall gooseneck spout on the AquaOne, a second dish, a second pump. Cost: about 10 clips. Rule: the inside always copies the approved see-through still (Catit: H2 v2), attached as the start frame, end frame or reference. Prompts never say "flows from the spout", because the model builds a spout to match the words.
6. **The wrong product Element.** The `aquaone-v2` Elements draw the two tanks about the same size, but the real left tank is clearly larger. Cost: the first AquaOne cards were discarded. Rule: B422 used only the original `purestream-aquaone-*` renders, plus Adi's marked-up photo. The v2 Elements wait for a retune (T-025).
7. **A dirty filter copied the photo's shape.** Asked to copy the colouring of Adi's real moulded-filter photo, v3 copied that filter's shape, which is another brand. Cost: 4 takes. Rule: when a photo is a colour reference, make the still as an edit of the right object and copy only the colouring.
8. **The filter floated away from its holder.** Cost: 2 takes of B3b. Rule: the Catit filter always sits pressed up into its holder under the green dish, with no gap. Check every frame.
9. **A tongue in the wrong place.** The B4 cat licked a petal, then a still put her tongue in a falling stream, which reads as water spraying out of her tongue. Cost: 4 stills. Rule: a cat drinks from the bowl's water surface, never a petal or a falling stream.

## Videos

10. **Loose slime can't move on Omni.** Asked to make the wisps drift, Omni turned them into thick billowing smoke. Thin strands in a still turned into violet lightning once the camera moved. Cost: about 10 clips across rounds 7 to 9. Rule: wisps hold still and the camera supplies the motion. Separate objects (hairs, crumbs, spiky bacteria) can move. Moving shots that aren't about the slime start from stills with clear water.
11. **Arrows redrawn by a moving camera.** On every B6 take with an orbit or a swoop, Omni redrew the arrows, some with two heads. Cost: 4 clips. Rule: arrows only go in locked-camera shots. A moving shot is made without arrows, and the arrows are added in the edit (shared rule 2).
12. **Omni turned the impeller in a close-up.** On B4 idea 10's pump macro, both Omni takes turned or reshaped the blades, even when the prompt said they were frozen. Seedance 2.5 held them still. Cost: 2 clips. Rule: close-ups of parts that must not move go to Seedance.
13. **A toothbrush with two heads.** H2a shot 2's brush grew a second set of bristles. Cost: 1 clip. Rule: the toothbrush has one head of bristles, and its last second is checked frame by frame.

## Process

14. **Board notes were missed.** At one check, four notes from round 9 weren't read (B4 shot 1, B4 shot 2, H1a shot 1, H1b shot 1), and Adi had to ask again. Cost: a delay of one round. Rule: at every check, read every card changed since the last check (`updated_by_adi`), not only the cards just posted.
15. **A card posted with no version.** A card with `versions: []` greys out Approve, so Adi couldn't approve it. Cost: one round-trip. Rule: every card carries at least one version (its start still, or a frame of the clip).
16. **An approved clip marked as failed.** H3 prequel shot b was marked as failing on smoke curls, but Adi approved it, and it wasn't filed until he asked. Cost: a delay. Rule: the board's status is Adi's, so an approved card is filed in `broll-in-order` and `New Clips` whatever the check said.
17. **Script lines with no shot.** Blocks needed extra shots late (the B5 prequel, the closing-line POV, the H1b new cat, the vet table), because the frame round didn't map every line. Cost: late rounds 8 and 10. Rule: before the frame round, every script line is mapped to a frame, a reused frame or a talking clip (shared rule 4).
