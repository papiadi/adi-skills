#!/usr/bin/env python3
"""The working parts of /draft. Needs only Python and ffmpeg.

  draft.py make <plan.json> <out folder>                       build the cut, its board copy and check sheets
  draft.py moment <cut.mp4> <seconds> <out.jpg> [--marks png]  the frame a comment is about, with its drawing,
                                                               between the frames half a second before and after

plan.json:
{
  "fps": 30,
  "audio": [{"path": "<song, voiceover or video>", "from": 0.0, "to": 35.367}, ...],      joined in order
  "cuts":  [{"card": "R01", "label": "2.1 · Doc Ruth sings", "file": "<mp4>", "from": 0.0, "t0": 0.0, "t1": 4.03}, ...]
}
Each shot fills t0 to t1 with its clip, starting `from` seconds into the clip (0 when left out). Shots run back
to back from 0. Clips are always muted: only the plan's audio plays.

make writes cut.mp4 (1080x1920), board.mp4 (720 wide, always under the board's 32 MiB), cuts.json (what the board
shows under each comment) and sheet_NN.jpg: 8 shots a sheet, 4 a row, each as first, middle and last frame.
"""
import json, math, os, re, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor

LIMIT = 32 * 1024 * 1024
SOUND = ["-c:a", "aac", "-ar", "48000"]


def run(args):
    r = subprocess.run(args, capture_output=True, text=True)
    if r.returncode:
        sys.exit(f"ffmpeg failed: {' '.join(map(str, args))[:300]}\n{r.stderr[-800:]}")
    return r.stdout + r.stderr


def probe(path, entry, stream="v:0"):
    out = run(["ffprobe", "-v", "error", "-count_packets", "-select_streams", stream, "-show_entries", f"stream={entry}", "-of", "csv=p=0", path])
    return out.strip().strip(",")


def seconds(path):
    return float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path]).strip())


def check_plan(plan):
    fps, at = plan.get("fps", 30), 0
    if not plan.get("cuts") or not plan.get("audio"):
        sys.exit("The plan needs both cuts and audio.")
    for a in plan["audio"]:
        if not os.path.exists(a["path"]):
            sys.exit(f"Sound file not found: {a['path']}")
    for c in plan["cuts"]:
        c["f0"], c["f1"] = round(c["t0"] * fps), round(c["t1"] * fps)
        if not os.path.exists(c["file"]):
            sys.exit(f"{c['card']}: clip not found: {c['file']}")
        if c["f0"] != at:
            sys.exit(f"{c['card']}: starts at {c['t0']} s, but the shot before it ends at {at / fps:.3f} s")
        if c["f1"] <= c["f0"]:
            sys.exit(f"{c['card']}: ends at {c['t1']} s, before it starts")
        at = c["f1"]
    return fps, at


