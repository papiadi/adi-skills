#!/usr/bin/env python3
"""line_match: find what past batches already made for a script line.

Before any prompt is written for a new batch, every script line is matched against
every past batch's lines and shot descriptions, whatever the word order, and every
word with a settled look (filter, pump, loop, chalkboard...) is flagged with that look
and its Elements. A match means: reuse that idea and that prompt text, mark it green.

Usage:
  python3 line_match.py --lines lines.json --batch <the new batch's folder>   # writes reuse.json there
  python3 line_match.py "Down the pump and round again" --batches <folder>    # one line
  lines.json is [{"id","line","idea"}]. Options: --top N (default 3), --records DIR, --exclude B429

Two places are read: the batches beside the new one (--batches), and the team's records
(--records, found through the batch-dna skill's settings), where each shot table's line column counts.

Sources indexed per batch folder:
  * any *.json list whose items have "line" plus "img" or "vid" (e.g. B410/recut_clips.json,
    the approved recut prompts), weight 1.0 (approved work);
  * prompts.md sections (## or ### headings) holding a prompt code block: heading text,
    any quoted script line, and the image prompt, weight 0.8.
"""
import argparse, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
STOP = set("""a an the and or but so if of to in on at by for with from up down is it its it's
i i'm me my we our you your she her he his they them this that these those be been being am are
was were do does did not no nor as than then there here what which who whom when where why how
all any each every one two three some more most just only own same too very can will would should
could may might must shall dear honey oh yeah s t ll re ve d m""".split())
# keep concept words that are also in STOP-like positions
KEEP = {"down", "up", "round", "same", "one", "two", "three", "ten"}


def stem(w):
    for suf in ("ing", "edly", "ed", "es", "s", "ly"):
        if w.endswith(suf) and len(w) - len(suf) >= 3:
            w = w[: -len(suf)]
            break
    return w


def tokens(text):
    out = set()
    for w in re.findall(r"[a-z0-9']+", (text or "").lower()):
        w = w.strip("'")
        if w.endswith("'s"):
            w = w[:-2]
        if not w or (w in STOP and w not in KEEP):
            continue
        out.add(stem(w))
    return out


def load_lexicon(path=None):
    with open(path or os.path.join(HERE, "lexicon.json")) as f:
        lex = json.load(f)
    lex.pop("_about", None)
    for v in lex.values():
        v["_stems"] = {stem(t.lower()) for t in v["triggers"]}
    return lex


def _sections(md):
    """Split a prompts.md into (heading, body) by ## / ### headings."""
    parts = re.split(r"(?m)^(#{2,3} .+)$", md)
    for i in range(1, len(parts) - 1, 2):
        yield parts[i].lstrip("# ").strip(), parts[i + 1]


def load_units(batches_dir, exclude=()):
    units = []
    for b in sorted(os.listdir(batches_dir)):
        bdir = os.path.join(batches_dir, b)
        if not os.path.isdir(bdir) or b in exclude:
            continue
        for fn in sorted(os.listdir(bdir)):
            p = os.path.join(bdir, fn)
            if fn.endswith(".json"):
                try:
                    data = json.load(open(p))
                except Exception:
                    continue
                if isinstance(data, list) and data and isinstance(data[0], dict) \
                        and "line" in data[0] and ("img" in data[0] or "vid" in data[0]):
                    for it in data:
                        units.append({"batch": b, "file": fn, "id": it.get("name") or it.get("id"),
                                      "line": it.get("line", ""), "scene": it.get("note", ""),
                                      "img": it.get("img", ""), "vid": it.get("vid", ""), "weight": 1.0})
            elif fn == "prompts.md":
                md = open(p, encoding="utf-8").read()
                for head, body in _sections(md):
                    blocks = re.findall(r"```\n?(.*?)```", body, re.S)
                    if not blocks:
                        continue
                    quoted = " ".join(re.findall(r"[\"“]([^\"”]{6,})[\"”]", head))
                    units.append({"batch": b, "file": fn, "id": head.split(" ")[0],
                                  "line": quoted, "scene": head, "img": blocks[0],
                                  "vid": blocks[1] if len(blocks) > 1 else "", "weight": 0.8})
        # lines named elsewhere in the batch (e.g. a check list row: **b30** "the AquaOne. Two tanks...")
        named = {}
        for fn in os.listdir(bdir):
            if fn.endswith(".md") and fn != "prompts.md":
                for i, l in re.findall(r"\*\*(b[0-9A-Za-z-]+)\*\*\s*[\"“]([^\"”]{6,})[\"”]", open(os.path.join(bdir, fn), encoding="utf-8").read()):
                    named.setdefault(i.lower(), l)
        for u in units:
            if u["batch"] == b and not u["line"] and str(u["id"]).lower() in named:
                u["line"] = named[str(u["id"]).lower()]
    for u in units:
        u["_line"] = tokens(u["line"])
        u["_scene"] = tokens(u["scene"])
    return units


