# Install or update these skills (for Claude)

The editor asked you to install Adi's skills, or to update them. The latest versions are always in the `skills/` folder of **https://github.com/papiadi/batch-dna-test** (private; if it won't open, the editor asks Adi to add their GitHub username). The batch records are a different repo, Creative-Engine (step 5).

The editor may already have older versions of these skills, or skills of their own that do the same job in their own way. Their setup is theirs: **look first, propose, and change nothing until they say yes.**

## 1. Get the latest
If `~/adi-skills` holds a clone of the repo, run `git -C ~/adi-skills pull`. If not, clone it there: `gh repo clone papiadi/batch-dna-test ~/adi-skills` (or `git clone`). The skills are in `~/adi-skills/skills/`: batch-gen, prompter, srt, fountain-parts, caption, batch-dna.

## 2. Look at what they already have (read only)
Read every skill in `~/.claude/skills/` (each SKILL.md's name and description) and their `~/.claude/CLAUDE.md`. For each of Adi's skills, find one of these four cases:
- **Not there:** they have nothing like it.
- **Same skill, already current:** same name and no differences (`diff -r`, ignoring `settings.json`). Nothing to do; skip it.
- **Same skill, older:** same name, but it differs. List what's new in Adi's version and what they changed or added themselves.
- **A similar skill of their own:** a different name that does the same job (for example their own skill for generating a batch's stills and clips next to /batch-gen). Read both. List what Adi's version does that theirs doesn't (for example logging every job's credits to `log.csv`), and what theirs does that Adi's doesn't.

## 3. Propose, then ask
Show the editor one short plan, one line per skill, in plain words:
- **Not there:** "Add /caption: burns captions in Adi's style."
- **Older:** "Update /prompter: corrected AquaOne facts and the PureStream brand file. Your own changes stay: [list them]."
- **Similar skill:** offer the choice, recommend one, and name what each choice keeps:
  - (a) keep yours and add only the missing pieces into it (name them),
  - (b) add Adi's next to yours, under its own name,
  - (c) switch to Adi's, keeping your nuances (name them) inside it.
- **Current:** "Already up to date: /srt."

Then ask: "Which of these should I do?" Do only what they approve, skill by skill. If they approve nothing, change nothing.

## 4. Do what they approved
1. **Back up first.** Copy every skill folder you're about to change to `~/.claude/skills/_backup-<today's date>/`.
2. **New skills:** copy the folder from `skills/` as it is.
3. **Updates:** Adi's version wins where it changed something; everything the editor added that Adi's version doesn't have stays (their own rules, formats, brands, presets), placed in the right section. A conflict between their change and Adi's: keep theirs for now and list it for them to decide.
4. **Merging into their own skill:** add only the pieces they approved, written in their skill's own style. Never delete anything of theirs.
5. **Never overwrite `settings.json`.** If a new skill has none, copy `settings.example.json` and ask for the missing values when it first runs.
6. `prompter/brands/tailo.md` isn't shipped any more; delete it from their copy only if they say yes.

## 5. Setup lines (ask before adding)
- **Credits:** if they don't use /batch-gen to generate, offer to add the block in `skills/credit-logging.md` to `~/.claude/CLAUDE.md`, so their credits are logged the same way.
- **Batch-dna:** offer to add this line to `~/.claude/CLAUDE.md`: "When a new ad batch starts, run `/batch-dna read` before writing any prompt. When a batch is finished, offer `/batch-dna save <batch>`." Then run the first-time setup in `batch-dna/SKILL.md`: it clones the team's records repo, https://github.com/PureStream-Company/Creative-Engine, to `~/batch-dna` (access comes from Victoria or Adi).
- **Caption:** /caption needs ffmpeg and its own Python; its SKILL.md says how to set them up the first time it runs.

## 6. Check and report
Run the tests for whatever you changed, each from inside `~/.claude/skills/`: `python3 batch-gen/test_batch_gen.py`, `python3 srt/test_srt_retext.py`, `python3 prompter/tools/test_tools.py`. Then report what was added, updated, merged and skipped, what of theirs was kept, any conflicts left for them, the test results, and where the backup is. Tell them to restart Claude Code. Most skill folders have a guide PDF; batch-dna and caption are explained in their SKILL.md.
