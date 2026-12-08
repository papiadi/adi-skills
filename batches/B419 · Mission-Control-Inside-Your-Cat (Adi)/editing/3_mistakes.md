# B419 · Mistakes and the rules they left

> **How it works:** Everything that slowed delivery, added re-makes or cost extra credits, with the rule that now stops it. Claude reads this before a similar batch, and a mistake that repeats moves up to the shared `rules.md`.

This file is mainly for Claude. Before every batch, the skill reads it and checks each prompt against these rules before anything is generated, so no mistake is made twice. Editors read it to stay aware; the few rules an editor has to act on themselves are repeated in `2_guideline.md`.

Each entry gives what went wrong, what it cost, and the rule that now prevents it. "Cost" is the extra generations it took.

## Stills

1. **Name cards on the workers' backs.** In wide shots from behind the desk (1A, 1B, 1C, 14, 18), the model put the name card wherever a worker was visible, including on their backs. Cost: 5 frames re-made. Rule: a wide from behind carries a SEEN FROM BEHIND lock (plain shirt backs, no card) in place of the name-card line.
2. **Blank name cards.** With two or more workers, or a worker in an action pose, the card sometimes came out blank. Cost: 5 frames. Rule: spell each worker's card text in the scene line ("BLADDER's card reads BLADDER").
3. **A black glowing background on the steel-tray close-up**, the third time across batches. Cost: 1 frame. Rule: always name the background ("plain flat magenta, never black, no glow").
4. **Walking towards the camera instead of away.** "Wide from behind her" still drew KIDNEYS facing us. Cost: 1 frame. Rule: say the direction outright ("she walks AWAY from the camera, her back to us").
5. **A product on a screen drawn from words.** The fountain on Mom's TV came out as a black box because it wasn't tagged. Cost: 1 frame. Rule: tag the Element even for an object that only appears on a screen.
6. **An edit removed the wrong worker.** "Remove KIDNEYS" removed NOSE. Cost: 2 takes. Rule: when removing one of several similar characters, name each from left to right and say which position goes.
7. **Smiling start stills.** The approved talking stills smiled, so every clip about sickness drifted back to a smile. Cost: 13 clips re-made. Rule: every acting prompt in the problem half carries an EMOTION LOCK ("from the very first moment the expression is worried / sad / exhausted and stays; never smiles"). The product half stays positive.
8. **A goofy face.** "Happy, drinking" gave a goggle-eyed cat with its tongue out. Cost: 2 edits. Rule: write content as calm ("eyes softly closed, small tongue touching the water"), never just "happy".
9. **The product interior kept coming out wrong** (the AquaOne cutaway, B13: ledge, spout, pump position, a pipe that showed). Cost: 7 versions. Rule: once the editor marks up a picture, copy their picture and change only what they marked. Lock any part they called wrong to its reference in words ("the base and spout exactly as in the reference, no extra ledge").
10. **The filter went on the lid.** B5 showed Mom pressing the filter onto the Catit's lid; on the real fountain it sits in a spoked holder inside the tank, below the rim. Cost: 2 stills and 4 videos. Rule: before drawing how a real product works, look at its real parts (the shared `catit-flower-fountain-*` Elements) and describe the part by where it really is.
11. **Contradicting locks in one prompt.** The tray block said "no water pours from the spout" while another line said the spout pours. Rule: a still describes one moment; motion such as a pouring spout belongs only in the video prompt.
12. **A missing beat.** The frame list dropped the brief's bridge lines and implied beats ("so drink", "the whole room cheers"). Rule: before the frame round, check every line of the brief, including bridges, sound cues and reactions, and map each to a still, a reused still or a talking line.

## Videos

13. **Voice-reference clips were refused.** Attaching a talking clip as a voice reference made the safety filter refuse 15 of 20 jobs. Rule: don't attach voice clips. Lock a voice by cloning the approved clip's voice (`create_voice_from_confirmed_audio`) and running `voice_change` on every other clip of that character. B419 locked THIRST (from B4) and BLADDER (from B6) this way.
14. **Water from nowhere.** B12 grew a tap, then a stream falling from above. Cost: 2 clips. Rule: a WATER LOCK names the only source ("water comes only from the cup-shaped spout; no tap, faucet or other stream").
15. **A hidden part reappeared in motion.** The pump's pipe grew up to the lid during the B13 clip. Cost: 3 clips. Rule: a GAP LOCK names the empty space ("the band between the water surface and the lid stays empty; nothing connects the pump to the lid").
16. **A line cut off.** "All fresh" was lost in a 4-second clip. Cost: 2 clips. Rule: give a talking clip about 1.5 s more than its line needs (6 s minimum), write "finishing every word well before the clip ends", and check with `ffmpeg -af silencedetect` that the clip ends on silence.
17. **Music under the voices.** Omni added a music bed even when told not to. Rule: "no music" on every prompt. If one slips through on a good take, don't re-make it: split the stems (`separate_stems`) and put the vocals back on the original picture.
18. **Approved shots with no video.** Three approved stills (the B3 loop, the H1B bridge, the B2 hallway) never got a clip until the editor noticed. Rule: at every check, list approved shot cards with no video and make them.
19. **A graphic drawn by the model.** The loop arrows in B3 came out as three arrows instead of two. Rule: graphics are added in the edit. Animate the arrow-free still, then spin the song ads' arrow graphic on with ffmpeg.
20. **Everyone reacted at once.** The look-up beat had all four workers react together. Rule: stagger reactions by name and order ("BLADDER first, slowly; a beat later THIRST…").

## Delivery

21. **Clip names didn't say where they go.** The editor had to watch every clip to place it. Rule: deliver a `broll-in-order` folder with names like `B419 B03.2 - THIRST talks - Why does the water smell.mp4`, numbered in script order. Copy the files; never rename the originals, because the editor's project may already link to them.
