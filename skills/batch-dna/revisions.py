#!/usr/bin/env python3
"""Count a batch's revision rounds from Frame.io, and list every video with its rounds at the top of the repo's README.

Claude reads the batch's folder with the Frame.io connector. This script picks the answers up from Claude Code's
own log, so nothing is copied by hand, and it says which reads are still missing.

  python3 revisions.py frame B429      what is read so far, what to read next, then the rounds and their notes
  python3 revisions.py save  B429 --round 1="what it changed" --round 2="what it changed" [--ignore FILE_ID,...]
  python3 revisions.py table           rebuild the table in README.md from every record

The record's folder comes from settings.json next to this file (--repo overrides it).
"""
import argparse, collections, datetime as dt, glob, json, os, re, sys

PROJECT = "d5cd7ce5-649d-4632-843d-12ce4112e003"     # PureStream, in Ky's Account
ADS_REVIEW = "fc8015b5-9c0f-480c-b76d-ebb2f2f8406c"  # PureStream > 1.1. Ads Review, in Ky's Account
UTC = dt.timezone.utc
MAX_LINE = 3_000_000   # longer lines are picture uploads
SAME_UPLOAD = 7200     # the same hook again within 2 h, with no note between: an upload put right, not a revision
CODE = re.compile(r"(?<![a-z0-9])b(?:atch)?[\s_\-·#.]{0,3}(\d{3})(?![a-z0-9])(?![\s_\-]*ITE\b)", re.I)  # not the parent in "B430 · B403-ITE-9"
UUID = re.compile(r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}", re.I)  # "-b932-" inside one is no batch
START, END = "<!-- revision rounds: made by /batch-dna, don't edit by hand -->", "<!-- revision rounds end -->"
HOOK = re.compile(r"(?<![a-z])h(?:oo)?k?[\s_\-·.]*(\d{1,2})([a-z](?![a-z0-9]))?", re.I)


def when(s):
    m = re.match(r"(\d{4})-(\d\d)-(\d\d)T(\d\d):(\d\d):(\d\d)", s)
    return dt.datetime(*map(int, m.groups()), tzinfo=UTC)


def iso(t):
    return t.strftime("%Y-%m-%dT%H:%M:%SZ")


def codes(s):
    return ["B" + m for m in CODE.findall(UUID.sub(" ", s))]


def short_tool(name):
    return (name or "").split("__")[-1]


def blocks(o):
    c = (o.get("message") or {}).get("content")
    if isinstance(c, str):
        return [{"type": "text", "text": c}]
    return [x for x in c if isinstance(x, dict)] if isinstance(c, list) else []


def records(path, seen=None):
    with open(path, encoding="utf-8", errors="replace") as fh:
        for line in fh:
            if len(line) > MAX_LINE:
                continue
            try:
                o = json.loads(line)
            except ValueError:
                continue
            if not isinstance(o, dict) or not isinstance(o.get("timestamp"), str) or o.get("type") not in ("user", "assistant"):
                continue
            if seen is not None and o.get("uuid"):  # a resumed or forked chat repeats earlier records
                if o["uuid"] in seen:
                    continue
                seen.add(o["uuid"])
            yield o


def logs(home):
    return sorted(glob.glob(os.path.join(glob.escape(home), ".claude", "projects", "*", "*.jsonl")))


def subagent_logs(path):
    return sorted(glob.glob(os.path.join(glob.escape(path[:-6]), "subagents", "**", "*.jsonl"), recursive=True))


# ---------------------------------------------------------------- Frame.io

def frame_reads(home, since):
    """Every Frame.io read on this computer since a time, oldest first: (time, tool, request, answer)."""
    out, seen = [], set()
    for f in logs(home):
        for g in [f] + subagent_logs(f):
            if dt.datetime.fromtimestamp(os.path.getmtime(g), UTC) < since:
                continue
            uses = {}
            for o in records(g, seen):
                for x in blocks(o):
                    if x.get("type") == "tool_use" and short_tool(x.get("name")) in ("read_assets", "read_comments", "search_assets", "list_recently_deleted"):
                        uses[x.get("id")] = (short_tool(x["name"]), x.get("input") or {})
                    elif x.get("type") == "tool_result" and x.get("tool_use_id") in uses and when(o["timestamp"]) >= since:
                        c = x.get("content")
                        t = c if isinstance(c, str) else "".join(y.get("text", "") for y in c or [] if isinstance(y, dict))
                        try:
                            d = json.loads(t)
                        except ValueError:
                            continue
                        if isinstance(d, dict):
                            out.append((when(o["timestamp"]), *uses[x["tool_use_id"]], d))
    return sorted(out, key=lambda r: r[0])


