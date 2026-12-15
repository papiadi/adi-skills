#!/usr/bin/env python3
"""Recheck a made still or video clip before it goes on a review board.

Claude cannot play a video, so this turns a clip into things Claude can look at:
numbered contact sheets of frames at a steady rate (default 4 a second), plus
ffmpeg's own measures of where the picture jumps (a cut, a morph, a pop-in),
where it freezes, and whether sound runs into the last frame. It prints a
checklist of the faults Adi has caught by eye, so every sheet is read against it.

    python3 recheck.py video clip.mp4 [--fps 4] [--out DIR] [--intent "what should happen"]
    python3 recheck.py stills a.png b.png ... [--out DIR] [--intent "..."]

Then Read every sheet it lists, frame by frame, against the intent and the checklist.
"""
import argparse
import json
import math
import re
import subprocess
import sys
from pathlib import Path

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


def video(path, out, fps=4.0, cols=6, per_sheet=24):
    path, out = Path(path), Path(out)
    out.mkdir(parents=True, exist_ok=True)
    dur = duration(path)
    frames = out / "frames"
    frames.mkdir(exist_ok=True)
    for f in frames.glob("f_*.jpg"):
        f.unlink()
    run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(path), "-vf", f"fps={fps},scale=240:-2",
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


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="mode", required=True)
    v = sub.add_parser("video")
    v.add_argument("clip")
    v.add_argument("--fps", type=float, default=4.0)
    v.add_argument("--out")
    v.add_argument("--intent", default="")
    s = sub.add_parser("stills")
    s.add_argument("images", nargs="+")
    s.add_argument("--out", required=True)
    s.add_argument("--intent", default="")
    a = ap.parse_args(argv)
    if a.mode == "video":
        out = a.out or str(Path(a.clip).with_suffix("")) + "_recheck"
        rep = video(a.clip, out, a.fps)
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
