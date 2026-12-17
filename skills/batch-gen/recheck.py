#!/usr/bin/env python3
"""Recheck a made still or video clip before it goes on a review board.

Claude cannot play a video, so this turns a clip into things Claude can look at:
numbered contact sheets of frames at a steady rate (default 4 a second), plus
ffmpeg's own measures of where the picture jumps (a cut, a morph, a pop-in),
where it freezes, and whether sound runs into the last frame. It prints a
checklist of the faults Adi has caught by eye, so every sheet is read against it.

    python3 recheck.py video clip.mp4 [--fps 4] [--close] [--box x,y,w,h] [--out DIR] [--intent "what should happen"]
    python3 recheck.py stills a.png b.png ... [--out DIR] [--intent "..."]
    python3 recheck.py mouth clip.mp4 --face x,y,w,h [--line "the script line"] [--words words.json] [--out DIR]

--close makes bigger frames, 8 a second, for a clip that answers a note. --box and --face
zoom into part of the frame, as fractions of it (0.3,0.2,0.4,0.3 starts 30% in and 20% down).
mouth finds every word heard in the clip and lays out the face while each one is heard, one row a word.

Then Read every sheet it lists, frame by frame, against the intent and the checklist.
"""
import argparse
import json
import math
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent

CHECKLIST_VIDEO = [
    "Objects slide or glide without being pushed (a fountain set down then drifting).",
    "Particles, dust or droplets fly that the shot never asked for (chalk dust).",
    "Faces smile or grin on a line that is worried, sad or disgusted.",
    "Mouths move on a b-roll clip where nobody should talk or sing.",
    "A word is heard in the clip's sound (sung or spoken) while the singer's mouth is shut: every heard word needs a moving mouth on its frames.",
    "Faces, hands, paws or products morph, melt, gain or lose fingers or parts.",
    "Text or writing changes shape between frames.",
    "Things or people appear or vanish mid-shot.",
    "Motion runs slow, as if in slow motion, instead of real time.",
    "The product's shape drifts from its reference (lid, tray, tap, tank).",
    "The camera does something the prompt did not ask for.",
]
CHECKLIST_STILL = [
    "Wrong or extra people or cats; a cloudy or odd eye.",
    "The wrong fountain, or the right one in the wrong shape.",
    "The thing the line is about is not the largest, clearest part of the frame.",
    "Text, logos or captions the scene did not name.",
    "The framing or angle differs from the source frame it remakes.",
    "A prop that shows the camera itself (a phone filming), dust or particles.",
    "A neighbouring frame with the same camera or the same room.",
]


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True)


def duration(path):
    r = run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "json", str(path)])
    return float(json.loads(r.stdout)["format"]["duration"])


def parse_scene_scores(text):
    """ffmpeg metadata=print output -> [(time, score)] in order."""
    out, t = [], None
    for line in text.splitlines():
        m = re.search(r"pts_time:([0-9.]+)", line)
        if m:
            t = float(m.group(1))
        m = re.search(r"lavfi\.scene_score=([0-9.]+)", line)
        if m and t is not None:
            out.append((t, float(m.group(1))))
    return out


def flag_jumps(scores, threshold=0.25):
    """Moments where the picture changes far more than it does around it."""
    return [(t, s) for t, s in scores if s >= threshold]


def parse_freezes(text):
    """ffmpeg freezedetect stderr -> [(start, end)]."""
    starts = [float(x) for x in re.findall(r"freeze_start: ([0-9.]+)", text)]
    ends = [float(x) for x in re.findall(r"freeze_end: ([0-9.]+)", text)]
    return [(s, ends[i] if i < len(ends) else None) for i, s in enumerate(starts)]


def parse_silences(text):
    starts = [float(x) for x in re.findall(r"silence_start: (-?[0-9.]+)", text)]
    ends = [float(x) for x in re.findall(r"silence_end: ([0-9.]+)", text)]
    return [(s, ends[i] if i < len(ends) else None) for i, s in enumerate(starts)]


def grid_shape(n, cols=6):
    cols = max(1, min(cols, n))
    return cols, math.ceil(n / cols)


def crop_filter(box):
    """(x, y, w, h) as fractions of the frame -> an ffmpeg crop."""
    if not box:
        return ""
    x, y, w, h = box
    if not (0 <= x < 1 and 0 <= y < 1 and 0 < w <= 1 - x + 1e-6 and 0 < h <= 1 - y + 1e-6):
        raise ValueError(f"the box {box} is not inside the frame (want x,y,w,h as fractions, such as 0.3,0.2,0.4,0.3)")
    return f"crop=iw*{w}:ih*{h}:iw*{x}:ih*{y},"