def clean(text):
    return re.sub(r"\S+@\S+\.\w+", "(email)", re.sub(r"\s+", " ", text or "")).strip()


def meta(item, name):
    return next((m.get("value") for m in item.get("metadata") or [] if m.get("name") == name), None)


def frame_state(reads, batch):
    """The batch's videos and notes, and the reads still missing before they can be trusted."""
    items, kids, notes, people = {}, collections.defaultdict(dict), collections.defaultdict(dict), {}
    trash, trash_to = {}, None
    for t, tool, inp, d in reads:
        req = inp.get("request") if isinstance(inp.get("request"), dict) else {}
        if tool == "read_comments":
            tgt = inp.get("target") or {}
            if tgt.get("type") != "file" or "items" not in d:
                continue
            box = notes[tgt.get("id")]
            if not inp.get("after"):
                box.clear()
                box["got"] = {}
            box.setdefault("got", {}).update({c["id"]: c for c in d["items"]})
            box["total"] = d.get("total_count")
            continue
        if tool == "list_recently_deleted":
            if inp.get("project_id") == PROJECT and "items" in d:
                if not inp.get("after"):
                    trash = {}
                trash.update({i["id"]: i for i in d["items"]})
                trash_to = min(i["deleted_at"] for i in trash.values()) if d.get("has_more") and trash else ""
            continue
        r = d.get("result") if isinstance(d.get("result"), dict) else d
        found = r.get("items") if isinstance(r.get("items"), list) else [r] if r.get("id") else []
        for i in found:
            if i.get("id"):
                items[i["id"]] = {**items.get(i["id"], {}), **{k: v for k, v in i.items() if v not in (None, [])}}
            if isinstance(i.get("creator"), dict) and i["creator"].get("id"):
                people[i["creator"]["id"]] = i["creator"].get("name")
        box_id = req.get("folder_id") if req.get("action") == "list_folder_children" else req.get("version_stack_id") if req.get("action") == "list_version_stack_versions" else None
        if box_id and not req.get("type"):
            if not req.get("after"):
                kids[box_id] = {"ids": set()}
            kids[box_id].setdefault("ids", set()).update(i["id"] for i in found if i.get("id"))
            kids[box_id]["total"] = r.get("total_count")
    missing = []
    roots = [i for i in items.values() if i.get("type") == "folder" and codes(i.get("name", ""))[:1] == [batch] and i.get("parent_id") == ADS_REVIEW]
    if not roots:
        return None, {}, [f'search_assets: query "{batch}", folder_id {ADS_REVIEW}, include_files false (no Ads Review folder for {batch} has been read yet)']
    videos, queue, done = {}, [r["id"] for r in roots], set()
    while queue:
        box = queue.pop(0)
        if box in done:
            continue
        done.add(box)
        stack = items.get(box, {}).get("type") == "version_stack"
        got = kids.get(box)
        ask = f"read_assets: list_version_stack_versions, version_stack_id {box}" if stack else f"read_assets: list_folder_children, folder_id {box} (no type filter)"
        if not got:
            missing.append(ask + f'  ("{items.get(box, {}).get("name", box)}")')
            continue
        if got.get("total") is not None and len(got["ids"]) < got["total"]:
            missing.append(ask + f', next page (after = next_cursor): {len(got["ids"])} of {got["total"]} read')
        for k in got["ids"]:
            i = items[k]
            if i.get("type") in ("folder", "version_stack"):
                queue.append(k)
            elif str(i.get("media_type") or "").startswith("video/"):
                up = (meta(i, "Uploader") or [None])[0]
                videos[k] = {"id": k, "name": i["name"], "up": iso(when(i["created_at"])), "by_id": (i.get("creator") or {}).get("id") or up, "notes": []}
                box_n = notes.get(k)
                want = meta(i, "Comment Count")
                if box_n is None:
                    if want != 0:
                        missing.append(f'read_comments: target file {k}, page_size 100  ("{i["name"]}", {want if want is not None else "?"} notes)')
                    continue
                if box_n.get("total") is not None and len(box_n["got"]) < box_n["total"]:
                    missing.append(f'read_comments: target file {k}, next page: {len(box_n["got"])} of {box_n["total"]} read')
                for c in box_n["got"].values():  # replies are left out: Frame.io doesn't say who wrote them
                    o = c.get("owner") or {}
                    if o.get("id") != videos[k]["by_id"]:  # the editor's own comments are not review notes
                        videos[k]["notes"].append({"id": c["id"], "at": iso(when(c["created_at"])), "by": o.get("name") or "?", "text": clean(c.get("text"))})
    born = min([i["created_at"] for i in roots if i.get("created_at")] or [v["up"] for v in videos.values()] or ["9"])
    if trash_to is None or trash_to > born:  # an editor who deletes the old cut before uploading the new one leaves it only here
        missing.append(f"list_recently_deleted: project_id {PROJECT}" + (f", next page (after = next_cursor): read back to {trash_to[:10]}, needed back to {born[:10]}" if trash_to else ""))
    for k, i in trash.items():
        if i.get("type") == "file" and i.get("parent_id") in done and k not in videos and re.search(r"\.(mp4|mov|m4v|webm)$", i["name"], re.I):
            seen = [{"id": c["id"], "at": iso(when(c["created_at"])), "by": (c.get("owner") or {}).get("name") or "?", "text": clean(c.get("text"))} for c in notes.get(k, {}).get("got", {}).values()]
            videos[k] = {"id": k, "name": i["name"], "up": iso(when(i["created_at"])), "by_id": None, "notes": seen, "deleted": iso(when(i["deleted_at"]))}
    for v in videos.values():
        v["by"] = people.get(v.pop("by_id"))
        v["notes"].sort(key=lambda n: n["at"])
    return roots, videos, missing


