# batch-dna (beta)

This repo is a test of how every finished ad batch gets stored, so the next batch starts from what worked and what went wrong. B419 (Mission Control Inside Your Cat, PureStream) is patient zero: the first batch exported into this layout.

## Layout

```
batches/<batch>/
  strategy/brief.md        the script and brief, word for word
  editing/
    guideline.md           for the editor: how it was made, the principles to keep, every shot in order
    prompts/scenes/        for Claude: one skeleton per frame (action, camera, slots that point at anchors)
    prompts/all_prompts.md for Claude: every prompt sent, by round
    anchors/               for Claude: look, characters, locations, products (picture and card each, with the Higgsfield Element id)
    mistakes.md            for Claude: read before every batch; each prompt is checked against it
    log.csv                for Claude: rounds, jobs and credits
    frames/                one picture per delivered shot
skills/batch-gen/          the skill that made the batch (run in Claude Code)
```

## Using it
- **Editors:** start with `batches/B419/editing/guideline.md`.
- **Running a new batch:** copy `skills/batch-gen/` into `~/.claude/skills/batch-gen/` and follow its `SETUP.md` (one Higgsfield login, no keys in chat). Then type `/batch-gen` in Claude Code, in the folder that holds the batch's `prompts.md`.

## Status
This is a beta. The dissection skill (`/batch-dna`) still has to be built. That skill will read a finished ad and write this folder automatically: the component library, the slotted scene skeletons and the fallbacks. B419's folder was assembled by hand from its batch files, and it will be the skill's first test case.