def parse_box(text):
    parts = [float(v) for v in text.split(",")]
    if len(parts) != 4:
        raise ValueError("a box is x,y,w,h")
    crop_filter(parts)
    return parts


def whisper_python():
    """A Python on this computer that has faster-whisper, or None: this one, the one named in
    settings.json, this skill's own .venv, or the /caption skill's."""
    named = None
    try:
        named = json.loads((HERE / "settings.json").read_text(encoding="utf-8")).get("whisper_python")
    except (OSError, ValueError):
        pass
    venvs = [d / ".venv" / sub for d in (HERE, HERE.parent / "caption") for sub in ("bin/python", "Scripts/python.exe")]
    for py in [sys.executable, named and os.path.expanduser(named), *map(str, venvs)]:
        if py and (shutil.which(py) or Path(py).exists()):
            if run([py, "-c", "import faster_whisper"]).returncode == 0:
                return py
    return None


WORDS_SNIPPET = """
import json, sys
from faster_whisper import WhisperModel
model, line = WhisperModel("small.en", compute_type="int8"), sys.argv[2]
def hear(hint):
    segs, _ = model.transcribe(sys.argv[1], word_timestamps=True, language="en", condition_on_previous_text=False, initial_prompt=hint)
    return [{"word": w.word.strip(), "from": round(float(w.start), 2), "to": round(float(w.end), 2)} for s in segs for w in s.words]
words = hear(None)
if len(words) < len(line.split()):
    words = max(words, hear(line), key=len)
print("WORDS " + json.dumps(words))
"""


def heard_words(path, line=""):
    """Every word heard in the clip with its times, or None when this computer has no speech-to-text.
    It can give up after the first phrase of a song, so when it hears fewer words than the script line has, it listens again with the line as a hint."""
    py = whisper_python()
    if not py:
        return None
    r = run([py, "-c", WORDS_SNIPPET, str(path), line])
    for line in r.stdout.splitlines():
        if line.startswith("WORDS "):
            return json.loads(line[6:])
    raise RuntimeError("speech-to-text failed: " + r.stderr.strip()[-300:])


def sound_spans(path):
    """The stretches of the clip that aren't silent."""
    dur = duration(path)
    if not run(["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=index", "-of", "csv=p=0", str(path)]).stdout.strip():
        return []
    quiet = parse_silences(run(["ffmpeg", "-hide_banner", "-i", str(path), "-af", "silencedetect=noise=-35dB:d=0.25", "-vn", "-f", "null", "-"]).stderr)
    spans, at = [], 0.0
    for s, e in quiet:
        if s > at:
            spans.append((at, s))
        at = dur if e is None else e
    if at < dur:
        spans.append((at, dur))
    return spans


def with_gaps(words, spans, least=0.3, piece=0.8):
    """The heard words, plus a row for every stretch that has sound but no heard word, so nothing the speech-to-text missed goes unseen."""
    rows = list(words)
    for a, b in spans:
        at = a
        for f, t in sorted((w["from"], w["to"]) for w in words) + [(b, b)]:
            gap = min(f, b) - at
            if gap >= least:
                n = math.ceil(gap / piece - 1e-9)
                rows += [{"word": None, "from": round(at + gap * k / n, 2), "to": round(at + gap * (k + 1) / n, 2)} for k in range(n)]
            at = max(at, t)
    return sorted(rows, key=lambda w: w["from"])


def word_frames(words, fps, total, per_word=6):
    """For each word, the frame numbers (from 0) to show: spread evenly from its start to its end."""
    rows = []
    for w in words:
        a, b = int(w["from"] * fps), max(int(w["from"] * fps), int(w["to"] * fps) - 1)
        step = (b - a) / (per_word - 1)
        rows.append([min(total - 1, max(0, round(a + i * step))) for i in range(per_word)])
    return rows