def hook_of(name):
    s = re.sub(r"\.\w{2,4}$", "", name)
    m = None
    for m in HOOK.finditer(s):
        pass
    if m:
        return "H" + m.group(1) + (m.group(2) or "").upper()
    s = CODE.sub(" ", s.lower())
    s = re.sub(r"\b(v|ver|version|rev|revision|iter|cut)[\s_\-.]*\d*\b|\b(final|revised|copy|compressed|export|new|upscaled)\b|\(\d+\)|^\d+\.", " ", s.replace("_", " "))
    return re.sub(r"[\W_]+", " ", s).strip() or "ad"


def versions(videos, ignore=()):
    """Group the uploads into versions of the whole batch: a new one starts when a hook goes up again."""
    out = []
    for v in sorted((v for v in videos.values() if v["id"] not in ignore), key=lambda v: (v["up"], v["name"])):
        h = hook_of(v["name"])
        if out and h in out[-1]["hooks"]:
            last = out[-1]["hooks"][h][-1]
            noted = any(n["at"] < v["up"] for x in out[-1]["files"] for n in x["notes"])
            if (when(v["up"]) - when(last["up"])).total_seconds() > SAME_UPLOAD or noted:
                out.append({"hooks": {}, "files": []})
        elif not out:
            out.append({"hooks": {}, "files": []})
        out[-1]["hooks"].setdefault(h, []).append(v)
        out[-1]["files"].append(v)
    return out


def rounds(vs):
    """One row per version: what came back on it, and the version that answered."""
    out, notes = [], sorted({n["id"]: {**n, "hook": hook_of(f["name"])} for v in vs for f in v["files"] for n in f["notes"]}.values(), key=lambda n: n["at"])
    for i, v in enumerate(vs):
        first, last = v["files"][0]["up"], v["files"][-1]["up"]
        nxt = vs[i + 1]["files"] if i + 1 < len(vs) else None
        mine = [n for n in notes if n["at"] >= first and (nxt is None or n["at"] < nxt[0]["up"])]
        ready = last if not mine or last <= mine[0]["at"] else max(f["up"] for f in v["files"] if f["up"] <= mine[0]["at"])
        out.append({"version": i + 1, "hooks": sorted(v["hooks"]), "files": sorted(f["id"] for f in v["files"]), "up": ready, "notes": mine, "deleted": any(f.get("deleted") for f in v["files"]),
                    "fixed": nxt[-1]["up"] if nxt else None, "fixed_files": sorted(f["id"] for f in nxt) if nxt else None})
    return out


# ---------------------------------------------------------------- the record

def settings():
    p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "settings.json")
    return json.load(open(p, encoding="utf-8")) if os.path.exists(p) else {}


