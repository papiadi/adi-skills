# batch-dna (beta)

> **How it works:** Every finished batch gets a folder here (its brief, how it was made, every prompt, its mistakes and credits, and later its results). Before the next batch, Claude reads the shared rules and past mistakes, so the same mistake isn't made twice. New records arrive as pull requests that Adi merges.

This repo is a test of how every finished ad batch gets stored, so the next batch starts from what worked and what went wrong. B419 (Mission Control Inside Your Cat, PureStream, a 2D cartoon dialogue ad) is patient zero: the first batch exported into this layout. B422 (Where-The-Slime-Actually-Goes, PureStream, a photoreal 3D cutaway demo) is the second, and the first one saved by the `/batch-dna` skill.

## Layout

```
batches/<batch> · <name from the brief> (<editor>)/   e.g. B420 · It-Was-Never-Your-Cleaning (Adi)
  strategy/brief.md        the script and brief, word for word
  editing/
    anchors/                for Claude: look, characters, locations, products (a card each, with the Higgsfield Element id)
    prompts/scenes/         for Claude: one skeleton per frame (action, camera, slots that point at anchors)
    prompts/all_prompts.md  for Claude: every prompt sent, by round
    1_overview.md           start here: one page on the whole batch
    2_guideline.md          for the editor: how it was made, the principles to keep, every shot in order
    3_mistakes.md           for Claude: read before every batch; each prompt is checked against it
    4_log.csv               for Claude and ops: one row per job or round: credits and $ cost
    5_verdict.md            the day-14 verdict and the editing-side note
    video_rules.md          (B422) every rule each clip was checked against
rules.md                   the shared rules: mistakes that repeat across batches; Claude reads it before every batch
```

Images (frames and reference pictures) live in Frame.io (Ads Review › 5. batch-dna › one folder per batch), linked from each batch's files.

## Using it
- **Start here:** `batches/<batch>/editing/overview.md`, one page on each batch (B419, B420, B422).
- **Editors:** `batches/<batch>/editing/guideline.md`.
- **With Claude:** the `/batch-dna` skill reads `rules.md` and the past batches that match before every new batch, and saves each finished batch here. On first use it clones this repo to `~/batch-dna`; it pulls before reading and pushes after saving.

## Status
This is a beta. `/batch-dna` (beta) writes a batch's folder from its batch files and the chat. B419's folder was assembled by hand; B422's was written by the skill. The full version (reading the finished ad itself, scene skeletons) comes later.

## The skills

`skills/` holds the latest version of every skill Adi uses (/batch-gen, /prompter, /srt, /fountain-parts, /caption, /batch-dna). It is updated at the end of each day or batch. To install or update: tell Claude Code "Install the skills from https://github.com/papiadi/batch-dna-test, following skills/INSTALL.md".