def make(plan_path, out):
    plan = json.load(open(plan_path, encoding="utf-8"))
    fps, total = check_plan(plan)
    cuts, length = plan["cuts"], total / fps
    os.makedirs(out, exist_ok=True)
    tmp = tempfile.mkdtemp(prefix="draft-")

    def shot(i):
        c = cuts[i]
        n, skip, part = c["f1"] - c["f0"], round(c.get("from", 0) * fps), os.path.join(tmp, f"{i:03d}.mp4")
        run(["ffmpeg", "-y", "-v", "error", "-i", c["file"], "-an", "-vf",
             f"fps={fps},trim=start_frame={skip},setpts=PTS-STARTPTS,tpad=stop_mode=clone:stop={n},"
             "scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,setsar=1",
             "-frames:v", str(n), "-c:v", "libx264", "-preset", "medium", "-crf", "15", "-pix_fmt", "yuv420p",
             "-video_track_timescale", "30000", part])
        if int(probe(part, "nb_read_packets") or 0) != n:
            sys.exit(f"{c['card']}: no picture at {c.get('from', 0)} s into {c['file']}")
        return part, n / fps - (seconds(c["file"]) - c.get("from", 0))

    with ThreadPoolExecutor(4) as pool:
        parts = list(pool.map(shot, range(len(cuts))))
    listing = os.path.join(tmp, "list.txt")
    open(listing, "w").write("".join(f"file '{p}'\n" for p, _ in parts))

    inputs, chain, have = [], [], 0
    for i, a in enumerate(plan["audio"]):
        d = a["to"] - a["from"]
        have += d
        inputs += ["-i", a["path"]]
        # 5 ms fades keep a join from clicking
        chain.append(f"[{i + 1}:a]atrim={a['from']}:{a['to']},asetpts=PTS-STARTPTS,aresample=48000,"
                     f"aformat=channel_layouts=stereo,afade=t=in:d=0.005,afade=t=out:st={max(0, d - .005)}:d=0.005[a{i}]")
    joined = "".join(f"[a{i}]" for i in range(len(inputs) // 2))
    chain.append(f"{joined}concat=n={len(inputs) // 2}:v=0:a=1,apad=whole_dur={length}[a]")
    cut = os.path.join(out, "cut.mp4")
    run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", listing] + inputs +
        ["-filter_complex", ";".join(chain), "-map", "0:v", "-map", "[a]", "-c:v", "copy"] + SOUND +
        ["-b:a", "320k", "-t", str(length), "-movflags", "+faststart", cut])

    # The board copy: two passes at the bitrate that fits this length.
    board, log = os.path.join(out, "board.mp4"), os.path.join(tmp, "pass")
    rate = min(2500, int((LIMIT * .95 * 8 / length) / 1000 - 128))
    if rate < 250:
        sys.exit(f"{length:.0f} s is too long for one board video. Put it up in parts.")
    two = ["ffmpeg", "-y", "-v", "error", "-i", cut, "-vf", "scale=720:1280:flags=lanczos", "-c:v", "libx264", "-preset", "slow",
           "-b:v", f"{rate}k", "-maxrate", f"{rate * 2}k", "-bufsize", f"{rate * 4}k", "-pix_fmt", "yuv420p", "-passlogfile", log]
    run(two + ["-pass", "1", "-an", "-f", "mp4", os.devnull])
    run(two + ["-pass", "2"] + SOUND + ["-b:a", "128k", "-movflags", "+faststart", board])

    json.dump([{"card": c["card"], "label": c["label"], "t0": round(c["f0"] / fps, 3), "t1": round(c["f1"] / fps, 3)} for c in cuts],
              open(os.path.join(out, "cuts.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    for f in os.listdir(out):
        if re.fullmatch(r"sheet_\d+\.jpg", f):
            os.remove(os.path.join(out, f))
    picks = [f for c in cuts for f in (c["f0"], (c["f0"] + c["f1"] - 1) // 2, c["f1"] - 1)]
    # a one-frame shot repeats a frame, so every pick is cut out by its own number
    sheet_frames(cut, picks, fps, out)

    frames, size = int(probe(board, "nb_read_packets")), os.path.getsize(board)
    if int(probe(cut, "nb_read_packets")) != total or frames != total or size >= LIMIT:
        sys.exit(f"The cut came out wrong: wanted {total} frames, board copy has {frames} and is {size / 1048576:.1f} MiB")
    print(f"{cut}: {len(cuts)} shots, {total} frames, {length:.2f} s. Board copy {size / 1048576:.1f} MiB.")
    for c, (_, hold) in zip(cuts, parts):
        if hold > 1.5 / fps:
            print(f"LOOK {c['card']}: its clip is {hold:.2f} s too short, so the last frame stands still")
    if abs(have - length) > .05:
        print(f"LOOK the sound is {have:.2f} s and the picture {length:.2f} s")
    log = run(["ffmpeg", "-hide_banner", "-nostats", "-i", cut, "-vf", "blackdetect=d=0.05,freezedetect=n=-60dB:d=0.5",
               "-af", "silencedetect=n=-50dB:d=0.5", "-f", "null", "-"])
    for word, name in (("black_start", "black picture"), ("freeze_start", "still picture"), ("silence_start", "no sound")):
        for t in re.findall(word + r":\s*([0-9.]+)", log):
            on = next((c["card"] for c in cuts if c["t0"] <= float(t) + 1e-3 < c["t1"]), "the end")
            print(f"LOOK {name} from {float(t):.2f} s ({on})")


def sheet_frames(cut, picks, fps, out):
    uniq = sorted(set(picks))
    tmp = tempfile.mkdtemp(prefix="draft-sheet-")
    script = os.path.join(tmp, "f.txt")
    # in groups: ffmpeg refuses one sum of more than about a hundred parts
    sums = ["+".join(f"eq(n,{f})" for f in uniq[i:i + 50]) for i in range(0, len(uniq), 50)]
    open(script, "w").write("select='" + "+".join(f"({s})" for s in sums) + "',scale=200:-2")
    run(["ffmpeg", "-y", "-v", "error", "-i", cut, "-an", "-/filter:v", script, "-fps_mode", "passthrough", os.path.join(tmp, "u%05d.png")])
    where = {f: os.path.join(tmp, f"u{i + 1:05d}.png") for i, f in enumerate(uniq)}
    for i, f in enumerate(picks):
        os.link(where[f], os.path.join(tmp, f"p{i + 1:05d}.png"))
    run(["ffmpeg", "-y", "-v", "error", "-i", os.path.join(tmp, "p%05d.png"), "-vf", "tile=12x2:padding=4", "-q:v", "3",
         "-fps_mode", "passthrough", os.path.join(out, "sheet_%02d.jpg")])


def moment(cut, t, out, marks=None):
    num, den = map(int, probe(cut, "r_frame_rate").split("/"))
    fps, last = num / den, int(probe(cut, "nb_read_packets")) - 1
    here = min(last, max(0, math.floor(t * fps + 1e-3)))
    args = ["ffmpeg", "-y", "-v", "error"]
    for f in (here - round(fps / 2), here, here + round(fps / 2)):
        args += ["-ss", f"{max(0, (min(last, max(0, f)) - .5) / fps):.5f}", "-i", cut]
    if marks:
        args += ["-i", marks]
    small = "scale=540:-2,setsar=1"
    g = f"[0:v]{small}[a];[1:v]{small}[b0];[2:v]{small}[c];"
    g += "[3:v]scale=540:-2[m];[b0][m]overlay=0:0[b];" if marks else "[b0]null[b];"
    run(args + ["-filter_complex", g + "[a][b][c]hstack=inputs=3", "-frames:v", "1", "-q:v", "3", out])
    print(f"{out}: frame {here} at {here / fps:.2f} s in the middle")


if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) == 3 and a[0] == "make":
        make(a[1], a[2])
    elif len(a) in (4, 6) and a[0] == "moment":
        moment(a[1], float(a[2]), a[3], a[5] if len(a) == 6 and a[4] == "--marks" else None)
    else:
        sys.exit(__doc__)