def record_dir(repo, batch):
    hits = [d for d in sorted(os.listdir(os.path.join(repo, "batches"))) if re.match(re.escape(batch) + r"\b", d)]
    if len(hits) != 1:
        sys.exit(f"{len(hits)} record folders start with {batch} in {repo}/batches. Save the record first, then count its revisions.")
    return os.path.join(repo, "batches", hits[0])


def load(path):
    p = os.path.join(path, "editing", "6_revisions.json")
    return json.load(open(p, encoding="utf-8")) if os.path.exists(p) else {}


def write(path, text):
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)


def day(s):
    return f"{when(s):%b} {when(s).day}"


def many(n, word):
    return f"{n} {word}" + ("" if n == 1 else "s")


def cell(text):
    return text.replace("|", "/")


def note_line(n):
    return f"- {n['by']} on {n['hook']}" + f": {n['text'] or '(a drawing, no words)'}"


def page(d):
    done = [r for r in d["rounds"] if r["fixed"]]
    tail = d["rounds"][-1] if d["rounds"] else None
    L = [f"# {d['batch']} revision rounds", "",
         "> **How it works:** Every new version of this ad in Frame.io after the first one, what it changed, and the notes that asked for it. Made by `/batch-dna`; don't edit it by hand, run it again.", ""]
    if not tail:
        L += ["Nothing has been uploaded to this batch's Frame.io review folder yet.", ""]
    else:
        L += [f"**{many(len(done), 'revision round')}.**" + ("" if done else " Only the first version is in Frame.io. A change that was never uploaded as a new version doesn't show here."), ""]
    for r in done:
        L += [f"## Round {r['version']} ({day(r['fixed'])}): {r['what']}", ""]
        if r["notes"]:
            L += ["Asked for in Frame.io:", ""] + [note_line(n) for n in r["notes"]] + [""]
        else:
            L += ["No notes in Frame.io.", ""]
    if tail and tail["notes"]:
        L += ["## Notes with no newer version", ""] + [note_line(n) for n in tail["notes"]] + [""]
    L += [f"Frame.io read {d['frame_read']}.", ""]
    return "\n".join(L)


def table(repo):
    """One row per video, newest first, between two marks in README.md. The rest of the page is left alone."""
    rows = []
    for name in os.listdir(os.path.join(repo, "batches")):
        m = re.match(r"(B(\d+))\s*·\s*(.*?)\s*(?:\(([^()]+)\))?$", name)
        if not m:
            continue
        here = os.path.join(repo, "batches", name)
        d = load(here)
        done = [r for r in d.get("rounds", []) if r["fixed"]]
        home = "editing/1_overview.md" if os.path.exists(os.path.join(here, "editing", "1_overview.md")) else ""
        number = f"[{len(done)}](<batches/{name}/editing/6_revisions.md>)" if d.get("rounds") else "nothing in Frame.io" if d else "not counted"
        what = "<br>".join((f"**Round {r['version']}:** " if len(done) > 1 else "") + cell(r["what"]) for r in done)
        rows.append((int(m.group(2)), f"| [{m.group(1)} · {m.group(3)}](<batches/{name}/{home}>) | {m.group(4) or '–'} | {number} | {what or '–'} |"))
    block = "\n".join([START, "## Every video and its revision rounds", "",
                       "One round is one new version in Frame.io after the first. Open the video for its full record, or the number for the notes behind it. \"Not counted\" means an old version was deleted in Frame.io, or the video hasn't been checked yet.", "",
                       "| Video | Editor | Revision rounds | What each round changed |", "|---|---|---|---|"] + [r[1] for r in sorted(rows, reverse=True)] + ["", END])
    p = os.path.join(repo, "README.md")
    with open(p, encoding="utf-8") as fh:
        s = fh.read()
    if START in s and END in s:
        s = s[:s.index(START)] + block + s[s.index(END) + len(END):]
    else:  # right under the title
        title, _, rest = s.partition("\n")
        s = f"{title}\n\n{block}\n\n{rest.lstrip()}"
    write(p, s)
    return len(rows)


# ---------------------------------------------------------------- commands

