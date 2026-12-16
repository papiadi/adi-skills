"""Checks the revision count: run python test_revisions.py (python3 on a Mac). Uses made-up logs in a temporary home folder."""
import json, os, pathlib, shutil, subprocess, sys, tempfile
import datetime as dt
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import revisions as r
ok = 0
def check(c, m):
    global ok
    assert c, m; ok += 1

NOW = dt.datetime.now(r.UTC).replace(microsecond=0)
T0 = NOW - dt.timedelta(days=3)
at = lambda minutes: (T0 + dt.timedelta(minutes=minutes)).strftime("%Y-%m-%dT%H:%M:%S.123Z")
EDITOR, REVIEWER = {"id": "ed", "name": "Ed Itor", "email": "ed@x.io"}, {"id": "rev", "name": "Rev Iewer", "email": "rev@x.io"}
N = [0]
def uid():
    N[0] += 1; return f"u{N[0]}"

class Log:
    """One chat's log file."""
    def __init__(self, home, name, project="C--Users-Ed-work"):
        self.path = home / ".claude" / "projects" / project / f"{name}.jsonl"; self.path.parent.mkdir(parents=True, exist_ok=True); self.rows = []
    def add(self, kind, when, content, **kw):
        self.rows.append({"type": kind, "uuid": uid(), "timestamp": when, "cwd": "C:\\Users\\Ed\\work", "message": {"role": kind, "content": content}, **kw}); return self
    def save(self):
        self.path.write_text("\n".join([json.dumps({"type": "summary"}), "{broken", json.dumps({"type": "user", "message": {"content": "carried over, no time"}})] + [json.dumps(x) for x in self.rows]), encoding="utf-8"); return self

def vid(i, name, m, notes=0, who=EDITOR):
    return {"id": i, "name": name, "type": "file", "media_type": "video/mp4", "created_at": at(m), "creator": who, "metadata": [{"name": "Comment Count", "value": notes}]}
def frame(log, folder, kids, comments=None, batch="B500", total=None, name=None, when=None, trash=(), more=False):
    """Claude's Frame.io reads, as they sit in its log (now, unless a time is given)."""
    n = NOW.strftime("%Y-%m-%dT%H:%M:%S.000Z") if when is None else when
    def read(tool, inp, d):
        i = uid()
        log.add("assistant", n, [{"type": "tool_use", "id": i, "name": f"mcp__Frame__{tool}", "input": inp}])
        log.add("user", n, [{"type": "tool_result", "tool_use_id": i, "content": [{"type": "text", "text": json.dumps(d)}]}])
    read("search_assets", {"query": batch}, {"items": [{"id": folder, "name": name or f"{batch} · Test-Ad", "type": "folder", "parent_id": r.ADS_REVIEW, "created_at": at(0)}]})
    if trash is not None:
        read("list_recently_deleted", {"project_id": r.PROJECT}, {"items": [{"id": i, "name": n2, "type": "file", "parent_id": folder, "created_at": at(a), "deleted_at": at(b)} for i, n2, a, b in trash], "has_more": more})
    read("read_assets", {"request": {"action": "list_folder_children", "folder_id": folder}}, {"result": {"items": kids, "total_count": total or len(kids)}})
    for f, cs in (comments or {}).items():
        read("read_comments", {"target": {"type": "file", "id": f}}, {"items": [{"id": uid(), "text": t, "created_at": at(m), "owner": o, "timestamp": "00:00:05:00"} for m, t, o in cs], "total_count": len(cs)})

README = "# Team repo\n\n> **How it works:** words kept as they are.\n\n## Layout\nmore words\n"
def world(d):
    d = pathlib.Path(d); home, repo, skill = d / "home", d / "repo", d / "skill"
    for b in ("B500 · Test-Ad (Ed)", "B501 · Other-Ad (Ed)", "B502 · Petras-Ad (Petra)"):
        (repo / "batches" / b / "editing").mkdir(parents=True); (repo / "batches" / b / "editing" / "1_overview.md").write_text("x")
    (repo / "batches" / "B503 · Brief-Only" / "strategy").mkdir(parents=True)
    (repo / "README.md").write_text(README, encoding="utf-8")
    skill.mkdir(); shutil.copy(HERE / "revisions.py", skill)
    (skill / "settings.json").write_text(json.dumps({"dna_folder": str(repo), "editor": "Ed"}), encoding="utf-8")
    home.mkdir(); return home, repo, skill
