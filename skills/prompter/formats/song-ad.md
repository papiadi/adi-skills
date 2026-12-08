# Format: song ad (cartoon or animated)

**What it is.** The ad is a short song, usually 2–3 minutes. A character (often the pet) sings the brand's argument to its owner while the picture shows each line. It works when a competitor or market already runs sung ads (show tunes are common) and the brand's argument fits a fixed chorus. Worked example: B403 · The Cat's Song (a dry cartoon cat sings to "Mom" about why her fountain makes her sick).

## Structure and beats
- **Hooks:** two or three short sung or spoken openings, each cut onto the same body. Each ends on the same line ("It's making me sick").
- **Body:** the song's own sections, in its order:
  - a line that clears the owner of blame,
  - "three lies" (or similar) as verses,
  - a fixed chorus that names the enemy and returns twice,
  - one serious section,
  - the product verse (a brighter look starts here),
  - a call-out (cost),
  - a second pet's story (urgency),
  - a sung close.
- **Pacing:** about one picture per sung line or couplet. Clips run 3–6s, and the competitor reference averaged 6.6s per shot.

## Time it from the audio, not the lyric sheet
1. Get the finished song and the hook takes (MP3s).
2. Time every line from the audio. In Claude Code, use `tools/song_timing/` (faster-whisper runs locally with no key; then the script's lines are matched to the word timings, so the words come from the script and the times from the song). Anywhere else, ask the editor for line times, or use a transcription service and match the script's lines by hand.
   - Sung words get misheard, so never use the transcript's words.
   - Cross-check against a second transcript if one exists.
3. **Cut clips on line starts.** Each pause or breath joins the clip before it, so the edit has no gaps.
4. **Group lines within a section** until a clip spans at least 3s. The generate length is the span plus about 0.5s, rounded up to whole seconds, at least 3s (Omni and Kling) or 4s (Seedance).
5. **Instrumental-only stretches** (a key change, an intro, an 18-second tail) are either the editor's transitions, cut by them, or an end card. Ask which.

## Cast and references to build first
- **The look is a fixed style world,** written once and repeated word for word in every prompt. For a flat comic: thick dark outline, round shapes, flat fills, no gradients, almost empty rooms. A "before" palette turns into a brighter "after" palette when the product arrives.
- **Characters:** a neutral full-body sheet each, on a plain background (`char-<name>`).
- **Locations:** EMPTY rooms (`scene-<name>`). Every frame is built from its scene plus the characters it uses, with a new camera angle named in the prompt. Night and "after" versions of a room are edits of that room, so the layout holds.
- **Props** that recur (the old product, the competitor) each get a reference or a PROP block. The real product uses its saved render Elements, drawn in the style with its exact geometry.
- **A cutaway inside a product** builds on that product's reference.

## Picture rules
- **No lip-sync by default.** Held drawings with one moving part (a blink, an ear, a tail, a paw tap, a slow push-in) on the beat, and every video is silent. The song is laid in during the edit. Lip-sync (Seedance with that stretch of song as an audio reference) is for a few hero shots only, if the editor asks.
- **No text generated.** Top cards, clock stamps, numbers and every proof (studies, the makers' own pages) are added in the edit. Frames leave clean space: a blank card, a blank phone, an empty board.
- **Proof is presented by a character:** the pet holding a blank card, a pointer at a chalkboard, a receipt unrolling.
- **A serious section goes quiet:** no gags, a dimmer palette, small and still.
- **One idea per clip.** Use the song's literal image for its line.

## Model routing
Image pairs: Nano Banana Pro + GPT Image 2.6, from the references. Videos: Gemini Omni Flash 1.2, image-to-video, silent, with the start still wired as `@Image1`. Kling 4 is the second option. Seedance only for a lip-sync hero shot.

## Locks it needs
FULL-BLEED (no painted border), STYLE (the style world word for word), CHARACTER (the exact design from the reference), STILLNESS (everything but the one moving part), SPEED (real-time; a held drawing shouldn't drift), and LABEL (no text).

## Pitfalls
- A character reference with a pose or background leaks into every frame. Keep sheets neutral.
- Rooms with characters baked into the anchor make the model copy their poses. Keep scenes empty.
- Generated text garbles. Leave the space.
- A transcript's words drift from the song. Time from audio, word from script.
- Hook takes may run at a different tempo from the body. Flag it for the edit; don't fix it in prompts.

## Adapting to another brand
Swap the singer (a dog for a harness brand, for example), the owner, the rooms where the problem lives, the competitor props and the product's render Elements. Keep the song structure (clear the owner, the lies, a fixed chorus, a serious turn, the product, a call-out, urgency, the close) and the timing method.