def mouth(path, out, face, words=None, per_word=6, rows_per_sheet=6, line=""):
    """One row of face close-ups for every word heard and every stretch of sound with no heard word, so a shut mouth under a word shows."""
    path, out = Path(path), Path(out)
    if words is None:
        words = heard_words(path, line)
    if words is None:
        return {"clip": str(path), "ran": False, "words": [], "heard": 0, "sheets": [],
                "why": "no speech-to-text on this computer (SETUP.md, step 2) and no --words file"}
    heard, words = len(words), with_gaps(words, sound_spans(path))
    tmp = out / "mouth_frames"
    shutil.rmtree(tmp, ignore_errors=True)
    tmp.mkdir(parents=True)
    for old in out.glob("mouth_*.jpg"):
        old.unlink()
    fps = 24.0
    run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(path), "-vf",
         f"fps={fps},{crop_filter(face)}scale=240:-2", str(tmp / "f_%04d.jpg")])
    files = sorted(tmp.glob("f_*.jpg"))
    rows = word_frames(words, fps, len(files), per_word)
    sheets = []
    for k in range(0, len(rows), rows_per_sheet):
        chunk = rows[k:k + rows_per_sheet]
        pick = tmp / "pick"
        shutil.rmtree(pick, ignore_errors=True)
        pick.mkdir()
        for n, idx in enumerate(i for row in chunk for i in row):
            shutil.copy(files[idx], pick / f"p_{n + 1:03d}.jpg")
        sheet = out / f"mouth_{k // rows_per_sheet + 1}.jpg"
        run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", "1", "-i", str(pick / "p_%03d.jpg"), "-frames:v", "1",
             "-vf", f"tile={per_word}x{len(chunk)}:padding=4:color=white", str(sheet)])
        sheets.append({"sheet": str(sheet), "rows": [
            {"row": j + 1, **words[k + j]} for j in range(len(chunk))]})
    shutil.rmtree(tmp, ignore_errors=True)
    return {"clip": str(path), "ran": True, "words": words, "heard": heard, "sheets": sheets}


def video(path, out, fps=4.0, cols=6, per_sheet=24, width=240, box=None):
    path, out = Path(path), Path(out)
    out.mkdir(parents=True, exist_ok=True)
    dur = duration(path)
    for old in out.glob("sheet_*.jpg"):
        old.unlink()
    frames = out / "frames"
    frames.mkdir(exist_ok=True)
    for f in frames.glob("f_*.jpg"):
        f.unlink()
    run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(path), "-vf", f"fps={fps},{crop_filter(box)}scale={width}:-2",
         str(frames / "f_%03d.jpg")])
    files = sorted(frames.glob("f_*.jpg"))
    sheets = []
    for k in range(0, len(files), per_sheet):
        chunk = files[k:k + per_sheet]
        c, r = grid_shape(len(chunk), cols)
        sheet = out / f"sheet_{k // per_sheet + 1}.jpg"
        run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", "1", "-start_number", str(k + 1),
             "-i", str(frames / "f_%03d.jpg"), "-frames:v", "1",
             "-vf", f"tile={c}x{r}:padding=4:color=white", str(sheet)])
        first, last = k / fps, (k + len(chunk) - 1) / fps
        sheets.append({"sheet": str(sheet), "frames": len(chunk), "grid": f"{c}x{r}",
                       "from_s": round(first, 2), "to_s": round(last, 2)})
    sc = run(["ffmpeg", "-hide_banner", "-i", str(path), "-vf",
              "select='gte(scene,0)',metadata=print:file=-", "-an", "-f", "null", "-"])
    scores = parse_scene_scores(sc.stdout + sc.stderr)
    fr = run(["ffmpeg", "-hide_banner", "-i", str(path), "-vf", "freezedetect=n=0.003:d=0.5",
              "-an", "-f", "null", "-"])
    has_audio = bool(run(["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries",
                          "stream=index", "-of", "csv=p=0", str(path)]).stdout.strip())
    silences = []
    if has_audio:
        si = run(["ffmpeg", "-hide_banner", "-i", str(path), "-af", "silencedetect=noise=-35dB:d=0.25",
                  "-vn", "-f", "null", "-"])
        silences = parse_silences(si.stderr)
    tail_quiet = any(e is None or e >= dur - 0.05 for s, e in silences if s <= dur - 0.25)
    report = {
        "clip": str(path), "duration_s": round(dur, 2), "fps_sampled": fps,
        "sheets": sheets,
        "jumps": [{"t": round(t, 2), "score": round(s, 3)} for t, s in flag_jumps(scores)],
        "freezes": [{"from": s, "to": e} for s, e in parse_freezes(fr.stderr)],
        "audio": has_audio, "quiet_at_end": tail_quiet if has_audio else None,
        "checklist": CHECKLIST_VIDEO,
    }
    (out / "recheck.json").write_text(json.dumps(report, indent=1))
    return report