def run(home, skill, *a):
    """The real command, as Claude runs it."""
    p = subprocess.run([sys.executable, str(skill / "revisions.py"), *a, "--home", str(home)], capture_output=True, text=True, encoding="utf-8")
    return p.returncode, p.stdout + p.stderr
def saved(repo, name="B500 · Test-Ad (Ed)"):
    e = repo / "batches" / name / "editing"
    return json.loads((e / "6_revisions.json").read_text(encoding="utf-8")), (e / "6_revisions.md").read_text(encoding="utf-8")
def readme(repo): return (repo / "README.md").read_text(encoding="utf-8")
ONE = ("--round", "1=what it changed")
def tree(repo):
    return {str(p.relative_to(repo)): p.read_bytes() for p in repo.rglob("*") if p.is_file()}

# --- names
for name, hook in {"32. B429 · Cats - HOOK 1.mp4": "H1", "B429 · Cats - HOOK 1.mp4": "H1", "Batch_428_-_H2_v2.mp4": "H2", "Batch 407 - H5.mov": "H5", "B431 · B403-ITE-10-Vet - Hook1.mp4": "H1", "B410 H1A.mp4": "H1A"}.items():
    check(r.hook_of(name) == hook, f"{name} is {r.hook_of(name)}, not {hook}")
check(r.hook_of("B417 · Plumber v2.mp4") == r.hook_of("B417_Plumber_final.mp4"), "two versions of an ad without hooks have one name")
check(r.codes("B430 · B403-ITE-9-Garage") == ["B430"] and r.codes("batch 428, /b429/x") == ["B428", "B429"] and r.codes("b884a1f2 b4290 0c9e8a51-6c1d-4f0e-b932-aa1c7c1f0d11") == [], "batch codes, without the parent code or a chat id")

