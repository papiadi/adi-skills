#!/usr/bin/env python3
"""The lines of the script and the sound they are said or sung in: when each one starts, how many clips
it needs, and the cut that follows from the approved clips. Part of /batch-gen.

  python3 lines.py time  <batch folder> --ad 1A --sound <song or voiceover> [--words words.json]
        Finds every line of lines.json in the sound and saves the times in times.json. One call for each
        finished recording. It also puts the copy the page plays in sound/. Read every LOOK it prints.
        One file that holds several ads (a voiceover: every hook in order, then the body): --ad 1A,1B,1C.
        --words: the words already heard, as [{"word", "from", "to"}], instead of listening here.
  python3 lines.py page  <batch folder> [--blocks "Block 2,Block 3"]
        Writes page_lines.json, ready for the review page: one document per line, and what the sound card plays.
        Prints how many clips each line starts with, the words each clip covers and how long it has to be.
  python3 lines.py split <batch folder> <line id> <n>
        Where each of n clips of one line starts, when the editor asked for another one or dropped one.
  python3 lines.py cut   <batch folder> --ad 1A [--cards saved_cards.json]
        Writes roughcut/plan_1A.json for roughcut.py and /draft from the approved clips: each line's clips at
        that line's time, back to back. It uses the cards and lines this chat last read from the page, so read both first.

lines.json: [{"id": "2.1", "block": "Block 2", "line": "My bowl's water sits there all day.", "idea": "…", "ads": ["1A", "1C"]}, …]
in script order. "ads" names the recordings the line is in, and is left out when it is in all of them. A line that needs
other pictures in one of them is a line of its own ("2.1b"). A stretch with no words that needs its own picture:
{"id": "4.m", "line": "", "after": 3.5} starts 3.5 s after the start of the line before it.
"""
import argparse
import array
import hashlib
import json
import math
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
TWO_CLIPS_FROM = 4.0    # a line longer than this starts with two clips (Adi, 2026-12-17)
WORDLESS = 3.0          # seconds without a word that deserve a look
NUMBERS = dict(zip("zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split(), range(20)))
NUMBERS.update(zip("twenty thirty forty fifty sixty seventy eighty ninety".split(), range(20, 100, 10)))


class Stop(Exception):
    """A refusal, in words for the chat."""


def norm(word):
    w = re.sub(r"[^a-z0-9]", "", word.lower())
    return str(NUMBERS[w]) if w in NUMBERS else w


def tokens(text):
    """[(word as written, word to compare)]: a hyphen splits, because people say the parts."""
    return [(w, norm(w)) for w in re.split(r"[\s\-–—]+", text) if norm(w)]


def alike(a, b):
    """2 the same, 1 close (heard 'fountain' for 'fountains'), -1 another word."""
    if a == b:
        return 2
    if min(len(a), len(b)) < 3:
        return -1
    row = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        prev, row[0] = row[0], i
        for j, y in enumerate(b, 1):
            prev, row[j] = row[j], min(row[j] + 1, row[j - 1] + 1, prev + (x != y))
    return 1 if row[-1] <= max(len(a), len(b)) * 0.34 else -1


def pair(said, heard):
    """For each word of the script the heard word it is, or None. Keeps the order of both, so a chorus that
    comes back is never matched to the wrong turn."""
    n, m, skip = len(said), len(heard), -0.6
    score = [[0.0] * (m + 1) for _ in range(n + 1)]
    step = [[0] * (m + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        score[i][0], step[i][0] = skip * i, 1
    for j in range(1, m + 1):
        score[0][j], step[0][j] = skip * j, 2
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            s = alike(said[i - 1], heard[j - 1])
            score[i][j], step[i][j] = max((score[i - 1][j - 1] + s, 0), (score[i - 1][j] + skip, 1), (score[i][j - 1] + skip, 2))
    out, i, j = [None] * n, n, m
    while i or j:
        if step[i][j] == 0:
            i, j = i - 1, j - 1
            if alike(said[i], heard[j]) > 0:
                out[i] = j
        elif step[i][j] == 1:
            i -= 1
        else:
            j -= 1
    return out


def read_lines(batch):
    p = batch / "lines.json"
    if not p.exists():
        raise Stop(f"{p} is missing. Write every line of the script there first, in order (the format is at the top of lines.py).")
    ls = json.loads(p.read_text(encoding="utf-8"))
    seen = set()
    for l in ls:
        if not l.get("id") or l["id"] in seen:
            raise Stop(f"Every line in lines.json needs an id of its own. Look at: {l.get('id') or l.get('line')}")
        seen.add(l["id"])
    return ls


def of_ad(ls, *ads):
    for ad in ads:
        if not [l for l in ls if ad in (l.get("ads") or [ad])]:
            raise Stop(f"No line in lines.json is in {ad}.")
    return [l for l in ls if not l.get("ads") or set(ads) & set(l["ads"])]


def read_times(batch):
    p = batch / "times.json"
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}


def key(line_id):
    """A line's name on the page: 2.1 is the document lines/2_1, and its first clip the card 2_1."""
    return re.sub(r"[^A-Za-z0-9]+", "_", line_id).strip("_")


def loudness(src, a, b, step=0.01):
    """How loud the voice's part of the sound is from a to b seconds, in dB, one number per step."""
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{a:.3f}", "-t", f"{b - a:.3f}", "-i", str(src), "-af",
                          "aformat=channel_layouts=mono,highpass=f=300,lowpass=f=3400", "-ar", "8000", "-f", "s16le", "-"], capture_output=True).stdout
    x, n = array.array("h"), int(8000 * step)
    x.frombytes(raw[:len(raw) // 2 * 2])
    return [10 * math.log10(sum(v * v for v in x[i:i + n]) / n + 50) for i in range(0, len(x) - n + 1, n)]


def first_word(src, word, from_, to, sure=True):
    """Where a line's first word really starts. After a pause or a held note, speech-to-text stretches it back: on the
    Country Vet song up to 1.6 s early. So it starts where the voice comes in, near where the word ends."""
    if to - from_ <= 0.35:
        return from_
    a = max(from_, to - max(0.5, 0.1 + 0.08 * len(word)))
    mean, k = lambda xs: sum(xs) / max(1, len(xs)), 10
    begin = max(0.0, a - 0.1)
    db = loudness(src, begin, to + 0.1)
    rise, at = max(((mean(db[i:i + k]) - mean(db[i - k:i]), i) for i in range(k, len(db) - k - 3)), default=(0, 0))
    if rise > 5:
        return round(begin + at / 100, 2)
    if sure and a - from_ > 0.25 and mean(loudness(src, from_ + 0.1, a)) > mean(loudness(src, a, to)) - 3:
        return from_  # the voice was there all along: a held note
    return a


def place(lines, heard, length, src=None):
    """Times for every line from the heard words. Returns ({line id: {t0, t1, end, words}}, [things to look at])."""
    said = [(k, w, n) for k, l in enumerate(lines) for w, n in tokens(l.get("line") or "")]
    found = pair([n for _, _, n in said], [norm(h["word"]) for h in heard])
    per, look = [[] for _ in lines], []
    for (k, w, _), j in zip(said, found):
        per[k].append([w, None, None] if j is None else [w, heard[j]["from"], heard[j]["to"]])
    start = [None] * len(lines)
    for k, words in enumerate(per):
        hit = [i for i, w in enumerate(words) if w[1] is not None]
        if hit:
            before = max((w[2] for p in per[:k] for w in p if w[2] is not None), default=0.0)
            # A first word that wasn't heard still takes its time, and never starts inside the line before.
            if hit[0] == 0 and src:
                words[0][1] = first_word(src, words[0][0], words[0][1], words[0][2], not k or not per[k - 1] or per[k - 1][-1][1] is not None)
            start[k] = words[0][1] if hit[0] == 0 else max(before, words[hit[0]][1] - 0.3 * hit[0])
        if words and len(hit) * 2 < len(words):
            look.append(f"LOOK {lines[k]['id']}: only {len(hit)} of its {len(words)} words were heard (\"{lines[k]['line'][:60]}\"). "
                        "Is it sung right, and is its time right?")
        elif [w for w in words if w[1] is None]:
            look.append(f"look {lines[k]['id']}: not heard: " + ", ".join(w[0] for w in words if w[1] is None))
    for k, l in enumerate(lines):  # a stretch with no words
        if not per[k] and k and start[k - 1] is not None:
            start[k] = start[k - 1] + float(l.get("after") or 0)
    if all(s is None for s in start):
        raise Stop("None of the script's words were heard in this sound. Is it the right file?")
    for k in range(len(lines)):  # a line nobody heard: its share of the room between its neighbours
        if start[k] is None:
            a = next(i for i in range(k, -2, -1) if i < 0 or start[i] is not None)
            b = next((i for i in range(k, len(lines)) if start[i] is not None), len(lines))
            left, right = (start[a] if a >= 0 else 0.0), (start[b] if b < len(lines) else length)
            size = [max(1, len(per[i])) for i in range(max(a, 0), b)]
            start[k] = left + (right - left) * sum(size[:k - max(a, 0)]) / sum(size)
    out = {}
    for k, l in enumerate(lines):
        t0, t1 = (0.0 if k == 0 else start[k]), (start[k + 1] if k + 1 < len(lines) else length)
        if t1 - t0 < 0.2:
            look.append(f"LOOK {l['id']}: it got only {t1 - t0:.2f} s, so its time is wrong.")
        end = max((w[2] for w in per[k] if w[2] is not None), default=t0)
        if k == 0 and start[0] > WORDLESS / 2:
            look.append(f"LOOK {l['id']}: nothing is said in the first {start[0]:.1f} s.")
        if t1 - end > WORDLESS and per[k]:
            look.append(f"LOOK {l['id']}: {t1 - end:.1f} s without a word after it. Shorten the sound there, or give the stretch its own line with \"after\".")
        out[l["id"]] = {"t0": round(t0, 2), "t1": round(t1, 2), "end": round(end, 2), "words": per[k]}
    extra = [h for j, h in enumerate(heard) if j not in set(found)]
    run = []
    for h in extra + [{"word": "", "from": 1e9, "to": 1e9}]:
        if run and h["from"] - run[-1]["to"] > 1.0:
            if len(run) >= 4:
                look.append(f"LOOK {run[0]['from']:.1f} s: words that aren't in the script: \"" + " ".join(x["word"] for x in run) + '"')
            run = []
        run.append(h)
    return out, look


def split(line, n):
    """Where n clips of a line start, in seconds into it: on the start of a word, after a comma or a full stop when one is near."""
    t0, length = line["t0"], line["t1"] - line["t0"]
    words, starts = line["words"], [0.0]
    for k in range(1, n):
        want = length * k / n
        options = [(abs(words[i][1] - t0 - want) - (0.15 * length if re.search(r"[,.;:!?…]['\"”’)]*$", words[i - 1][0]) else 0), words[i][1] - t0)
                   for i in range(1, len(words)) if words[i][1] is not None and words[i][1] - t0 - starts[-1] >= min(1.0, length / n / 2) and t0 + length - words[i][1] >= min(1.0, length / n / 2)]
        near = min(options, default=None)
        starts.append(round(near[1] if near and abs(near[1] - want) <= length / n * 0.6 else want, 2))
    return starts


def parts(line, starts):
    """What is said in each clip: [(from, to, words)]."""
    ends = starts[1:] + [round(line["t1"] - line["t0"], 2)]
    out, last = [], 0
    for a, b in zip(starts, ends):
        ws = []
        while last < len(line["words"]) and (line["words"][last][1] is None or line["words"][last][1] - line["t0"] < b - 0.01 or b == ends[-1]):
            ws.append(line["words"][last][0]); last += 1
        out.append((a, b, " ".join(ws)))
    return out


def clock(s):
    return f"{int(s // 60)}:{s % 60:05.2f}"


# ---------- commands ----------

def cmd_time(a):
    batch, src = a.batch, Path(a.sound).expanduser().resolve()
    if not src.is_file():
        raise Stop(f"There is no file {src}.")
    ads = [x.strip() for x in a.ad.split(",") if x.strip()]
    lines = of_ad(read_lines(batch), *ads)
    sys.path.insert(0, str(HERE))
    import recheck
    length = recheck.duration(src)
    heard = json.loads(Path(a.words).expanduser().read_text(encoding="utf-8")) if a.words else recheck.heard_words(src, " ".join(l.get("line") or "" for l in lines))
    if heard is None:
        raise Stop("This computer has no speech-to-text, so the lines can't be found in the sound (SETUP.md, step 2).")
    got, look = place(lines, heard, length, None if a.words else src)
    digest = hashlib.sha256(src.read_bytes()).hexdigest()
    out = batch / "sound"
    out.mkdir(exist_ok=True)
    name = re.sub(r"[^A-Za-z0-9_-]+", "-", a.ad).strip("-") or "sound"
    page = out / f"{name}-{digest[:6]}.mp3"  # a new recording gets a new name, so no browser plays the old one
    if src.suffix.lower() == ".mp3":
        shutil.copyfile(src, page)
    else:
        r = subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(src), "-vn", "-b:a", "192k", str(page)], capture_output=True, text=True)
        if r.returncode:
            raise Stop("The copy for the page could not be made: " + r.stderr.strip()[-300:])
    times = read_times(batch)
    for ad in ads:  # one file can hold several ads: each gets its own lines of it
        times[ad] = {"sound": str(src), "sha": digest, "page": f"sound/{page.name}", "length": round(length, 2), "lines": {l["id"]: got[l["id"]] for l in of_ad(lines, ad)}}
    old = [p for p in out.glob("*.mp3") if re.fullmatch(r".+-[0-9a-f]{6}\.mp3", p.name) and f"sound/{p.name}" not in {t["page"] for t in times.values()}]
    for p in old:
        p.unlink()
    (batch / "times.json").write_text(json.dumps(times, indent=1, ensure_ascii=False), encoding="utf-8")
    for l in lines:
        g = got[l["id"]]
        print(f"{l['id']:7} {clock(g['t0'])} to {clock(g['t1'])}  {g['t1'] - g['t0']:4.1f} s  {l.get('line') or '(no words)'}")
    print("\n".join(look) if look else "Every word of the script was heard.")
    print(f"{a.ad}: {len(lines)} lines in {clock(length)}. Put {page} on the page as sound/{page.name}" + (f", and take {', '.join('sound/' + p.name for p in old)} off it." if old else "."))


def home_of(line_id, times, ls):
    """The recording a line is heard in on the page: the first one it is in."""
    l = next((x for x in ls if x["id"] == line_id), None)
    if not l:
        raise Stop(f"There is no line {line_id} in lines.json.")
    for ad, t in times.items():
        if ad in (l.get("ads") or [ad]) and line_id in t["lines"]:
            return ad, t
    return None, None


def cmd_page(a):
    ls, times = read_lines(a.batch), read_times(a.batch)
    if not times:
        raise Stop("No sound has been timed yet. Run lines.py time first.")
    blocks = [b.strip() for b in a.blocks.split(",")] if a.blocks else None
    docs, silent, total = [], [], 0
    for n, l in enumerate(ls, 1):
        ad, t = home_of(l["id"], times, ls)
        d = {"order": n, "label": l["id"], "block": l.get("block") or "", "text": l.get("line") or "(no words)"}
        if not t:
            silent.append(l["id"])
            docs.append({"op": "merge", "path": f"lines/{key(l['id'])}", "data": d})
            continue
        g = t["lines"][l["id"]]
        docs.append({"op": "merge", "path": f"lines/{key(l['id'])}", "data": {**d, "sound": t["page"], "t0": g["t0"], "t1": g["t1"]}})
        if blocks and l.get("block") not in blocks:
            continue
        count = 2 if g["t1"] - g["t0"] > TWO_CLIPS_FROM else 1
        total += count
        for k, (x, y, words) in enumerate(parts(g, split(g, count)), 1):
            print(f"{l['id']:7} clip {k} of {count}  card {key(l['id'])}{'' if k == 1 else f'_{k}'}  at {x:.2f}  {longest(l['id'], k, count, times):.1f} s  {words or l.get('line') or '(no words)'}")
    heard = {}  # what is in each file, once, also when it holds several ads
    for ad, t in times.items():
        label, its = heard.setdefault(t["page"], ([], {}))
        label.append(ad); its.update(t["lines"])
    takes = [{"sound": f, "label": ", ".join(label), "lines": [{"t0": its[l["id"]]["t0"], "text": l.get("line") or "(no words)", **({"who": l["who"]} if l.get("who") else {})} for l in ls if l["id"] in its]}
             for f, (label, its) in heard.items()]
    out = a.batch / "page_lines.json"
    out.write_text(json.dumps({"lines": docs, "takes": takes}, indent=1, ensure_ascii=False), encoding="utf-8")
    print(f"{len(ls)} lines, {total} clips to start with. The seconds are the longest the clip is needed in any recording. Saved: {out}")
    if silent:
        print("Not in any recording yet: " + ", ".join(silent))


def longest(line_id, k, count, times):
    """The longest stretch clip k has to fill, over every recording the line is in."""
    out = 0.0
    for t in times.values():
        g = t["lines"].get(line_id)
        if g:
            x, y, _ = parts(g, split(g, count))[k - 1]
            out = max(out, y - x)
    return out


def cmd_split(a):
    ls, times = read_lines(a.batch), read_times(a.batch)
    ad, t = home_of(a.line, times, ls)
    if not t:
        raise Stop(f"{a.line} has no sound yet.")
    if a.n < 1:
        raise Stop("A line keeps at least one clip.")
    g = t["lines"][a.line]
    for k, (x, y, words) in enumerate(parts(g, split(g, a.n)), 1):
        print(f"clip {k} of {a.n}: at {x:.2f}, {longest(a.line, k, a.n, times):.1f} s, \"{words}\"")


def documents(text):
    """Every {"id", "data"} in what a page read gave back: a list, or one JSON document per line inside other text."""
    def walk(x):
        if isinstance(x, dict):
            if isinstance(x.get("data"), dict) and x.get("id"):
                yield x
            else:
                for v in x.values():
                    yield from walk(v)
        elif isinstance(x, list):
            for v in x:
                yield from walk(v)
    try:
        yield from walk(json.loads(text))
        return
    except ValueError:
        pass
    for row in text.splitlines():
        row = row.strip().rstrip(",")
        if row.startswith("{"):
            try:
                yield from walk(json.loads(row))
            except ValueError:
                pass


def texts(x):
    if isinstance(x, str):
        yield x
    elif isinstance(x, list):
        for v in x:
            yield from texts(v)
    elif isinstance(x, dict):
        for v in x.values():
            yield from texts(v)


def newest_docs(docs, into):
    for d in docs:
        had = into.get(d["id"])
        if not had or (d.get("version") or 0) >= (had.get("version") or 0):
            into[d["id"]] = d


def read_in_chat(names, collection):
    """What this chat read of one collection of the batch's page, the newest version of each document, from the chat's own log."""
    sid = os.environ.get("CLAUDE_CODE_SESSION_ID")
    logs = sorted((Path(os.environ.get("CLAUDE_CONFIG_DIR") or Path.home() / ".claude") / "projects").glob(f"*/{sid}.jsonl")) if sid else []
    calls, cards = set(), {}
    for log in logs:
        with open(log, encoding="utf-8") as f:
            for row in f:
                if "tool_use" not in row and "tool_result" not in row:
                    continue
                try:
                    content = (json.loads(row).get("message") or {}).get("content")
                except (ValueError, AttributeError):
                    continue
                for c in content if isinstance(content, list) else []:
                    if not isinstance(c, dict):
                        continue
                    if c.get("type") == "tool_use":
                        given = json.dumps(c.get("input"))
                        if any(n in given for n in names) and re.search(rf'"{collection}[/"]', given) and "ops" not in (c.get("input") or {}):
                            calls.add(c["id"])
                    elif c.get("type") == "tool_result" and c.get("tool_use_id") in calls:
                        for t in texts(c.get("content")):
                            saved = re.search(r"(?:saved to|Output has been saved to):? (\S+\.(?:txt|json))", t)  # a long answer is kept in a file
                            if saved and Path(saved.group(1)).is_file():
                                t = "\n".join(texts(load_loose(saved.group(1))))
                            newest_docs(documents(t), cards)
    return cards


def load_loose(path):
    raw = Path(path).read_text(encoding="utf-8")
    try:
        return json.loads(raw)
    except ValueError:
        return raw


def cmd_cut(a):
    ls, times = read_lines(a.batch), read_times(a.batch)
    if a.ad not in times:
        raise Stop(f"{a.ad} has no sound yet. Timed so far: {', '.join(times) or 'none'}.")
    book = json.loads((a.batch / "checks.json").read_text(encoding="utf-8")) if (a.batch / "checks.json").exists() else {}
    cards, asked = {}, {}
    if a.cards:
        newest_docs(documents(Path(a.cards).expanduser().read_text(encoding="utf-8")), cards)
    else:
        boards = Path(os.environ.get("BATCH_GEN_HOME") or Path.home() / ".claude" / "batch-gen") / "boards.json"
        names = {book.get("board")} | {n for n, p in (json.loads(boards.read_text(encoding="utf-8")) if boards.exists() else {}).items() if p == str(a.batch)}
        cards, asked = read_in_chat(names - {None}, "cards"), read_in_chat(names - {None}, "lines")
    if not cards:
        raise Stop("No cards were read from this page in this chat. Read the collections cards and lines first (db_list, every page of them), then run this again.")
    files = {}
    for i in book.get("items") or []:
        files.setdefault(i["job"], i["file"])
        if (i.get("verdict") or {}).get("result") == "pass":
            files[i["job"]] = i["file"]
    files.update(json.loads(Path(a.files).expanduser().read_text(encoding="utf-8")) if a.files else {})
    t, cuts, missing, look = times[a.ad], [], [], []
    sys.path.insert(0, str(HERE))
    import recheck
    mine = [l for l in of_ad(ls, a.ad) if l["id"] in t["lines"]]
    audio, begins, at = [], {}, 0.0  # the stretches of the file this ad plays, and where each line starts in the cut
    for l in mine:
        g = t["lines"][l["id"]]
        if audio and abs(audio[-1]["to"] - g["t0"]) < 0.005:
            audio[-1]["to"] = g["t1"]
        else:
            audio.append({"path": t["sound"], "from": g["t0"], "to": g["t1"]})
        begins[l["id"]], at = at, round(at + g["t1"] - g["t0"], 3)
    for l in mine:
        g, k = t["lines"][l["id"]], key(l["id"])
        own = sorted(((c, d["data"]) for c, d in cards.items() if d["data"].get("line_id") == k and d["data"].get("status") != "discarded" and not d["data"].get("info")),
                     key=lambda x: (x[1].get("clip") or 0, x[1].get("order") or 0, x[0]))
        if (asked.get(k) or {}).get("data", {}).get("want"):
            missing.append(f"  {l['id']}: the editor asked for another clip that isn't made yet")
        if not own:
            missing.append(f"  {l['id']}: no clip. \"{l.get('line') or '(no words)'}\"")
            continue
        page_ad, home = home_of(l["id"], times, ls)
        hl = home["lines"][l["id"]]["t1"] - home["lines"][l["id"]]["t0"]
        ats = [0.0] + [d.get("at") for _, d in own[1:]]
        if all(isinstance(x, (int, float)) for x in ats) and all(p < q for p, q in zip(ats, ats[1:] + [hl])):
            ats = [x * (g["t1"] - g["t0"]) / hl for x in ats]  # the same place in the line, also where it is sung slower
        else:
            ats = split(g, len(own))
        ends = ats[1:] + [g["t1"] - g["t0"]]
        for n, ((card, d), x, y) in enumerate(zip(own, ats, ends), 1):
            video = d.get("video") or {}
            if d.get("pick_video"):
                video = next((o for o in [video, *(d.get("old_videos") or [])] if o.get("url") == d["pick_video"]), video)
            job, kind = video.get("job"), "clip"
            if not video.get("url"):
                v = (d.get("versions") or [{}])[d.get("pick") if isinstance(d.get("pick"), int) else -1]
                job, kind = (v.get("takes") or [v])[d.get("pick_take") or 0].get("job"), "picture"
            name = f"{l['id']}{f' clip {n}' if len(own) > 1 else ''} ({card})"
            if d.get("status") != "approved" or (kind == "picture" and d.get("needs_clip")):
                missing.append(f"  {name}: " + ("the still is approved, its clip isn't made" if d.get("status") == "approved" else f"not approved yet ({d.get('status')})"))
                continue
            f = files.get(job)
            if not f or not Path(f).is_file():
                missing.append(f"  {name}: the approved {kind}'s file isn't on this computer (job {str(job)[:8]}). Download it, and give its place in --files.")
                continue
            t0 = cuts[-1]["t1"] if cuts else 0.0
            t1 = round(begins[l["id"]] + (y if n < len(own) else g["t1"] - g["t0"]), 3)
            if kind == "clip" and recheck.duration(f) < t1 - t0 - 0.04:
                look.append(f"LOOK {name}: the clip is {recheck.duration(f):.1f} s and its place is {t1 - t0:.1f} s, so its last frame is held.")
            cuts.append({"card": card, "label": f"{l['id']} · {(l.get('line') or '(no words)')[:60]}", "file": str(f), "t0": t0, "t1": t1})
    if missing:
        raise Stop("No cut yet. These aren't ready:\n" + "\n".join(missing))
    out = a.batch / "roughcut" / f"plan_{re.sub(r'[^A-Za-z0-9_-]+', '-', a.ad)}.json"
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps({"fps": 30, "audio": audio, "cuts": cuts}, indent=1, ensure_ascii=False), encoding="utf-8")
    print("\n".join(look) if look else "Every clip is as long as its place.")
    print(f"{a.ad}: {len(cuts)} shots over {len(mine)} lines, {clock(at)}. Saved: {out}")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)

    def add(name, fn):
        p = sub.add_parser(name)
        p.set_defaults(fn=fn)
        p.add_argument("batch", type=lambda b: Path(b).expanduser().resolve())
        return p
    p = add("time", cmd_time); p.add_argument("--ad", required=True); p.add_argument("--sound", required=True); p.add_argument("--words")
    p = add("page", cmd_page); p.add_argument("--blocks")
    p = add("split", cmd_split); p.add_argument("line"); p.add_argument("n", type=int)
    p = add("cut", cmd_cut); p.add_argument("--ad", required=True); p.add_argument("--cards"); p.add_argument("--files", help='{"<job>": "<file>"} for approved clips made elsewhere')
    a = ap.parse_args(argv)
    try:
        a.fn(a)
    except Stop as e:
        print(e, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
