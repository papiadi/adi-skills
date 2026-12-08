# Shared rules

> **How it works:** The mistakes that keep happening across batches. Claude reads it before every batch and uses the rules that fit; a batch's mistake moves up here only when it repeats, and only with Adi's yes.

Claude reads this file before every batch. Each batch keeps its own `editing/mistakes.md`; a mistake comes here only when it could happen again in another batch.

**What counts as a mistake:** only something that slowed down getting the ads delivered, added revisions or regenerations, or cost more credits than it should have. Each rule says which of the three it was and how much.

**How a rule gets in:** at export, `/batch-dna` compares the batch's `3_mistakes.md` with this file. If a mistake is already here, its count goes up. If it's new and could happen in another batch, it waits for the lead editor's yes or no. Each rule says when it applies (format, look, model or product), so Claude only uses the rules that match the batch in front of it.

| # | Mistake | Applies to | Seen in | Times | What it cost | The rule |
|---|---|---|---|---|---|---|
| 1 | Black glowing background on a close-up | Flat 2D looks | B419 and earlier | 3 | Re-makes | Always name the background ("plain flat magenta, never black, no glow") |
| 2 | Graphics (arrows, loop symbols) drawn by the model | All | B410, B411, B419, B422, B420 | 5 | Re-makes, and wrong arrow counts | Graphics are added in the edit; generate the shot without them |
| 3 | A product drawn from a description instead of its picture | All | B411, B419, B420 | 3 | 3 failed tries on one B411 frame | Every product is tagged as its Element, even on a screen; never described in words |
| 4 | Script lines with no shot (bridges, reactions, "so drink") | All | B419, B422, B420 | 3 | A late extra round | Before the frame round, every script line is mapped to a frame, a reused frame or a talking clip |
