# On "check"

Go and see what the editor did on the page since last time, and act on it. That includes approved cards: a note is often left on a still before it becomes a clip.

## Read only what was touched
- `gate.py since "<batch folder>"` prints the filters: every card the editor touched, **whatever its status**, every approved still with no clip, and every line they asked another clip for. The first check of a page reads every card and every line once. Right after reading: `gate.py checked "<batch folder>"`.
- **Read the note box of every card that comes back, whatever its status or button:** `note` (sent with a button) and `draft` (typed and not sent; treat it as part of the note and say so in your reply).
- A page from before this version doesn't stamp `touched_at`. Republish it once with this folder's `review_page.html`, read every card that one time, and set `needs_clip: true` on every shot with no clip.
- **A note that holds for the whole batch** goes into `gate.py look`, and **"this one is right"** about a product, a prop or a face goes into `gate.py match`, both before anything is re-made.

"The picked image" is `versions[pick].takes[pick_take]`, counting from 0 (an old card without `takes`: `versions[pick]`). `pick_video` is the url of an earlier clip the editor went back to: when it is set, the approval or the note is about that one in `old_videos`, not about `video`.

## What each line asks for
- **`want`** on a line (`[{id, note, at}]`) is one entry per extra clip the editor asked for, with what it should show (an empty note leaves that to you). `lines.py split "<batch folder>" <line> <n>` gives each clip's new place. Make the still as the line's next clip, give every clip of the line its new `at`, and take the entry out of `want` when the clip is on the page. `want` is the editor's: write it only to take out what you made.
- **A clip they discarded** leaves its place to the others: run `lines.py split` for the number that is left and write each `at`. If a line has none left, ask.
- **The sound card** (`page: "sound"`): a note means a new take. Approved: `gate.py sound` (`plan.md`, "The sound").

## What each card asks for
- **`revise`:** work out whether the note is about the still or the clip ("the water sprayed" is about the clip). A clip note re-makes only the clip, from the same still.
- **`video_queued`:** make the clip.
- **`approved`:** nothing to re-make. On a card with a clip, the clip is approved; on a still, only the still. **A note on an approved card is direction for its next step**, usually the clip: it goes into the clip's prompt and into `gate.py start --note`, word for word. If its scene isn't open yet, write it in `state.md` so it waits there.
- **An approved shot with no clip** gets one once its scene is open, even if Make video was never pressed. Until then, name it in your reply.
- **`review`, `waiting_ref`, `discarded`:** leave alone, unless the note box has words. A discarded card is never re-made, made into a clip or downloaded.
- **A yes to the first scene**, in chat or in a note: `gate.py scene-yes` (`clips.md`). Approving one card of it is not that yes.

## How notes arrive
- **Multi-select:** several cards can come back with the same button and note. Each is its own card.
- **`note_imgs`** (`[{id, url, name}]`) are pictures left with the note. Look at each before acting (Artifact `read` with the page's `url` and the picture's `id` as `path`). They can go to Higgsfield as a reference, and to the checker with `--ref`.
- **One voice recording** can hold notes for many cards, each named by its label on the board ("H4-2v2"). Transcribe it, show the list (label, note), write each into its card as `note`, then act on them.

## Writing cards back
- Pin each write to the version you read (`if_version`). If it is refused, the editor is working on that card: read it again, keep their note, pick and status, and change only your fields.
- The page owns `downloaded_url`, `hidden`, `touched_at` and `updated_by_adi`. Never write them.
- Never set a card that has a clip to `review`: the page plays a clip only at `video_ready` or `approved`, so it goes grey. A new still goes on the still's card.

Reply with what each note became, the approved shots that still have no clip, what it cost, and the page link. Then log the jobs and save the approved files (`finish.md`).