def stills(paths, out, cols=5):
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    paths = [Path(p) for p in paths]
    sheets = []
    for k in range(0, len(paths), cols * 2):
        chunk = paths[k:k + cols * 2]
        c, r = grid_shape(len(chunk), cols)
        sheet = out / f"stills_{k // (cols * 2) + 1}.jpg"
        ins, filt = [], ""
        for i, p in enumerate(chunk):
            ins += ["-i", str(p)]
            filt += f"[{i}:v]scale=300:533:force_original_aspect_ratio=decrease,pad=300:533:-1:-1:white[v{i}];"
        layout = "|".join(f"{(i % c) * 300}_{(i // c) * 533}" for i in range(len(chunk)))
        filt += "".join(f"[v{i}]" for i in range(len(chunk)))
        filt += f"xstack=inputs={len(chunk)}:layout={layout}:fill=white" if len(chunk) > 1 else "null"
        run(["ffmpeg", "-y", "-loglevel", "error", *ins, "-filter_complex", filt, "-frames:v", "1", str(sheet)])
        sheets.append({"sheet": str(sheet), "order": [p.name for p in chunk], "grid": f"{c}x{r}"})
    report = {"sheets": sheets, "checklist": CHECKLIST_STILL}
    (out / "recheck.json").write_text(json.dumps(report, indent=1))
    return report


def print_mouth(rep):
    if not rep["ran"]:
        print("MOUTH SHEET NOT RUN:", rep["why"])
        return 1
    if not rep["words"]:
        print("No words are heard in this clip.")
        return 0
    for sh in rep["sheets"]:
        print(f"  mouth sheet {sh['sheet']}  (each row is one heard word or one stretch of sound, left to right from its start to its end)")
        for r in sh["rows"]:
            what = f"\"{r['word']}\" heard" if r["word"] else "sound, but no word made out (music, a breath, or words the speech-to-text missed),"
            print(f"    row {r['row']}: {what} {r['from']}-{r['to']} s")
    print("Every row with a word needs a mouth that moves. A mouth that stays shut along a row is a fail: the word is heard and nobody says it.")
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="mode", required=True)
    v = sub.add_parser("video")
    v.add_argument("clip")
    v.add_argument("--fps", type=float)
    v.add_argument("--close", action="store_true")
    v.add_argument("--box", type=parse_box)
    v.add_argument("--out")
    v.add_argument("--intent", default="")
    s = sub.add_parser("stills")
    s.add_argument("images", nargs="+")
    s.add_argument("--out", required=True)
    s.add_argument("--intent", default="")
    m = sub.add_parser("mouth")
    m.add_argument("clip")
    m.add_argument("--face", type=parse_box, required=True)
    m.add_argument("--line", default="", help="the script line, so a song's words are found")
    m.add_argument("--words")
    m.add_argument("--out")
    a = ap.parse_args(argv)
    out = getattr(a, "out", None) or str(Path(getattr(a, "clip", "stills")).with_suffix("")) + "_recheck"
    if a.mode == "mouth":
        rep = mouth(a.clip, out, a.face, json.loads(Path(a.words).read_text(encoding="utf-8")) if a.words else None, line=a.line)
        return print_mouth(rep)
    if a.mode == "video":
        close = dict(cols=4, per_sheet=12, width=360) if a.close else {}
        rep = video(a.clip, out, a.fps or (8.0 if a.close else 4.0), box=a.box, **close)
        print(f"{rep['clip']}  {rep['duration_s']} s, sampled at {rep['fps_sampled']} a second")
        for sh in rep["sheets"]:
            print(f"  sheet {sh['sheet']}  ({sh['grid']}, left to right, {sh['from_s']}-{sh['to_s']} s, "
                  f"{1 / rep['fps_sampled']:.2f} s apart)")
        print("  jumps:", ", ".join(f"{j['t']} s ({j['score']})" for j in rep["jumps"]) or "none")
        print("  freezes:", ", ".join(f"{f['from']}-{f['to']} s" for f in rep["freezes"]) or "none")
        if rep["audio"]:
            print("  sound quiet at the end:", "yes" if rep["quiet_at_end"] else "NO, sound runs into the last frame")
        checklist = rep["checklist"]
    else:
        rep = stills(a.images, a.out)
        for sh in rep["sheets"]:
            print(f"  sheet {sh['sheet']}  ({sh['grid']}): {', '.join(sh['order'])}")
        checklist = rep["checklist"]
    if a.intent:
        print("\nIntent:", a.intent)
    print("\nRead every sheet against this checklist:")
    for c in checklist:
        print("  -", c)


if __name__ == "__main__":
    sys.exit(main())
