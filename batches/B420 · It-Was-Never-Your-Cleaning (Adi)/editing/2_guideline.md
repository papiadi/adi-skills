# B420 · It-Was-Never-Your-Cleaning · Editor guideline

> **How it works:** For the editor: how this batch was made, the principles to keep, and every shot in order. Read it before making a batch like this one.

B420 is the first rough handmade clay batch: a calm narrator, a clay mom and her tabby in a clay American home, a see-through Mogobaba that shows the water going round, then the AquaOne. It imitates DIRTS' clay-look story ad. Use it as the model for the next clay or stop-motion story. The script is in `../strategy/brief.md`.

## How the batch was made
1. **Watch the reference ad and pick ideas first.** The DIRTS ad was downloaded into the batch's `mats/example-ad/` and watched in full (23 cuts in 1:08, about one every 2.9 s). Then Claude gave 3 to 4 ideas per block next to the brief's own visual, and Adi picked one per block (`ideas.md` in the batch folder).
2. **References in three rounds.** Round 1 piloted the mom, the cat, the kitchen and the clay Mogobaba. Round 2 added every room and product state the script needs: more kitchen angles, a living room, a bedroom, a window nook, the Mogobaba from the side and the top, the see-through Mogobaba, the AquaOne and five slime looks. Round 3 restyled all of it, because the first look read as Pixar, not rough clay.
3. **The look in words from the reference's materials.** `LOOK_CLAY` (in `ref_prompts.py`) describes a photographed handmade clay set: fingerprints, pinholes, hairline cracks, walls and floors molded from clay, fabrics as stamped clay sheets, small simple eyes, "NOT Pixar". Every still carries it.
4. **One slime look.** Adi picked slime look E (E23) from five, built on B422's look D; every slime shot copies it.
5. **The AquaOne reference before its frames.** E17 took ten versions. The one that worked was a single clean edit of the closest-to-real first take (v1), not an edit of the edit before it.
6. **Frames as edits.** Every frame has an approved clay room as Image 1 and the cast and product as Elements. End states (B2C pink again, H3B's turn to see-through) are edits of the approved start still.
7. **The voiceover before the videos.** The Jennifer voice (ElevenLabs, 2 takes) was cut word-safe, and every clip is the length of its slice of the voiceover plus a 1.5 s handle.
8. **Videos on FLUX 3.** Round 1 made every card on both Omni and FLUX; FLUX won 23 of 26 cards on this look. Later rounds used FLUX only.
9. **Delivery.** Approved clips go into `broll` named `<code> <description> (B420).mp4`, with `, omni` added when both models of a clip were approved. The voiceover goes into `vo`. Captions are made with `/caption` on the final cut, then the three hooks are exported.

## Principles you have to keep in mind yourself
The AI checks most mistakes for you (see `3_mistakes.md`). These are the ones only the editor can catch:
- **Compare the first stills with the reference ad.** If the look reads as a CG cartoon instead of the reference's material, say so after the pilot, before the full round.
- **Check that every action makes sense.** A part someone is holding or cleaning can't also be in a running product on the counter.
- **Check product size and shape on the still,** not on the video. H2's oversized tank was approved as a still and cost two clips.
- **When a product drifts, send Claude back to the best early take.** "Take v1 and make one change" saved the AquaOne.
- **Notes change only what they name.** Say what to keep if a clip is mostly right.
- **Mark up pictures.** The AquaOne's divider, the hole and B12's divider line were only fixed by Adi's red and blue marks.
- **Check the AquaOne against the real product:** a plain front face, the clean tank at the back, the used tank at the front, lower and murky, the pump on the clean tank's floor, and a dry spout between refreshes.

## Every shot, in edit order
| File (in `broll`) | Shot |
|---|---|
| H1A | Filter change at the table |
| H1 extra | Confident pose in the hallway |
| H1B | Sick cat by the running fountain, omni |
| H1 bridge A | Old filters in the trash |
| H2 | Pink in the soap suds |
| H2 extra | Patting her sick cat at the table (and v2) |
| H2 bridge A | Circled calendar above the fountain |
| H3A | Fountain set down, cat smiles (and the omni version) |
| H3B | Cat drinks, turns see-through |
| H3 bridge C | Pink in the cat's water |
| B2A | Clean fountain set down |
| B2B | Clock spins (and the omni version) |
| B2C | Pink again |
| B3 | Bristles in the slime |
| B4 | New filter swap, hands |
| B5 | Squinting at the pump |
| B6 | Holds the see-through fountain |
| B7A | Crumb, hair and drool fall in |
| B7B | Hair caught, the rest slips past |
| B8 | The loop, red arrows |
| B9 | Tongue near the pink rim |
| B9 extra | See-through cat, glowing bladder |
| B9 extra | Vet visit |
| B9 extra | Mom alone on the sofa at night |
| B10 | The wooden divider |
| B11 | The AquaOne in her lap |
| B12 | Two tanks, on the counter |
| B13 | The clean water glows |
| B14 | The tray drains, then refills |
| B15 | On the footstool, the cat drinks |
| B16A | Rinsing the tray, the cat asleep |
| B16B | Emptying the used tank |
| B17 | Tongue in the clear water |
| B18 | Holding the AquaOne, room for the tag |

**Voiceover (in `vo`):** the 8 ElevenLabs originals and their rough cuts (H1, H2, H3 and BODY, takes 1 and 2), and the full files B420-FULL-vo-take1 and take2, each as original and rough cut (`-rc`).
