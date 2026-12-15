#!/usr/bin/env python3
"""python3 test_draft.py : proves draft.py on made-up clips. Needs ffmpeg."""
import json, os, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
D = tempfile.mkdtemp(prefix="draft-test-")
bad = 0


def check(ok, what):
    global bad
    bad += not ok
    print("ok  " if ok else "FAIL", what)


def ff(*a):
    subprocess.run(["ffmpeg", "-y", "-v", "error", *a], check=True)


def draft(*a):
    return subprocess.run([sys.executable, os.path.join(HERE, "draft.py"), *a], capture_output=True, text=True)


def pixel(f, n, x=540, y=960):
    """the colour at frame n, counted from the start"""
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-vf", f"select=eq(n\\,{n}),crop=2:2:{x}:{y},scale=1:1", "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    return tuple(r)


def like(c, name):
    want = {"red": (255, 0, 0), "lime": (0, 255, 0), "blue": (0, 0, 255), "white": (255, 255, 255)}[name]
    return len(c) == 3 and all(abs(a - b) < 60 for a, b in zip(c, want))


def tone(f, at):
    """how many times the sound crosses zero in 0.2 s: its pitch"""
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(at), "-t", "0.2", "-i", f, "-ac", "1", "-ar", "8000", "-f", "s16le", "-"], capture_output=True).stdout
    s = [int.from_bytes(raw[i:i + 2], "little", signed=True) for i in range(0, len(raw) - 1, 2)]
    return sum((a < 0) != (b < 0) for a, b in zip(s, s[1:])) / .4


p = lambda n: os.path.join(D, n)
# red then white inside one clip, 24 fps, with its own sound; a 720p green clip; a short blue clip
ff("-f", "lavfi", "-i", "color=red:s=1080x1920:r=24:d=1", "-f", "lavfi", "-i", "color=white:s=1080x1920:r=24:d=2", "-f", "lavfi", "-i", "sine=3000:d=3",
   "-filter_complex", "[0][1]concat=n=2[v]", "-map", "[v]", "-map", "2", "-pix_fmt", "yuv420p", p("a.mp4"))
ff("-f", "lavfi", "-i", "testsrc2=s=720x1280:r=30:d=3", "-vf", "drawbox=0:0:iw:ih:lime:fill", "-pix_fmt", "yuv420p", p("b.mp4"))
ff("-f", "lavfi", "-i", "color=blue:s=1080x1920:r=30:d=0.5", "-pix_fmt", "yuv420p", p("c.mp4"))
ff("-f", "lavfi", "-i", "sine=400:d=3", p("s1.wav"))
ff("-f", "lavfi", "-i", "sine=800:d=5", p("s2.wav"))
plan = {"fps": 30, "audio": [{"path": p("s1.wav"), "from": 0, "to": 1.5}, {"path": p("s2.wav"), "from": 1, "to": 3.5}],
        "cuts": [{"card": "A", "label": "1 · red", "file": p("a.mp4"), "t0": 0, "t1": .5},
                 {"card": "B", "label": "2 · white", "file": p("a.mp4"), "from": 1.0, "t0": .5, "t1": 1.5},
                 {"card": "C", "label": "3 · green", "file": p("b.mp4"), "t0": 1.5, "t1": 3},
                 {"card": "D", "label": "4 · short", "file": p("c.mp4"), "t0": 3, "t1": 4}]}


def save(pl, name="plan.json"):
    json.dump(pl, open(p(name), "w"))
    return p(name)


