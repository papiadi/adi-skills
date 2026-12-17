# Where the rules came from

Read this only when a rule seems wrong for the batch in front of you, or the editor asks why. Each line is the moment a rule was learned.

## How it works (B429, The Cat's Song with the country vet, 2026-12-11 to 12-15)
- **Read the past first.** The shared rules were opened on day four, after three of them had been broken. 57 of the song's 62 lines had been shot in an earlier batch. Cards that started from an earlier approved shot took about 2 still versions; new ones took about 4.
- **One scene, then the rest.** The first evening made 57 clips at once, before the look was settled. 4 of them are in the final set.
- **A fresh checker.** The chat that made the germ clip checked it itself and put it on the page twice in one evening while the germs went back into the water. Adi: "you clearly didn't check properly because the bacteria is just going to the tongue and then going back down to the water".
- **No limit on tries, a limit on credits** (Adi, 2026-12-15, after Artur's AI call at Ecom University). Artur: say what done looks like, check it, and send a fail back with its reason until it passes; stop only for money and for what can't be undone. Every new try says what is different: the germ shot was made nine times in one evening, the first five all on the Hailuo models and all failed the same way, and the AquaOne came right once its approved pixels were pasted in.
- **What has to match** (Adi, 2026-12-15): the real picture of the product, and any approved clip or frame the editor names, because it can be a whole fountain, one part of it or the look on a character's face.
- **A note for the whole batch becomes a check** (Adi, 2026-12-15). Artur: what keeps coming back becomes context or a check. The car filter came back in three frames running, and look notes that lived only in the chat went each time it summarised itself.
- **One chat per stage.** The two chats summarised themselves 42 times, typically every 14 to 27 minutes, and settled look notes went with each one.

- **The sound first, and one card per line** (Adi, B438 2026-12-17): "I want you to make the voiceover/song for any ad from now on first before generations. Whichever block a frame belongs to, I want to have the option to play the corresponding voiceover or song line/lyric for that specific frame". And for a line that needs more: "browse through those multiple clips. However, they belong in one card with one voice line per card. That way, when we can finish up everything, it's easier for you to piece everything together". On the Country Vet song the pictures were planned first, so each block's clips were spread evenly over its time, and every cut had to be placed again by hand when the song was settled.
- **Two clips from 4 s** (Adi, 2026-12-17). That ad's last cut has 70 shots, half of them shorter than 3.4 s.
- **Where a line starts:** speech-to-text stretches the first word after a pause back over the music, up to 1.6 s on that song. `lines.py` looks for the voice instead: 17 line starts came within 0.2 s of Suno's own word times.

## Plan, sound and references
- Three singers in one Suno take came back with the wrong cat on a line, or one voice for all (B438, 2026-12-17, two takes). Covers of one recording stayed within 0.1 to 0.2 s of it, except the one whose style said "calm, gentle, low": it ran 11 s longer.
- The page takes sound only as its own file. The asset store refuses mp3 and m4a (B438, 2026-12-17).
- Every prompt before generation (Adi, 2026-11-25.)
- Cover everything the script needs (Adi, B420 2026-12-07: "you're kind of overlooking some key stuff")
- No home room image on a frame set elsewhere: the model copies the room, so the vet visit came back in the kitchen (Adi, B420 2026-12-08).
- The `claude-artifacts` tools: B420, 2026-12-07.
- The overview page, and go before generating (Adi, 2026-12-02).

## Stills
- Compare a product part by part at full size: a whole-frame sheet hid the AquaOne's button strip floating loose behind the lid in B429 12.3 and 12.4, 2026-12-11.
- Check a frame against its line, not only its note (B429 4.5, 2026-12-11: the note's fix landed, but the three Day photos were identical clean dishes and Doc Ruth smiled through "the germs grow back"; the fix then had her arm passing behind the taped photos).
- A blanket edit must not change what the line says (B411 b34A, 2026-11-30: "a flat steel tray, one rinse" came back with Dad washing the whole AquaOne).
- Every still against every reference (Adi, B429 2026-12-11). Never describe a product part against its Element ("the full width of the fountain" stretched the AquaOne's short head block).
- A place per frame (B429, 2026-12-11: the clinic room on 50 of 64 prompts made neighbours one table at new distances).
- The filter Element: a fountain filter described in words came out as a pleated car or machine filter in three frames running (B429, 2026-12-11, Adi: "I don't want to see this mistake in future batches").
- Info cards and images on a note (Adi, 2026-12-02).

## On "check"
- Every note is read, whatever the status (Adi, 2026-12-02). Only touched cards are read (Adi, B429 2026-12-15): a full read of a big board cost 100,000 tokens or more each time.
- Approved shots with no clip (B419, 2026-12-02: the B3 loop, the H1B bridge and the B2 hallway sat approved with no clip until the editor noticed).
- Never set a card with a video to `review` (B410 b25, 2026-11-30).
- The log is written with a CSV writer (B420, 2026-12-09: 30 rows broke).

## Clips
- Restyles reuse the approved video's prompt (B411/B412, 2026-11-30). So do the mouth lock and never quoting the line on b-roll (B411/B412, 2026-11-30).
- The emotion lock (B419, 2026-12-02: 13 of 48 clips smiled through lines about sickness).
- Room after a talking line (B419 B05.1, 2026-12-03: "All fresh" was lost in a 4 s clip).
- One steady zoom by default (Adi, B429 2026-12-11). Real-time speed and locked faces and boards (Adi, B429 2026-12-11: every clip came back slow-mo, and eyes and boards drifted).
- Recheck every clip (Adi, B429 2026-12-14). The sheets are the check (B429 1B.1: the fountain slid about under her hand and only the sheet showed it).
- The link first, the bookkeeping after (Adi, B429 2026-12-14: he waited two hours for bookkeeping that didn't need to come first).
- Sung lines are lip-synced: a silent Hailuo clip of the singer moved her mouth with no words (B429 5.1, 2026-12-14).
- No word over a shut mouth (Adi, B429 2.1, 2026-12-15: "she doesnt visually say it").
- An extension goes at the end (Adi, B429 2.1, 2026-12-15: a 2.8 s cut left a gap before 2.3, and a 20-credit lead-in re-make was the wrong fix).
- Faststart (B429 9.3, 2026-12-14: "i dont see the video?").
- `video_ready`, not approved (Adi, B429 2026-12-11: 59 new clips went up as approved and his To review list was empty).
- Earlier clips stay in their card as `old_videos` (Adi, B434 2026-12-16). Before that each got its own `-prevN` card marked approved (B410, 2026-11-30), and Adi asked why clips they had sent back showed as approved on separate cards. `from: 0` on a second model's card: copying the still card's pick of 1 shows the still instead, B410 2026-11-26.
- Same voice and look across clips (B405, 2026-11-25). Omni's safety filter on a talking reference (B419, 2026-12-02: 15 of 20). The voice clone (B419, 2026-12-02).

## Files and the rough cut
- Never download before the clip itself is approved: Adi, B429 2026-12-11: "I didn't tell you to download, I might have revisions".
- Numbered names, no batch number, only in `broll` (Adi, B434 2026-12-16): sorted by name, the body (B) came before the hooks (H), and the batch's folder already names the batch. This replaces the code-first names (Adi, 2026-12-07), the Downloads copies and the separate `broll-in-order` folder (Adi, 2026-12-02). Never overwriting or renaming: Premiere links the files.
- The rough cut on the song, muted, Adi B429 2026-12-11: "when approved, place them all in one vid on the song track, then I review that again and make comments".
