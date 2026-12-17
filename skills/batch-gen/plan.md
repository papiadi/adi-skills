# Stage 1 · Plan, sound and references

**Done when** the voiceover or song is approved and every line has its time in it, every line has a prompt and a starting point, the settings are agreed, every person, place and product has an approved picture saved as an Element, and the checker knows what has to look right.

## Before a prompt is written
- **Inputs:** the batch's `prompts.md` (`/prompter` writes one) and every reference image. Ask for all that is missing in one message.
- **The past:** run `gate.py open "<batch folder>"`, then `/batch-dna read` for the shared rules and the closest batch's mistakes (without that skill: `rules.md` and that batch's `3_mistakes.md`, where the editor keeps them). Write the script to `lines.json`, one entry per line as it is said or sung (the format is at the top of `lines.py`), and run `line_match.py --lines lines.json --batch "<batch folder>"`. It writes `reuse.json`; nothing can be made without it. It matches by words, so look at each shot it found and drop what doesn't fit. The settled looks it and the rules name go into `state.md`, with the Elements to tag.
- **Show one table** of every line: **green** when an earlier approved shot fits (which batch, which shot, what it shows), **new** when none does.
- **A green line starts from the approved shot itself:** its still, its prompt (`img` and `vid` in `reuse.json`, or the record's `prompts/all_prompts.md`) and its framing, with only the new look or cast changed. Never write it again from the words alone.
- **Every prompt to the end of the batch** is in `prompts.md` before a stage starts: stills, clips and talking heads (HeyGen), each tied to the still it starts from.

## The sound
The voiceover or song is made and approved before any reference, still or clip, because every picture is made for one line of it.
- **Ask in the settings message** who says or sings each part, with your proposal for each voice (age, pitch, manner, accent), and what it will cost.
- **Make it** with the editor's ElevenLabs connection (a voiceover) or Suno connection (a song). With neither, or when the editor has one already, they give you the finished file. **A voiceover is one file**, `<batch>-vo.mp3`: one take of every hook in order and then the body, silences trimmed, 0.5 s between sections, also copied to the batch's SSD `vo` folder. A song with several hooks needs a recording for each ad, with only its hook changed.
- **Ask before a Suno download**: it uses one of the month's download credits. Listening on suno.com is free, so the editor picks the take there first.
- **Several singers in one song:** Suno doesn't keep them apart in one take. Make the whole song with one of them, then a cover of that recording for each of the others ("exact same melody, same tempo, same timing as the source"; words such as "calm" or "gentle" slow it down). Then cut the verses together where a section starts.
- **Find the lines in it:** `lines.py time "<batch folder>" --ad 1A --sound <file>`, once for each recording. A voiceover file holds them all: `--ad 1A,1B,1C`. Deal with every LOOK it prints before the editor hears it: a line that wasn't sung, words that aren't in the script, a long stretch without words.
- **Put it on the page** (below): publish each `sound/<name>.mp3` as a file of the page, next to `index.html` (an uploaded asset can't be sound). Then one card with `page: "sound"`, `order` 0, `label` "Song" or "Voiceover", `status: "review"` and `versions: [{change, takes}]`, with `takes` from `page_lines.json`.
- **On their yes:** `gate.py sound "<batch folder>" --said "<their words>"`. An ad with no words: `gate.py sound --none "<why>"`.
- **Made again later:** `lines.py time` and `lines.py page` again, publish the new file and take the old one off, and write the lines' new `sound`, `t0` and `t1`. The cards keep their approvals, and the editor says yes to the new sound.

## One card per line
- `lines.py page "<batch folder>"` writes `page_lines.json` and prints what each line starts with: one clip, or two when the line is longer than 4 s, with the words each covers and the seconds it has to fill. Write its `lines` to the page as they are. A line with no picture yet shows as an empty card that already plays.
- Every clip is made for the words it covers, and is at least as long as the seconds it has to fill in the longest recording.
- The editor asks for another clip or drops one on the page. Never add or leave out a clip without them.

## What has to match
The checker compares every still and clip with these pictures. Work from them too: tag them, or paste their pixels in where a model keeps getting the thing wrong.
- **The real picture of every product the batch shows**, before the first still: `gate.py match "<batch folder>" --name "AquaOne" --file <photo> --what "shape, parts, colours, proportions" --real`. If the batch shows no product: `--none "<why>"`.
- **Anything the editor says is right**, in chat or in a note, at any stage: a fountain, one part of it, a prop, the look on a character's face. Add the approved still, or the clip with `--at <seconds>` for one moment. Put their words in `--said` and what to compare in `--what` ("the worried eyes and the closed mouth"). The same `--name` again adds a picture to the same thing. When a note changes the thing itself, the note wins: drop the old picture (`--drop`) and add the new one once it is approved.

## Settings
Read `presets.md` (what recent batches used) and `prompts.md` first; where cards differ, each card wins. Send one message: a short table of what you read, asking only about what is missing or contradicts itself, with your recommendation (cartoon or illustrated → GPT Image 2.6; real life, UGC or phone-filmed → Nano Banana Pro). It covers, for stills, the models, images per model, aspect ratio and resolution; for clips, the models (hooks can differ from the body), resolution, length (Omni Flash 1.2 makes 3 s at the shortest, Seedance 4 s) and the sound of the clips themselves. Save them as a row in `presets.md` and in each card's `video_settings`.

## Elements
- Every reference image becomes an Element named `<batch>-<short description>` (`b405-steel-fountain`), unless it exists already (`elements_search`). `media_upload`, then `fetch.py put <file> "<upload_url>" <content type>` (must print 200), `media_confirm`, `elements_create`.
- Prompts tag it as `<<<element_id>>>`, and `prompts.md` uses exactly the Elements' names. Only `completed` Elements work. Show the table (picture → Element → prompts that use it). A name with no picture and no Element: ask, or make it in the reference round.

## The review page
- Copy `review_page.html` into the batch's folder, change only its `<title>` to "<batch> Still Review", and publish it with `capabilities: {db: {}, user: {}, assets: {}, downloads: true, dictation: {}}`. Set `meta/batch` to `{batch, title, subtitle}`.
- Register it, or no card can be written: `gate.py open "<batch folder>" --board <page id> --url <page link>`.
- Without the Artifact tool, the `claude-artifacts` tools do the same (`publish_files`, `declare_capabilities`, `upload_asset`, `db_write`).

## The reference round
After the sound is approved. Make one when the same people and places come back across clips (song ad, short drama, persona story) or `prompts.md` has reference cards. Make only what has no Element yet. A frame whose references aren't approved is never generated.
- **It covers everything the script needs, in the first round:** the cast; the main room from several angles (wide, close on the work spot, the reverse, the floor where the pet is); each other room, with an empty spot for props; every product in its normal look from the angles the shots need; the see-through version when its inside is shown; the slime or dirt look, built on the last approved one.
- **Places outside the home get their own references, and every pet-health batch gets 1 or 2 of a vet clinic** (the room wide, the exam table close). A frame set elsewhere never gets a home room attached, not even "for the look": the model copies the room. Say "NOT a home, NOT a kitchen".
- **Cards:** `label` "E1 · char-cat", "E2 · scene-kitchen" in board order, `line` "Character reference · char-cat", `page: "references"`, `order` below every frame.
- An edit of a reference (its night version) waits until the reference is approved.
- **Approved:** `elements_create` from the version's `job` (type `image_job`), a copy at `references/<id>.png`, and a row in `references/references.md` (id, Element id, job, date).

## Prompts overview
One page with every prompt of the next round, exactly as it will be sent. It costs nothing. Make it on `/batch-gen overview`, and offer it before a round of 10 or more prompts. Write `overview/plan.json` (format at the top of `overview.py`), run `overview.py <plan.json> <batch folder>/overview`, and publish `overview/index.html` with its `img/` as "<batch> · Prompts overview, before generation", always at the same link. Give the link with the round's price (SKILL.md, "Where you stop and ask") and: "Nothing is generated until you say go. Tell me what to change." Generate only after the editor says go.