r = draft("make", save(plan), p("out"))
cut, board = p("out/cut.mp4"), p("out/board.mp4")
check(r.returncode == 0, "a good plan builds " + r.stderr[-300:])
info = subprocess.run(["ffprobe", "-v", "error", "-count_packets", "-select_streams", "v", "-show_entries", "stream=width,height,r_frame_rate,nb_read_packets", "-of", "csv=p=0", cut], capture_output=True, text=True).stdout.strip()
check(info == "1080,1920,30/1,120", f"the cut is 1080x1920, 30 fps, 120 frames ({info})")
first_last = [(0, "red"), (14, "red"), (15, "white"), (44, "white"), (45, "lime"), (89, "lime"), (90, "blue"), (119, "blue")]
check(all(like(pixel(cut, n), c) for n, c in first_last), "every shot starts and ends on its own frame, and 'from' skips into the clip")
check(all(like(pixel(board, n, 360, 640), c) for n, c in first_last), "the board copy has the same frames")
check(abs(tone(cut, .6) - 400) < 30 and abs(tone(cut, 2.5) - 800) < 30, "only the plan's sound plays, each piece in its place")
check("LOOK D" in r.stdout and "0.50 s too short" in r.stdout, "a clip shorter than its slot is reported")
check("LOOK still picture" in r.stdout, "a picture that stands still is reported")
check(os.path.getsize(board) < 32 * 2**20 and os.path.exists(p("out/sheet_01.jpg")), "the board copy fits and the sheet is there")
cuts = json.load(open(p("out/cuts.json")))
check([c["card"] for c in cuts] == list("ABCD") and cuts[2] == {"card": "C", "label": "3 · green", "t0": 1.5, "t1": 3.0}, "cuts.json says what is on screen when")

for name, change, want in (
        ("a gap between shots", lambda q: q["cuts"][2].update(t0=1.6), "C: starts at 1.6"),
        ("a missing clip", lambda q: q["cuts"][1].update(file=p("none.mp4")), "B: clip not found"),
        ("a missing song", lambda q: q["audio"][0].update(path=p("none.wav")), "Sound file not found"),
        ("a start past the clip's end", lambda q: q["cuts"][1].update({"from": 9}), "B: no picture at 9"),
        ("a shot of no length", lambda q: q["cuts"][0].update(t1=0), "A: ends at 0")):
    q = json.loads(json.dumps(plan))
    change(q)
    r = draft("make", save(q, "bad.json"), p("bad"))
    check(r.returncode != 0 and want in r.stderr, f"{name} stops it and names the shot {r.stderr[-120:] if want not in r.stderr else ''}")
# a real cut has 70 shots or more: the sheets must hold them all, in order
q = {"fps": 30, "audio": [{"path": p("s2.wav"), "from": 0, "to": 5}],
     "cuts": [{"card": f"S{i}", "label": "x", "file": p("c.mp4") if i == 74 else p("b.mp4"), "t0": round(i / 15, 4), "t1": round((i + 1) / 15, 4)} for i in range(75)]}
r = draft("make", save(q, "many.json"), p("many"))
last = p("many/sheet_10.jpg")
check(r.returncode == 0 and os.path.exists(last) and not os.path.exists(p("many/sheet_11.jpg")), "75 shots fill ten sheets " + r.stderr[-200:])
check(os.path.exists(last) and like(pixel(last, 0, 6 * 204 + 100, 180), "blue") and like(pixel(last, 0, 3 * 204 + 100, 180), "lime"), "the last shot sits in its own place on the last sheet")
q = json.loads(json.dumps(plan))
q["audio"][1]["to"] = 2.5
check("LOOK the sound is 3.00 s" in draft("make", save(q, "bad.json"), p("bad")).stdout, "a song shorter than the picture is reported")

ff("-f", "lavfi", "-i", "color=black@0:s=1080x1920,format=rgba,drawbox=500:900:80:120:blue@1:fill:replace=1", "-frames:v", "1", p("marks.png"))
r = draft("moment", cut, "0.5", p("m.jpg"), "--marks", p("marks.png"))
check("frame 15 " in r.stdout, "a comment at 0.5 s is about frame 15, the new shot's first")
check(like(pixel(p("m.jpg"), 0, 270, 480), "red") and like(pixel(p("m.jpg"), 0, 810, 300), "white") and like(pixel(p("m.jpg"), 0, 810, 480), "blue") and like(pixel(p("m.jpg"), 0, 1350, 480), "white"),
      "its picture shows before, the frame with the drawing on it, and after")
check("frame 119 " in draft("moment", cut, "99", p("m2.jpg")).stdout and "frame 0 " in draft("moment", cut, "0", p("m3.jpg")).stdout, "a comment at either end still has a picture")
print("PASS" if not bad else f"{bad} FAILED")
sys.exit(bool(bad))
