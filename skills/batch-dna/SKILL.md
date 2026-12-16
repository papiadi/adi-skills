---
name: batch-dna
description: (Beta) Save every finished ad batch as a record on this computer (brief, how it was made, every prompt, the references with their Higgsfield Element ids, the mistakes and what they cost, the credit log, how many revision rounds it took and what each one changed) and keep one shared rules file of mistakes that repeat, so Claude reads them before the next batch and doesn't make the same mistake twice. Use when the editor types /batch-dna, says a batch is finished or delivered, asks how many revisions a batch had or what they were for, or starts a new batch (read the rules first).
---

# /batch-dna (beta)

Every finished batch leaves a record. Before the next batch, Claude reads the shared rules and the past mistakes that fit it, so each batch starts from what worked and from what went wrong. Every record is saved to the team's private GitHub repo, so every editor reads the same past batches and the same shared rules.

The team repo's `batches/B419 · Mission-Control-Inside-Your-Cat (Adi)/` (made by hand) and `batches/B422 · Where-The-Slime-Actually-Goes (Adi)/` (made by this skill) are full records of real batches. Copy their layout and their level of detail. The repo's `rules.md` holds the team's shared rules; `rules_seed.md` here is only a fallback copy.

## Where the records live

All records live in one private team repo on GitHub: **https://github.com/PureStream-Company/Creative-Engine**. It already holds B419 (a 2D cartoon dialogue ad), B420 (a rough clay story) and B422 (a photoreal 3D cutaway demo). Read them as the examples to copy. `example/B419/` in this folder is an offline copy of B419.

Read `settings.json` in this skill folder (`{"repo": "https://github.com/PureStream-Company/Creative-Engine", "dna_folder": "...", "editor": "..."}`). If it is missing, or `dna_folder` has no clone of the repo:
1. Ask once for the editor's name.
2. Clone the repo with `gh repo clone PureStream-Company/Creative-Engine ~/batch-dna` (or `git clone`). If the clone is refused, the editor hasn't been given access yet: tell them to ask Victoria or Adi to add their GitHub username to the repo, and stop.
3. Write `settings.json` with the repo, `dna_folder` = the clone, and the editor's name.

Before every read, `git checkout main && git pull --ff-only` in `dna_folder`. A save pushes the batch's record straight to `main`; only changes to the shared `rules.md` go to a pull request that Adi merges (see the end of the save). Never force-push.

## /batch-dna read (at the start of every batch)

Run this before writing any prompt for a new batch, whether it is asked for or not, when a new batch brief arrives.

1. Read `<dna_folder>/rules.md` and keep only the rules whose "Applies to" matches this batch (its format, look, model or product).
2. Read `3_mistakes.md` of the past batches with the same format or look (look at each record's `1_overview.md` to find them). B422 also has `video_rules.md`, the rules every 3D product clip was checked against.
3. Tell the editor in a few sentences which rules apply and how the prompts will follow them, then follow them in every prompt.

## /batch-dna save <batch> (when a batch is finished)

Gather from the batch folder (the /batch-gen board state, `prompts.md`, the credit log, the Element ids) and from this chat. Write `<dna_folder>/batches/<batch> · <Name-From-The-Brief> (<editor>)/` (the batch code and name exactly as the brief names them, then the editor from `settings.json` in brackets, for example `B420 · It-Was-Never-Your-Cleaning (Adi)`), with the same layout as the B419 and B422 records. **The folder may already exist:** the strategy side (Leo's Claude) makes `<batch> · <Name>/strategy/` at the brief, without an editor. Look for a folder starting with `<batch> ·`; if there is one, use it, and if its name has no editor, rename it with `git mv` to add ` (<editor>)`. Never make a second folder for the same batch, and never write in `strategy/` except to add `brief.md` when it is missing:

- `strategy/brief.md`: the script and brief, word for word.
- `editing/1_overview.md`: one page on the batch, in the B419 and B422 format: a table with **Status** (the review card, or launched), **Ad names**, **Delivered**, **References**, **Cost** (credits and dollars), **Re-makes**, **Mistakes** and **Brief**; a flowchart of how it was made; the hooks; the four costliest mistakes; the files.
- `editing/2_guideline.md`: for the editor: how it was made, the principles to keep, every shot in order.
- `editing/prompts/all_prompts.md`: every prompt sent, by round. Mark the version that was approved for each shot.
- `editing/anchors/`: one card for each look, character, location and product, each with its Higgsfield Element id.
- `editing/3_mistakes.md`: what went wrong, what it cost, and the rule that now prevents it. A mistake counts only if it slowed delivery, added revisions or regenerations, or cost extra credits.
- `editing/4_log.csv`: the batch's credit log (`date,editor,batch,shot,model,reason,credits,cost_usd`), with the dollar cost on every row and a TOTAL row. One credit is about $0.065 (B419's rate); say so if a price is estimated.
- `editing/5_verdict.md`: the day-14 verdict, left blank as "Not yet" with the editing-side note (credits, re-makes) filled in. The strategist's verdict, spend, ROAS and learning are copied in from the card 14 days after the first spend.

- `editing/6_revisions.md`: every revision round in Frame.io, what it changed and the notes behind it. The script makes it, and puts the video in the table at the top of the repo's README: follow `/batch-dna revisions` below.

Every `.md` file starts with its heading and then one short line, `> **How it works:** …`, saying in plain words what the file is and how it's used. Copy the wording from the same file in an existing record (for example the verdict's: "How the ads did. Fourteen days after the first spend, the strategist's verdict (one of six labels), the spend, the ROAS and the learning are copied here from the ClickUp card. Until then it says "Not yet". The editing side (credits, re-makes) is filled in when the batch is saved.").

