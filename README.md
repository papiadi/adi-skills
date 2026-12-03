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
    anchors/               for Claude: look, characters, locations, products (a card each, with the Higgsfield Element id)
    mistakes.md            for Claude: read before every batch; each prompt is checked against it
    log.csv                for Claude and ops: one row per job (per round for B419): credits and $ cost
    verdict.md             Leonard's day-14 verdict and the editing-side note
    overview.md            one page on the whole batch
rules.md                   the shared rules: mistakes that repeat across batches; Claude reads it before every batch
```

Images (frames and reference pictures) live in Frame.io (Ads Review › 5. batch-dna › one folder per batch), linked from each batch's files.

## Using it
- **Start here:** `batches/B419/editing/overview.md`, one page on the whole batch.
- **Editors:** `batches/B419/editing/guideline.md`.

## Status
This is a beta. The dissection skill (`/batch-dna`) still has to be built. That skill will read a finished ad and write this folder automatically: the component library, the slotted scene skeletons and the fallbacks. B419's folder was assembled by hand from its batch files, and it will be the skill's first test case.
