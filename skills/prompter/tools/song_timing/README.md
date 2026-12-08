# Song timing

Times every lyric line of a song ad from its audio and proposes a clip map. Used for B403 (`../../reference/b403_song_timing.md`).

1. **Set up once:** `python3 -m venv fw && ./fw/bin/pip install faster-whisper`. It runs locally, so no key is needed and no audio leaves the machine.
2. **Transcribe:** `./fw/bin/python tx.py small <song.mp3> [hook takes…]` writes `tx_out.json` with word timings. Edit the `prompt` line in `tx.py` to the new song's opening lyrics first, because it helps the model follow singing.
3. **Align:** edit the `L` list in `align.py` to the new script's lines (section, line), then run `./fw/bin/python align.py`. That writes `lines.json`: the script's words with the song's times.
4. **Clips:** `./fw/bin/python clips.py` groups the lines into clips of at least 3s, cut on line starts, with the generate length rounded up from span + 0.5s. Merge orphan lines and split instrumental stretches by hand, as B403's doc describes.

Run from a scratch folder, because the scripts read and write their JSON in the current directory.
