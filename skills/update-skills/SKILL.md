---
name: update-skills
description: Get the latest versions of Adi's ad skills (/batch-gen, /prompter, /srt, /fountain-parts, /caption, /draft, /batch-dna) from https://github.com/papiadi/adi-skills. Shows what changed since your last update, asks before changing anything, and keeps every change you made yourself. Use when the editor types /update-skills, asks whether Adi's skills have updates, or wants to install one of them.
---

# /update-skills

Brings Adi's skills on this computer up to date with the team repo, **https://github.com/papiadi/adi-skills**. It never changes anything without the editor's yes, and it never removes something the editor added.

## 1. Get the latest
If `~/adi-skills` holds a clone, run `git -C ~/adi-skills pull`. If not, clone it: `gh repo clone papiadi/adi-skills ~/adi-skills` (or `git clone`). If GitHub refuses, the editor doesn't have access yet: tell them to send Adi their GitHub username, and stop.

## 2. What changed
Compare each skill in `~/adi-skills/skills/` with the editor's copy in `~/.claude/skills/` (`diff -r`, ignoring `settings.json`, `.venv` and `_backup-*`).
- **Up to date:** no differences. Say so in one line.
- **Updated by Adi:** say in plain words what's new, from the diff and from `git -C ~/adi-skills log` since the editor's last update (the date is in `~/.claude/skills/update-skills/last_update.txt`, if it exists). For example: "/prompter: AquaOne facts corrected from the owner's guide; PureStream now has its own brand file."
- **Changed by the editor:** list what they added or changed themselves. It stays.
- **New skill:** say what it does in one line, from the repo's README.
- **They use their own version instead** (a skill they told you is their equivalent, or one listed in `~/.claude/skills/update-skills/pairings.md`): list only what Adi's version gained that theirs doesn't have.

If nothing changed anywhere, say "Everything's up to date." and stop.

## 3. Ask
Show one short line per skill with a change and ask: "Which of these should I update?" Do only what they pick. If this is the first time (no `last_update.txt`), follow the full first install in `~/adi-skills/skills/INSTALL.md` instead, starting with its three questions.

## 4. Update what they picked
1. Back up each skill you're about to change to `~/.claude/skills/_backup-<today's date>/`.
2. Adi's version wins where he changed something; everything the editor added stays, in the right section. If their change and Adi's clash, keep theirs and list it for them.
3. For a skill where they use their own version, add only the pieces they approved into theirs, in its own style.
4. Never overwrite `settings.json`.
5. Write today's date to `~/.claude/skills/update-skills/last_update.txt`, and record any pairing they told you ("my /gen-batch is my /batch-gen") in `pairings.md` next to it, so the next update remembers it.

## 5. Report
What was updated, what of theirs was kept, any clashes for them to decide, and where the backup is. Run the skill's tests if it has them (see INSTALL.md's last step). Tell them to restart Claude Code if a skill was added.
