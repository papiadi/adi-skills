# Stage 4 · Files, rough cut, end

## Files
- **Approved clips go to the batch's SSD `broll` folder, and nowhere else** (`/Volumes/Adi's SSD/PROJECTS/PURESTREAM/<n>. PURESTREAM <months>/1. ASSETS/<batch folder>/broll`; no copy in Downloads), once the editor approved the clip itself, never on the still's approval. The approved clip is the one `pick_video` names, or `video` when `pick_video` is empty.
- **Names:** `<number>. HOOK <hook>-<DESCRIPTION>-<clip in that hook>-<MODEL>.mp4`, all in capitals, with no batch number. For example `1. HOOK 1-SWIPING THE PHOTOS-1-OMNI.mp4`, `5. HOOK 1B-THE HAND-OFF-3-OMNI.mp4`, and a body clip `11. BLOCK 4-WALKING OFF THE SINK-1-OMNI.mp4`. The number runs 1, 2, 3 … through the whole batch in the order of the edit: the hooks first (Hook 1, Hook 1B, Hook 2 …), then the body blocks, so the folder reads in order.
- **Fixed numbers:** give every clip its number when the cards are made, and save the full name on its card as `file_name`, so a clip still in review keeps its place. A number never changes once its file is in the folder, because the editor's project links the file; a clip added later takes the number before it plus a letter (`4B.`). Two models of one clip share the number and differ in the model at the end.
- Copy, never overwrite or rename a file that is there: a newer approved take goes in beside it with ` V2` at the end. An approved still used as a picture goes in `broll/pics`, ending `-STILL`. Then `fetch.py reveal` the folder.
- On a computer without that drive, use the same names in the folder `fetch.py downloads-dir <batch>` gives.

## Rough cut
When every card is approved, the cut follows from them: each line's clips at that line's time, on the approved sound, every clip muted so the singing isn't doubled. Place nothing by hand.
- Read all of `cards` and `lines` from the page, then `lines.py cut "<batch folder>" --ad 1A` for each ad. It says which lines aren't ready, or writes `roughcut/plan_1A.json`. Then `roughcut.py <that plan> <batch folder>/roughcut/out`, or `/draft` on that plan where that skill is installed (then the rest of this section is its job). Publish `roughcut_page.html` as "<batch> Rough Cut Review" with `db`, `assets`, `dictation` and `user`, upload `out/roughcut_review.mp4`, and set `meta/cut` to `{title, subtitle, video, version, cuts}` (cuts from `out/cuts.json`).
- Each comment in `comments` has its time `t`, the `card` on screen and the `cut`. On "check", treat it as a note on that card: a re-make, or a change to its place. Then cut again and raise `version`.

## End of the batch
- **Notes that came back more than once become shared rules.** Go through the notes and the fails (`checks.json`), and put each one that repeated into the shared rules with `/batch-dna save`, which also saves the batch's record. Tell the editor in one line each what was added.
- Add the prompts and job ids to the batch's `prompts.md`, and set `state.md` to done.