# --- the full path: three versions, notes, saved through the real command
with tempfile.TemporaryDirectory() as d:
    home, repo, skill = world(d); before = tree(repo)
    code, out = run(home, skill, "frame", "B500"); check(code == 2 and "search_assets" in out, "with nothing read it says what to read")
    check(run(home, skill, "save", "B500", *ONE)[0] != 0 and tree(repo) == before, "with nothing read it saves nothing")
    f = Log(home, "bbbb2222")
    frame(f, "fold", [vid("v1", "B500 H1.mp4", 10, 2), vid("v2", "B500 H2.mp4", 10), vid("v3", "B500 H1 v2.mp4", 400, 1), vid("v4", "B500 H2 v2.mp4", 401), vid("v5", "B500 H1 v3.mp4", 900), {"id": "png", "name": "thumb.png", "type": "file", "media_type": "image/png", "created_at": at(5)}],
          {"v1": [(60, "louder, ask ky@x.io " + "long " * 80 + "THE-END", REVIEWER), (30, "my own comment", EDITOR)], "v3": [(500, "", REVIEWER)]}); f.save()
    copy = Log(home, "dddd4444"); copy.rows = [dict(x) for x in f.rows]; copy.save()              # the same chat, resumed as a copy
    code, out = run(home, skill, "frame", "B500")
    check(code == 0 and "2 revision rounds" in out and "THE-END" in out and "my own comment" not in out and tree(repo) == before, "frame shows the rounds and the whole notes, without the editor's own comments, and writes nothing")
    code, out = run(home, skill, "save", "B500", *ONE); check(code == 2 and "--round 2=" in out and "--round 1=" not in out and tree(repo) == before, "no save until every round says what it changed")
    code, out = run(home, skill, "save", "B500", "--round", "1=New song = louder | sung", "--round", "2=New captions"); check(code == 0, out)
    j, page = saved(repo); x = j["rounds"][0]
    check(len(j["rounds"]) == 3 and x["up"] == r.iso(r.when(at(10))) and x["notes"][0]["at"] == r.iso(r.when(at(60))) and x["fixed"] == r.iso(r.when(at(401))), "version, note and new version are the Frame.io times")
    check("**2 revision rounds.**" in page and "): New song = louder | sung\n" in page and "## Round 2 (" in page and "(a drawing, no words)" in page and "THE-END" in page, page)
    check("@x.io" not in json.dumps(j) + page + readme(repo), "no emails are saved")
    changed = {k for k, v in tree(repo).items() if before.get(k) != v}
    check(changed == {os.path.join("batches", "B500 · Test-Ad (Ed)", "editing", "6_revisions.json"), os.path.join("batches", "B500 · Test-Ad (Ed)", "editing", "6_revisions.md"), "README.md"}, f"only the batch's two files and the README change: {changed}")
    # the main page
    m = readme(repo); lines = m.split("\n")
    check(lines[0] == "# Team repo" and lines[2] == r.START and m.index("| Video |") < m.index("How it works"), "the table sits right under the title")
    check(m.replace(m[m.index(r.START):m.index(r.END) + len(r.END) + 2], "") == README, "and the rest of the page is left alone")
    rows = [l for l in lines if l.startswith("| [B")]
    check([l[3:7] for l in rows] == ["B503", "B502", "B501", "B500"], "one row per video, newest first")
    check(rows[3] == "| [B500 · Test-Ad](<batches/B500 · Test-Ad (Ed)/editing/1_overview.md>) | Ed | [2](<batches/B500 · Test-Ad (Ed)/editing/6_revisions.md>) | **Round 1:** New song = louder / sung<br>**Round 2:** New captions |", rows[3])
    check("(<batches/B503 · Brief-Only/>) | – | not counted | – |" in rows[0], "a batch that isn't made yet has a row too")
    (repo / "README.md").write_text(m.replace("more words", "words someone added"), encoding="utf-8")
    one = tree(repo); run(home, skill, "save", "B500"); check(tree(repo) == one and readme(repo).count(r.START) == 1 and "words someone added" in readme(repo), "a second run changes nothing: the lines are remembered, the table isn't doubled")
    run(home, skill, "save", "B500", "--round", "2=Better captions"); check("New song" in readme(repo) and "**Round 2:** Better captions" in readme(repo), "one line can be corrected, the other stays")
    want = readme(repo); (repo / "README.md").write_text(README, encoding="utf-8"); check(run(home, skill, "table")[0] == 0 and readme(repo).replace("more words", "words someone added") == want, "the table can be rebuilt from the records")
    f.path.unlink(); copy.path.unlink(); code, out = run(home, skill, "save", "B500")
    check(code == 0 and "Frame.io not read this time" in out and saved(repo)[0]["videos"] == j["videos"], "without Frame.io the saved half stays, and it says so")

# --- no round
with tempfile.TemporaryDirectory() as d:
    home, repo, skill = world(d)
    f = Log(home, "bbbb2222"); frame(f, "a", [vid("a1", "B500 H1.mp4", 10, 1)], {"a1": [(50, "too slow", REVIEWER)]}); frame(f, "b", [], batch="B501"); frame(f, "c", [vid("c1", "B502 H1.mp4", 10), vid("c2", "B502 H1.mp4", 200)], batch="B502"); f.save()
    check(run(home, skill, "save", "B500")[0] == 0 and run(home, skill, "save", "B501")[0] == 0 and run(home, skill, "save", "B502", *ONE)[0] == 0, "they save")
    page = saved(repo)[1]; check("**0 revision rounds.**" in page and "## Notes with no newer version" in page and "too slow" in page, "a note with no new version is listed, not counted")
    m = readme(repo); check("6_revisions.md>) | – |" in m and "| [0](" in m and "| nothing in Frame.io | – |" in m and "| what it changed |" in m, f"0, nothing uploaded, and one round without a number in front: {m}")
    frame(f, "e", [vid("e1", "B503 H1.mp4", 10)], batch="B503"); f.save(); check(run(home, skill, "save", "B503")[0] == 0 and saved(repo, "B503 · Brief-Only")[0]["rounds"], "a batch that only has its brief can be counted too")
    check("No notes in Frame.io." in saved(repo, "B502 · Petras-Ad (Petra)")[1], "a round without notes says so")

