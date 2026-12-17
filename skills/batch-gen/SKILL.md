---
name: batch-gen
description: Mass-generate a whole batch of ad stills and clips from chat through the Higgsfield connector, reviewed on a private claude.ai page where the editor picks versions, sends notes, approves and queues videos; on "check", Claude re-makes noted stills and makes queued videos. Use when the editor types /batch-gen, wants a batch or clips made from chat instead of Canvas, or says "check" on a review page. `/batch-gen overview` shows every prompt of the next round on one page before anything is generated.
hooks:
  PreToolUse:
    - matcher: "^(Bash|PowerShell|Artifact|ArtifactData|mcp__claude-artifacts__(db_write|upload_asset)|mcp__.*__generate_(image|video)(_batch)?)$"
      hooks:
        - type: command
          shell: bash
          command: 'F="$HOME/.claude/skills/batch-gen/gate.py"; [ -f "$F" ] || exit 0; python3 -c "" 2>/dev/null && P=python3 || P=python; "$P" "$F" hook'
---

# /batch-gen

Turns a batch's script and prompts into approved stills and clips through the Higgsfield connector. The voiceover or song comes first, and every picture is made for one line of it. The editor reviews them on a private claude.ai page.

**Claude Code only.** If this session has no shell or file access (the Claude app or claude.ai), stop and say: "/batch-gen runs in Claude Code only. Open this batch in Claude Code and run it there."

## What done looks like
- The editor approved the voiceover or song before any picture was made.
- Every line of the script has a still, and as many clips as the editor wants, that show what the line says, in the batch's look, with the right product, people and mood.
- Nothing broken reaches the editor. A fresh helper that didn't make it has read its frames and passed it.
- A note is fixed for good: on its own card, and in everything made later when it holds for the whole batch.
- A line an earlier batch already shot starts from that approved shot.
- When every card is approved, the cut follows from the cards: which clip, how many, and when.
- The credits stay inside what the editor said yes to.

How to get there is yours: the model, the method, what to change after a fail, how often to try. These files hold only facts, the editor's standards and mistakes already paid for.

## Where you stop and ask
Only at these three. Decide everything else yourself.
1. **Before credits are spent.** "<What gets made>, about <X> credits. May I use up to <Y>, re-makes included?" Y is about half more than X. Say it with the link or the overview before that round, so the editor's "go" or "check" is the yes, and save it: `gate.py budget "<batch folder>" --credits <Y> --for "<what>" --said "<their words>"`. Inside it, re-make without asking. When it runs out, show the best try in chat with what is wrong, and ask whether to take it or how many more credits to use.
2. **After the first scene's clips,** one question for its look and the price of the rest (`clips.md`).
3. **Before anything that can't be undone or that other people see:** deleting the editor's files or Elements, sending something to a teammate, sharing a page.

**A still becomes a clip only after the editor approved that still.** A revised still wastes its clip.

## Read the stage's file when the stage starts, not before
| The editor | Stage | Read |
|---|---|---|
| starts a batch, or types `/batch-gen overview` | Plan, sound and references | `plan.md` |
| says go to the frames, or sends back stills | Stills | `stills.md` |
| types "check", or sends notes by voice | any | `check.md`, then the file of what has to be made |
| has approved stills and wants clips, or sends back clips | Clips | `clips.md` |
| has approved every clip | Files, rough cut, end | `finish.md` |

`why.md` says where a rule came from, for when one seems wrong for this batch. `SETUP.md` is the editor's one-time setup. The scripts (`gate.py`, `lines.py`, `fetch.py`, `recheck.py`, `line_match.py` with `lexicon.json`, `overview.py`, `roughcut.py`) explain themselves at the top of the file. Run them with `python3` on a Mac and `python` on Windows.

## Making anything
A hook refuses a generation that wasn't started, and an upload or a card for something that hasn't passed. Nothing can be started before the sound is approved (`gate.py sound`). Never edit its record, `checks.json`, by hand.
1. `gate.py start "<batch folder>" --kind ref|still|video --cards 9_1,9_2 --method "<model, and how>" --credits <their price>`, with `--n` when it takes more requests than cards and `--scene <block>` for clips. A card that answers a note gets `--note "9_1=<the editor's words, word for word>"`. A card that failed gets `--change "9_1=<what is different this time>"`.
2. Generate and download (`fetch.py get`). Every cut, paste, zoom and sound change happens now: the checker passes one exact file.
3. `gate.py add "<batch folder>" --card 9_1 --file <file> --job <job id> --line "<script line>"`, with `--sung` when someone sings or speaks on camera, `--ref` for an approved picture it must match, and `--ask` for anything else that must be true, as a yes or no question.
4. `gate.py work "<batch folder>"` prints one message per checker. Start a fresh general-purpose helper for each, all at once, with exactly that message (what they do is in `checker.md`). A helper that saw this chat, or is told how the clip was made, is not a checker.
5. Re-make what fails. Never argue with a fail or put it on the page. Only the editor overrules the checker: `gate.py accept --card 9_1 --said "<their words>"`.
6. Upload the same file and write the card. Then `gate.py link "<batch folder>"` prints the page link, or what still blocks it, with the small things to mention in one plain line each.

Send the link the moment it prints; the log and the copies come after. **Every reply during a batch ends with the page link on its own line**, except while new work is still being checked: then say what is being checked.

## The editor's words that last
- **A note that holds for the whole batch** ("she never smiles"): `gate.py look "<batch folder>" --say "<their words>"`, the moment it is given, with `--on still` or `--on video` when it is only about one. It goes into `state.md` and into every later prompt, and the checker asks about it on everything made after.
- **"Make it look like that one"**, about a product, a prop, a part of one or a face: `gate.py match` (`plan.md`, "What has to match").

## The chat
One chat per stage, starting from the batch's `state.md` (made from `state_template.md`). In a chat that was closed and opened again, load this skill again first: the hook goes off when a chat closes. When the stage is done or `gate.py link` says the chat is full (400,000 tokens, or it summarised itself), bring `state.md` up to date and give the editor the line for a new chat: `/batch-gen <batch folder>`.

## The Higgsfield account, before anything is spent
Use **only** the connection and workspace in `settings.json` (`{"higgsfield_server", "workspace", "editor"}`), even when another one is connected. Call its `list_workspaces` and show "Higgsfield: <server> · workspace <name> · <credits> credits." If another workspace is selected, spend nothing and say so. With no `settings.json` yet, show every Higgsfield connection with its workspaces and credits, ask which one pays and the editor's name, and save it (`settings.example.json` holds placeholders only).

## The log
One row per billed job in the batch's `log.csv`, written with Python's `csv`: `date,editor,batch,shot,model,reason,credits,cost_usd`. `shot` is the card, `reason` is `first` or `redo: <the note in a few words>`, `cost_usd` is credits × 0.065. It is the only true cost record, because a shared login mixes everyone's spending. About 0.75 credits per GPT still, 2 per Nano still, 14 per 3–6 s Omni Flash clip, 48 per 4 s Seedance 2.0 clip at 1080p. Say what a round cost in one line.
