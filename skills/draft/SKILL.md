---
name: draft
description: Make a rough cut of a batch (its clips in order on the song or voiceover) and put it on a private board where the editor comments at any second, draws, types on the picture and pastes images, like Frame.io; on "check", read every comment, apply it and put the new cut on the same board. Use when the editor types /draft, asks for a rough cut, a draft or "your own version" of an ad, or says "check" or "check comments" while a draft is up.
---

# /draft

> **On an editor's computer:** "Adi" in the steps below means the editor you are working with: they get the board, comment on it and say "check". Ask once where this editor keeps the batch's clips and finished renders, and use those folders wherever the steps name Adi's SSD. It needs ffmpeg 7 or newer; on Windows type `python` for `python3`. With the Artifact and ArtifactData tools in place of claude-artifacts, use them the way `/batch-gen` does. Where `/batch-gen` has its own rough-cut section, use this skill instead. Skip the last section: the page and the script are changed by Adi, so send ideas to Adi.

**Every rough cut goes on a board, never only to a file** (Adi, B429 2026-12-15: "do u think we can make a board whenever we're making a rough draft like that one"). One board per batch: a new cut replaces the video on it, and the old comments stay listed under the cut they were written on.

This folder holds `draft.py` (builds the cut, its board copy and check sheets; shows the moment a comment is about), `draft_page.html` (the board) and two tests. It needs Python, ffmpeg and the claude-artifacts tools. Every reply while a draft is up ends with the board's link.

## 1. Gather
- The batch's approved clips in script order, the song or voiceover, and where each line falls on it. Time the lines by transcribing the track, then give each shot the stretch its line needs. Read the batch's latest cut sheet, retime note or `roughcut/` plan first, and reuse its times. When the batch has a `times.json`, its lines are timed already and every clip has its place: `/batch-gen`'s `lines.py cut "<batch folder>" --ad 1A` writes the plan (its `finish.md`, "Rough cut").
- Every clip is muted; only the track plays. A hook or a part Adi says to keep comes straight from his own export, picture and sound.
- A clip too short for its slot: look for a longer original of it before holding a frame or re-making it.
- Files in the batch's SSD folders may be linked in Adi's Premiere project: never rename, move, trim or replace them. New or changed clips go in a new subfolder.

## 2. Make
Write `<batch>/roughcut/plan_cut<N>.json` (format at the top of `draft.py`) and run `python3 draft.py make <plan> <batch>/roughcut/out/cut<N>`. Deal with every line it prints starting with LOOK, and read every `sheet_NN.jpg`: wrong clip for the line, a shot that stands still, a jump, two neighbours that look alike. On a re-cut, also compare the shots nobody asked to change with the last cut: they must be identical. Fix faults before Adi gets the link.

## 3. Put it up
**First cut of a batch:** copy `draft_page.html` to `<batch>/roughcut/index.html`, change only its `<title>` to "<batch> Rough Cut Review", publish it with `publish_files`, then `declare_capabilities` with `{assets, db, dictation, user}`, all `{}`. Write the link in the batch's notes. **Later cuts:** same board. If its `index.html` is older than `draft_page.html`, publish the new page first, with the title kept.

Upload `board.mp4` with `upload_asset`. Read `comments` again, in case Adi wrote more while you worked. Then write `meta/cut` pinned to its version: `{title, subtitle, video, version, cuts}`. `version` goes up by one, `cuts` is `cuts.json`, and `subtitle` says what changed. When the shots and times are the same (captions added, say), merge the other fields and leave `cuts` out. Save the full-quality `cut.mp4` under a new name in the batch's `non sub` renders folder, or in `sub` with captions. Never overwrite a file there.

## 4. On "check"
1. List `comments` and take every one whose `done` is false, whatever cut it is on. Each has `t` (seconds), `card` and `label` (the shot on screen), `text`, `cut`, and sometimes `drawing {id, url}` and `imgs [{id, url, name}]`.
2. See what Adi saw. Save each drawing and image with `read_asset`, then run `draft.py moment <that cut's cut.mp4> <t> <out.jpg> [--marks <drawing.png>]` and look at it. It shows the frame Adi stopped on with the drawing on it, between the frames half a second before and after. A comment near a cut may be about the shot on either side: the words decide, not only `card`.
3. Read all the comments together before changing anything. Two can describe one change, and moving one shot's edge moves its neighbour's.
4. Apply them. A note changes only what it names. A change of timing, a trim, a zoom or a fade is done here for free. A shot that has to be re-made follows `/batch-gen`'s rules: account check, locks, recheck, credit log.
5. Make the next cut (steps 2 and 3), then set `done: true` on each comment, with a `reply` of one or two plain sentences saying what was done and in which cut. A comment you can't apply stays open, with a `reply` saying why or asking the one question.
6. Tell Adi what changed, the credits spent, and the link.

Captions go on last, with `/caption`, after the picture is settled; the captioned version is the next cut on the same board.

## Changing the page or the script
Change the master in `asset-generation/draft/`, run `python3 test_draft.py` and `python3 test_page.py <a board.mp4> <its cuts.json>` (it uses the page in a hidden Chrome with real mouse, keyboard and paste), copy the folder to `~/.claude/skills/draft/`, then republish the page on each live board. Adi's corrections go into this file at the step they belong to, with the date and the batch.