# --- what counts as a version
V = lambda *v: r.versions({x["id"]: {"id": x["id"], "name": x["name"], "up": r.iso(r.when(x["created_at"])), "notes": [{"at": r.iso(r.when(at(m)))} for m in x.get("n", [])]} for x in v})
check(len(V(vid("1", "H1.mp4", 0), vid("2", "H2.mp4", 900))) == 1, "a hook's first upload, however late, is not a revision")
check(len(V(vid("1", "H1.mp4", 0), vid("2", "H1.mp4", 36))) == 1, "the same hook again after 36 minutes is an upload put right")
check(len(V({**vid("1", "H1.mp4", 0), "n": [5]}, vid("2", "H1.mp4", 10))) == 2, "but not when a note came in between")
check(len(V(vid("1", "H1.mp4", 0), vid("2", "H2.mp4", 0), vid("3", "H1.mp4", 190), vid("4", "H2.mp4", 195), vid("5", "H1.mp4", 400))) == 3, "every hook again makes one version")

# --- an editor who deletes the old cut and uploads the new one
with tempfile.TemporaryDirectory() as d:
    home, repo, skill = world(d)
    f = Log(home, "bbbb2222"); frame(f, "a", [vid("n1", "B500 H1.mp4", 900)], trash=[("o1", "B500 H1.mp4", 40, 890), ("o0", "B500 H1.mp4", 5, 20), ("png", "B500 H1.png", 5, 20)]); f.save()
    check("1 revision round" in (o := run(home, skill, "frame", "B500")[1]) and "(deleted in Frame.io)" in o, "the deleted cut is seen")
    code, out = run(home, skill, "save", "B500", *ONE)
    check(code == 0 and "aren't counted" in out and not list(repo.rglob("6_*")) and "Ed | not counted | – |" in readme(repo), "but a video with a deleted version isn't counted, even when a line is given")
    frame(f, "a", [vid("n1", "B500 H1.mp4", 900)], trash=None); f.rows = f.rows[-4:]; f.save()
    code, out = run(home, skill, "frame", "B500"); check(code == 2 and "list_recently_deleted" in out, "an unread trash is named")
    frame(f, "a", [vid("n1", "B500 H1.mp4", 900)], trash=[("zz", "other.mp4", 1, 2000)], more=True); f.rows = f.rows[-6:]; f.save()
    check("next page" in run(home, skill, "frame", "B500")[1], "a trash not read back to the batch's first day is named")
with tempfile.TemporaryDirectory() as d:
    home, repo, skill = world(d)
    f = Log(home, "bbbb2222"); frame(f, "a", [vid("o1", "B500 H1.mp4", 40, 1)], {"o1": [(50, "slower", REVIEWER)]}); f.save(); run(home, skill, "save", "B500")
    f = Log(home, "bbbb2222"); frame(f, "a", [vid("n1", "B500 H1.mp4", 900)], trash=[("o1", "B500 H1.mp4", 40, 890)]); f.save(); run(home, skill, "save", "B500", *ONE); run(home, skill, "save", "B500")
    check("| what it changed |" in readme(repo) and "slower" in saved(repo)[1] and saved(repo)[0]["rounds"][0]["notes"], "notes saved before the old cut was deleted stay, so that round still counts")

# --- reads that aren't complete
with tempfile.TemporaryDirectory() as d:
    home, repo, skill = world(d)
    f = Log(home, "bbbb2222"); frame(f, "a", [vid("a1", "B500 H1.mp4", 10, 3), {"id": "st", "name": "H2", "type": "version_stack"}, {"id": "sub", "name": "Revised", "type": "folder"}], total=9); f.save()
    code, out = run(home, skill, "frame", "B500")
    check(code == 2 and all(x in out for x in ("next page", "read_comments: target file a1", "version_stack_id st", "folder_id sub")), "every missing page, stack, subfolder and note thread is named")
    frame(f, "a", [vid("a1", "B500 H1.mp4", 10)], when=(NOW - dt.timedelta(hours=30)).strftime("%Y-%m-%dT%H:%M:%SZ")); f.rows = f.rows[-6:]; f.save()
    check(run(home, skill, "frame", "B500", "--since-hours", "48")[0] == 0 and run(home, skill, "frame", "B500")[0] == 2, "a read from yesterday is too old to use")
print(f"{ok} checks passed")