def main():
    for s in (sys.stdout, sys.stderr):
        s.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=["frame", "save", "table"])
    ap.add_argument("batch", nargs="?")
    ap.add_argument("--home", default=os.path.expanduser("~"))
    ap.add_argument("--repo")
    ap.add_argument("--since-hours", type=float, default=12, help="how old a Frame.io read may be")
    ap.add_argument("--ignore", default="", help="Frame.io file ids that are not exports of the ad")
    ap.add_argument("--round", action="append", default=[], help='1="what round 1 changed"')
    a = ap.parse_args()
    repo = os.path.expanduser(a.repo or settings().get("dna_folder") or "~/batch-dna")
    if a.cmd == "table":
        print(f"README.md: {table(repo)} videos in the table")
        return
    if not a.batch or not codes(a.batch):
        sys.exit("Name the batch, for example: revisions.py frame B429")
    batch = codes(a.batch)[0]
    now = dt.datetime.now(UTC)
    path = record_dir(repo, batch)
    old = load(path)
    roots, videos, missing = frame_state(frame_reads(a.home, now - dt.timedelta(hours=a.since_hours)), batch)
    ignore = {x.strip() for x in a.ignore.split(",") if x.strip()} | set(old.get("ignore", []))
    if missing and not (a.cmd == "save" and old.get("videos") and roots is None):
        print(f"Frame.io isn't fully read for {batch}. Make these reads with the Frame.io connector, then run this again:")
        print("\n".join("  - " + m for m in missing))
        sys.exit(2)
    fresh = not missing
    merged = dict(old.get("videos", {}))  # a version that leaves Frame.io later stays in the record, with its notes
    for k, v in (videos if fresh else {}).items():
        merged[k] = {**v, "notes": merged[k]["notes"], "by": merged[k].get("by")} if v.get("deleted") and not v["notes"] and k in merged else v
    rs = rounds(versions(merged, ignore))
    fixes = [r for r in rs if r["fixed"]]
    if a.cmd == "frame":
        print(f"{batch}: {many(len(merged), 'video')}, {many(len(fixes), 'revision round')}")
        for r in rs:
            print(f"\n{'Round ' + str(r['version']) + ', up ' + r['fixed'] + '. Notes on the version before it' if r['fixed'] else 'Notes on the latest version'}" + (" (deleted in Frame.io)" if r["fixed"] and r["deleted"] else "") + ":")
            print("\n".join(note_line(n) for n in r["notes"]) or "- no notes")
        print()
        for v in sorted(merged.values(), key=lambda v: v["up"]):
            print(f"  {v['up']} {hook_of(v['name'])} {v['name']} [{v['id']}]" + (" (ignored)" if v["id"] in ignore else ""))
        return
    said = {k.strip(): clean(v) for k, _, v in (x.partition("=") for x in a.round) if clean(v)}
    was = [o for o in old.get("rounds", []) if o["fixed"]]
    for r in fixes:  # a line saved earlier stays until it is replaced
        r["what"] = said.get(str(r["version"])) or next((o["what"] for o in was if set(o["fixed_files"]) & set(r["fixed_files"])), None)
    if any(r["deleted"] and not r["notes"] and not any(set(o["fixed_files"]) & set(r["fixed_files"]) for o in was) for r in fixes):  # the owner's rule: no guessing at a version that is gone
        print(f"{batch}: an old version was deleted in Frame.io and its notes went with it, so its rounds aren't counted. Nothing saved.")
        print(f"README.md: {table(repo)} videos in the table")
        return
    todo = [r for r in fixes if not r["what"]]
    if todo:
        print(f"Nothing saved for {batch} yet. Say what each round changed, in a few words:")
        print("\n".join(f'  --round {r["version"]}="..."' for r in todo))
        sys.exit(2)
    d = {"batch": batch, "frame_read": f"{now:%Y-%m-%d}" if fresh else old["frame_read"], "frame_folders": [r["id"] for r in roots] if fresh else old.get("frame_folders"),
         "ignore": sorted(ignore), "videos": dict(sorted(merged.items())), "rounds": rs}
    os.makedirs(os.path.join(path, "editing"), exist_ok=True)
    write(os.path.join(path, "editing", "6_revisions.json"), json.dumps(d, indent=1, ensure_ascii=False) + "\n")
    write(os.path.join(path, "editing", "6_revisions.md"), page(d))
    print(f"{os.path.basename(path)}: {many(len(fixes), 'revision round')}" + ("" if fresh else " · Frame.io not read this time, the saved half is kept"))
    print(f"README.md: {table(repo)} videos in the table")


if __name__ == "__main__":
    main()
