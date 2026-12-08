# Credit logging (for editors who don't use /batch-gen)

Every batch's AI cost goes on its ClickUp card. Higgsfield can't show who spent what, because we all share one login, so your Claude has to write it down as each job runs. `/batch-gen` does this by itself. If you use your own skill or generate through Claude another way, paste the block below into your `CLAUDE.md` (the file Claude reads at the start of every chat). Your batches are then counted the same way as everyone else's, and `/batch-dna` can add them up.

---

## Credit log (every Higgsfield generation)
Whenever you generate anything through the Higgsfield connector, append one row per job to `log.csv` in the batch's folder, right after the job is submitted. Create the file with this header if it's missing:

`date,editor,batch,shot,model,reason,credits,cost_usd`

- `date`: today, YYYY-MM-DD
- `editor`: <YOUR NAME>
- `batch`: the batch number, e.g. B419
- `shot`: whatever name I use for the shot (H1, B5, frame 3…)
- `model`: the model used, e.g. gpt_image_2_6, omni_flash
- `reason`: `first` for a first try, or `redo: <why, in a few words>`
- `credits`: the job's price from the connector's estimate (about 0.75 per GPT still, 2 per Nano still, 14 per 3–6 s Omni Flash video)
- `cost_usd`: credits × 0.065

A job that was refused or failed and wasn't billed gets no row. At the end of each round, tell me the round's total credits in one line.