def _read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def _cells(row):
    return [c.strip().strip("*`\u201c\u201d\"").strip() for c in row.strip().strip("|").split("|")]


def _prompts_by_job(md):
    """all_prompts.md -> {first 8 characters of a job id: the prompt it was made with}."""
    out, jobs = {}, []
    quote = []
    for l in md.split("\n") + [""]:
        m = re.match(r"- `([0-9a-f]{8})`", l)
        if quote and not l.strip().startswith(">"):
            for j in jobs:
                out.setdefault(j, " ".join(quote))
            jobs, quote = [], []
        if m:
            jobs.append(m.group(1))
        elif l.strip().startswith(">"):
            quote.append(l.strip().lstrip("> "))
    return out


def load_records(root, exclude=()):
    """The team's records (<root>/<batch> \u00b7 <name> (<editor>)/editing): every shot table in 2_guideline.md that has
    a script-line column, each row with the prompt behind its job when the table names the job."""
    units = []
    for b in sorted(os.listdir(root)):
        g = os.path.join(root, b, "editing", "2_guideline.md")
        code = re.split(r"[ \u00b7]", b)[0]
        if code in exclude or not os.path.isfile(g):
            continue
        ap = os.path.join(root, b, "editing", "prompts", "all_prompts.md")
        prompts = _prompts_by_job(_read(ap)) if os.path.isfile(ap) else {}
        rows = _read(g).split("\n")
        col = None
        for i, l in enumerate(rows):
            if not l.startswith("|"):
                col = None
                continue
            if i + 1 < len(rows) and re.match(r"^\|[\s:|-]+\|$", rows[i + 1]):
                head = [c.lower() for c in _cells(l)]
                col = next((k for k, c in enumerate(head) if c in ("line", "sung over")), None)
                job = next((k for k, c in enumerate(head) if c == "job"), None)
                continue
            if col is None or re.match(r"^\|[\s:|-]+\|$", l):
                continue
            c = _cells(l)
            if len(c) != len(head) or not c[col]:
                continue
            scene = " \u00b7 ".join(x for k, x in enumerate(c) if k not in (col, job) and x and not re.match(r"^[\d:.]+$|^(yes|no|spare)$", x))
            j = c[job][:8] if job is not None else ""
            units.append({"batch": b, "file": os.path.join(b, "editing", "2_guideline.md"), "id": j or scene.split(" \u00b7 ")[0],
                          "line": c[col], "scene": scene, "img": "", "vid": prompts.get(j, ""), "weight": 0.95})
    for u in units:
        u["_line"], u["_scene"] = tokens(u["line"]), tokens(u["scene"])
    return units


def records_folder():
    """Where this computer keeps the team's records: the dna_folder in the batch-dna skill's settings, or None."""
    try:
        with open(os.path.join(HERE, "..", "batch-dna", "settings.json"), encoding="utf-8") as f:
            d = os.path.join(os.path.expanduser(json.load(f)["dna_folder"]), "batches")
        return d if os.path.isdir(d) else None
    except (OSError, KeyError, ValueError):
        return None