Images are never copied into the record. They go in Frame.io (Ads Review › 5. batch-dna › one folder per batch), and the record links them. Where they aren't in Frame.io yet, link where they already live (the batch folder on disk or Drive) and say so in `1_overview.md`.

**Post the record.** From an up-to-date `main`, commit only the batch's folder and `README.md` ("<batch> record"), `git pull --rebase`, and `git push` to `main`. No review: the record is the editor's own, and it reaches everyone on their next pull. If the push is refused (no access yet), keep the commit and tell the editor to ask Victoria or Adi for access.

Then suggest changes to the shared rules. They are the one file every editor's Claude reads before every batch, so they get Adi's quick look:

1. Compare this batch's `3_mistakes.md` with `rules.md`.
2. If a mistake is already a rule, the change is: add this batch to "Seen in" and raise "Times".
3. If a mistake is new and could happen in another batch, list it for the editor with a one-sentence reason; it is suggested only when they say yes.
4. **If there is any change, open a small PR for it.** From `main`, make a branch `rules/<batch>`, change only `rules.md`, push the branch, and open a PR with `gh pr create --base main --title "<batch>: suggested rule changes"`. The PR body lists each change (a count raised, or a new rule with its one-sentence reason and the batches it was seen in). Adi merges it or says no. If nothing changes, there is no PR.
5. Report the record's link on GitHub, the totals, and the rules PR link (or "no rule changes").

## /batch-dna revisions <batch> (part of every save, and again after each new version)

Counts a batch's revision rounds in Frame.io and says what each one changed. One round is one new version in Frame.io after the first. Every video then has one row in the table at the top of the repo's README, the first thing anyone sees there. `revisions.py` in this folder does the counting. It works for any editor's batch, on any computer with the Frame.io connector. B429 stands for the batch you were asked about. On Windows, type `python` for `python3`. Pull the records repo first.

1. **Read Frame.io.** Run `python3 <this folder>/revisions.py frame B429`. It names the Frame.io reads that are still missing. Make exactly those with the Frame.io connector (account `8f0559a1-e7b7-43c2-a500-d882ff4e1e8e`, Ky's Account), reading only, and run it again until it prints the rounds with their notes (it prints them at once when everything was read in the last 12 hours). If a printed video isn't an export of the ad, pass its id with `--ignore` when saving. If the connector is missing or refused, tell the editor what is missing and skip this section.
2. **Save.** Run `python3 <this folder>/revisions.py save B429 --round 1="…" --round 2="…"`, with one short line for each round: what it changed in the ad, in a few plain words anyone on the team understands, such as "New song, with real rhymes and pauses."
   - Take it from the notes and from what was really done (this chat, or the batch's `1_overview.md` and `3_mistakes.md`). Leave out anything a note asked for that wasn't done.
   - A note can be only a link to a video; use the batch's record then.
   - A video whose old version was deleted in Frame.io isn't counted, because the notes went with it. The script says so, saves nothing for it, and its row says "not counted". Don't work around it.
   - The general change only, never a list of every small step. Two real changes can share the line.
   - The script saves nothing until every round has its line. Earlier lines are remembered, so a later run only needs the new round.

   It writes `editing/6_revisions.md` (the rounds with their notes) and `6_revisions.json`, and updates the table in `README.md`. Never edit the table by hand.
3. **Post it** with the record: `git add` the batch's two `6_revisions` files and `README.md`, commit ("<batch> revisions"), `git pull --rebase`, `git push`. If `README.md` conflicts, run `git checkout --ours README.md` (during a rebase that is GitHub's version), then `python3 <this folder>/revisions.py table`, `git add README.md` and `git rebase --continue`.
4. **Tell the editor** how many rounds there were and the line for each, and ask them to correct any that is wrong.

If a video isn't counted because its old version was deleted, tell the editor once: drag the new file onto the old one instead, and Frame.io keeps both as versions with their notes.

## Beta limits

The record is written by Claude from the batch files and the chat, so check `3_mistakes.md` and `1_overview.md` before you trust them. The full version (reading the finished ad itself, scene skeletons, the shared team repo) comes later.
