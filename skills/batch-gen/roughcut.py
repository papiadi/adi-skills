"""Rough cut: lay a batch's clips in order onto its song or voiceover track, as one MP4 to review.

Usage: python3 roughcut.py <plan.json> <out folder>

plan.json:
{
  "audio": [{"path": "<file>", "from": 0.0, "to": 19.56}, ...],   joined in order
  "cuts":  [{"card": "2_1", "label": "2.1 · ...", "file": "<mp4>", "t0": 19.56, "t1": 23.4}, ...]
}
Each cut fills t0..t1 on the timeline with its clip from the clip's start; a clip shorter than its slot
holds its last frame. Cuts must run back to back from 0. Writes <out>/roughcut.mp4 (1080x1920, 24 fps,
the plan's audio only), <out>/roughcut_review.mp4 (720 wide, under the page's 32 MiB) and <out>/cuts.json (the cut list the review page shows under each comment).
"""
import json, os, subprocess, sys, tempfile

def run(args):
    subprocess.run(args, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)

def main(plan_path, out):
    plan = json.load(open(plan_path))
    os.makedirs(out, exist_ok=True)
    cuts = plan["cuts"]
    t = 0.0
    for c in cuts:
        assert abs(c["t0"] - t) < 1e-3, f"gap or overlap before {c['card']} at {c['t0']} (expected {t})"
        assert c["t1"] > c["t0"], c["card"]
        assert os.path.exists(c["file"]), c["file"]
        t = c["t1"]
    tmp = tempfile.mkdtemp(prefix="roughcut-")
    parts = []
    for i, c in enumerate(cuts):
        d = round(c["t1"] - c["t0"], 3)
        p = os.path.join(tmp, f"{i:03d}.mp4")
        run(["ffmpeg", "-y", "-v", "error", "-i", c["file"], "-an",
             "-vf", "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=24,"
                    f"tpad=stop_mode=clone:stop_duration={d},trim=duration={d},setpts=PTS-STARTPTS",
             "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", p])
        parts.append(p)
    lst = os.path.join(tmp, "list.txt")
    open(lst, "w").write("".join(f"file '{p}'\n" for p in parts))
    video = os.path.join(tmp, "video.mp4")
    run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", video])
    ins, chains = [], []
    for i, a in enumerate(plan["audio"]):
        ins += ["-i", a["path"]]
        chains.append(f"[{i+1}:a]atrim={a['from']}:{a['to']},asetpts=PTS-STARTPTS,aresample=48000[a{i}]")
    n = len(plan["audio"])
    fc = ";".join(chains) + ";" + "".join(f"[a{i}]" for i in range(n)) + f"concat=n={n}:v=0:a=1[aout]"
    final = os.path.join(out, "roughcut.mp4")
    run(["ffmpeg", "-y", "-v", "error", "-i", video] + ins +
        ["-filter_complex", fc, "-map", "0:v", "-map", "[aout]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
         "-t", str(t), "-movflags", "+faststart", final])
    review = os.path.join(out, "roughcut_review.mp4")  # the review page holds files up to 32 MiB
    run(["ffmpeg", "-y", "-v", "error", "-i", final, "-vf", "scale=720:1280", "-c:v", "libx264", "-preset", "veryfast",
         "-crf", "27", "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", review])
    assert os.path.getsize(review) < 32 * 1024 * 1024, f"{review} is over 32 MiB"
    json.dump([{"card": c["card"], "label": c["label"], "t0": c["t0"], "t1": c["t1"]} for c in cuts],
              open(os.path.join(out, "cuts.json"), "w"), indent=1)
    print(f"{final}: {len(cuts)} cuts, {t:.2f} s")

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