def score(q_line, q_idea, u):
    """Containment, order-free. A line match counts most; the shot idea adds a little."""
    s = 0.0
    if q_line and u["_line"]:
        inter = q_line & u["_line"]
        s = len(inter) / min(len(q_line), len(u["_line"]))
        if len(inter) == 1 and q_line != u["_line"]:
            s *= 0.4  # one shared word ("my fountain.") is not the same line
    if q_idea and u["_scene"]:
        s2 = len(q_idea & u["_scene"]) / max(1, min(len(q_idea), len(u["_scene"])))
        s = max(s, 0.6 * s2) + 0.15 * s2
    return round(s * u["weight"], 3)


def elements_in(text, lex):
    t = tokens(text)
    return {k: {"look": v["look"], "elements": v["elements"], "source": v["source"]}
            for k, v in lex.items() if t & v["_stems"]}


def match(line, idea, units, lex, top=3, floor=0.5):
    ql, qi = tokens(line), tokens(idea)
    ranked = sorted(units, key=lambda u: -score(ql, qi, u))
    hits = []
    for u in ranked[: top * 4]:
        sc = score(ql, qi, u)
        if sc < floor or len(hits) >= top:
            break
        hits.append({"score": sc, "batch": u["batch"], "file": u["file"], "id": u["id"],
                     "line": u["line"], "scene": u["scene"], "img": u["img"], "vid": u["vid"]})
    return {"line": line, "idea": idea, "existing": bool(hits), "matches": hits,
            "settled": elements_in(line + " " + idea, lex)}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("line", nargs="?")
    ap.add_argument("--lines", help='a JSON list of {"id", "line", "idea"}, one per shot of the script')
    ap.add_argument("--batch", help="the new batch's folder: writes reuse.json there, and reads the batches beside it but never itself")
    ap.add_argument("--out")
    ap.add_argument("--top", type=int, default=3)
    ap.add_argument("--batches", help="a folder of past batches (default: the folder --batch sits in)")
    ap.add_argument("--records", default=records_folder(), help="the batches folder of the team's records (default: from the batch-dna skill)")
    ap.add_argument("--exclude", action="append", default=[])
    a = ap.parse_args(argv)
    if a.batch:
        a.batch = os.path.abspath(os.path.expanduser(a.batch))
        a.exclude.append(os.path.basename(a.batch))
        a.batches = a.batches or os.path.dirname(a.batch)
        a.out = a.out or os.path.join(a.batch, "reuse.json")
    units, lex = [], load_lexicon()
    for what, folder, load in (("the batches on this computer", a.batches, load_units), ("the team's records", a.records, load_records)):
        found = load(folder, a.exclude) if folder else []
        units += found
        print(f"Past shots from {what}: {len(found)}" + (f" ({folder})" if folder else " (none here; the batch-dna skill sets up the records)"), file=sys.stderr)
    if a.lines:
        items = json.load(open(a.lines, encoding="utf-8"))
        res = [dict(id=i.get("id"), **match(i.get("line", ""), i.get("idea", ""), units, lex, a.top)) for i in items]
    elif a.line:
        res = match(a.line, "", units, lex, a.top)
    else:
        ap.error("give a line or --lines")
    text = json.dumps(res, indent=1, ensure_ascii=False)
    if a.out:
        with open(a.out, "w", encoding="utf-8") as f:
            f.write(text)
    if isinstance(res, list):
        for r in res:
            m = r["matches"][0] if r["existing"] else None
            print(f"{'GREEN' if m else 'new  '} {r['id']}: {r['line'][:60]}" + (f"  <- {m['batch'][:40]} \u00b7 {m['id']} ({m['score']}): {m['line'][:50]}" if m else ""))
        print(f"{sum(r['existing'] for r in res)} of {len(res)} lines were made before." + (f" Saved: {a.out}" if a.out else ""))
    elif not a.out:
        print(text)


if __name__ == "__main__":
    main()
