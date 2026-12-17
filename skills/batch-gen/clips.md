# Stage 3 · Clips

**Done when** every shot that needs a clip has one the editor approved. A good clip moves at real speed, does what the line says from its first frame to its last, keeps every face, product and board the way the still has them, and holds the line's mood.

## One scene first
Make the scene with the hardest look: the main character, the product, and a sung line if there is one. Say which one and why in one line. When it has passed, ask one question with the link: "Scene <name> is done. Is this how the whole ad should look and move? The rest is <n> clips, about <X> credits, up to <Y> with re-makes. Go?" On their yes: `gate.py scene-yes "<batch folder>" --said "<their words>" --credits <Y>`, and put what they liked and changed into every later prompt.

## What makes a clip go wrong
- **Slow motion.** Never write "slow" or "slowly" in a video prompt. Write "natural real-time speed, never slow motion".
- **A smile on a sad line.** A smiling start drifts every clip back to a smile. Lock the mood: "from the very first moment the expression changes to <mood> and stays; never smiles: no grin, no smirk, corners of the mouth down".
- **Mouths moving on b-roll.** Never quote the script line in a clip where nobody speaks: Omni makes them say it, and it adds sound even when told to be silent. Write "no one talks: every mouth stays closed or still, no lip movement, no speech, no singing".
- **Faces and boards that drift.** Name each character's fur, eyes, hair and clothes and say they stay the same. A board, drawing or illustration stays a flat still picture that never animates, glows or redraws.
- **A still camera.** One steady push-in by default, unless the shot has its own named move.
- **A prompt that contradicts its still.** When a re-make changed the still (text on a screen, a prop gone), change the video prompt too.
- **Something that has to happen and doesn't** (germs go in, a lid closes). Start from a still where it hasn't begun, draw the end as a second still, and run the clip between the two. Germs already on the tongue can only fall off it.
- **A restyle of an approved batch** reuses the prompt behind each approved clip (its job on the old page), not the first draft in `prompts.md`. Only the look lines change.

A clip fills its own words of the line (`lines.py page` prints the seconds). Start each clip from the picked image's `job` as `start_image`. The card's note goes in word for word.

## Someone talks
- About 1.5 s more than the line needs, at least 6 s, with "finishing every word well before the clip ends". Sound running into the last frame means the line was cut off.
- **One person, one voice:** pass their first approved talking clip as `video_references` on every later one, to match look, voice and room sound but not the action. Omni Flash's safety filter refuses most of those, so for Omni write one fixed VOICE LOCK line per character (gender, age, pitch, manner, and the accent by place: "General American, from Columbus, Ohio; never British") and start from their still. A short line said alone can come back British or Australian, and a voice changer keeps that accent: have them say it as the last line of a longer rant and cut it out (cut from the middle, it sounds unfinished). Have a model that can hear judge a talking clip against an approved one before it goes on the page (with an ElevenLabs connector, a flow whose `llm` node runs Gemini and reads the video on its `reference_video` port; without one, ask the editor to listen). For an identical voice, clone the approved clip's sound (`create_voice_from_confirmed_audio`, 10 s or more of speech; loop a short line) and run `voice_change` (`voice_type: element`) on the others.

## Someone sings, or speaks to the track
- Cut its piece of the track from the line's `t0` and `t1` in `times.json`.
- It is a lip-sync to the track (MiniMax H3), never a silent clip. Add it with `--sung`: the checker gets a row for every word it hears.
- Cut it about 2 s past the last word, so it reaches the next shot (a 5.2 s take holds that tail). If the song has words in that tail, the take sings them too: a word over a closed mouth reads as a fault.
- Put the real song back in, because H3 makes up sound in silent parts, and end it at the last word sung.
- "Make it longer" means more of the same take at the end, never a new start.

## The card
- Save with `-movflags +faststart` before adding it to the gate, or the page may not show it.
- After the pass: `video {url, job, from: pick}`, `needs_clip: false`, `status: "video_ready"`. An approved still is not an approved clip. Never put the Higgsfield CDN link in `video.url`: the page plays only its own files (`/_blob/…`).
- **A card that already has a clip:** keep it in the same card. Add the current `video` to the end of `old_videos` (`[{url, job, from, what}]`, oldest first; `what` says in a few plain words how it differs), set the new `video` with its own `what`, and set `pick_video: ""`. Never a separate card for an earlier clip, and never one marked approved that the editor didn't approve. A second new take goes in `old_videos` too, after its pass, with `what` starting "also new".
- **"Asset storage is full":** a page holds 1 GB. Delete the oldest rejected clips, each its entry in `old_videos` and its file, once you have checked a copy exists on disk or as a Higgsfield job. Never a clip that is still approved. Upload stills as JPG, and tell the editor what went.
- **Two video models:** both clips go in the same document: one in `video`, the other in `old_videos`, each with its model in `what` ("also new, Seedance"). The editor goes back and forth with the arrows and approves one.
