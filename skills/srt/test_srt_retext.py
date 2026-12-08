"""Checks srt_retext.py: run python3 test_srt_retext.py"""
import json, pathlib, tempfile, subprocess, sys
HERE = pathlib.Path(__file__).parent
SRC = "\ufeff1\r\n00:00:00,000 --> 00:00:02,833\r\nMom, stop refilling\r\nmy fountain.\r\n\r\n2\r\n00:00:05,000 --> 00:00:08,233\r\nIts making me sik.\r\n\r\n3\r\n00:00:08,233 --> 00:00:11,566\r\nBut three lights\r\n"
ok = 0
def run(*a):
    return subprocess.run([sys.executable, str(HERE / "srt_retext.py"), *a], capture_output=True, text=True)
def check(cond, msg):
    global ok
    assert cond, msg; ok += 1
with tempfile.TemporaryDirectory() as d:
    d = pathlib.Path(d); src = d / "clip.srt"; src.write_text(SRC, encoding="utf-8"); before = src.read_bytes()
    r = run("extract", str(src), str(d / "t.json")); check(r.returncode == 0, r.stdout)
    t = json.loads((d / "t.json").read_text()); check(list(t) == ["1", "2", "3"], "every caption extracted")
    check(t["1"] == "Mom, stop refilling\nmy fountain.", "line breaks kept")
    t["2"] = "It's making me sick."; t["3"] = "But three lies"; (d / "t.json").write_text(json.dumps(t))
    r = run("apply", str(src), str(d / "t.json")); check(r.returncode == 0, r.stdout)
    out = d / "clip (script).srt"; check(out.exists(), "default output name next to the original")
    import importlib.util; spec = importlib.util.spec_from_file_location("s", HERE / "srt_retext.py"); s = importlib.util.module_from_spec(spec); spec.loader.exec_module(s)
    a, b = s.parse(SRC), s.parse(out.read_text())
    check([(n, x) for n, x, _ in a] == [(n, x) for n, x, _ in b], "numbering and timings identical")
    check(b[1][2] == "It's making me sick.", "new text applied")
    check(src.read_bytes() == before, "original untouched")
    del t["3"]; (d / "t.json").write_text(json.dumps(t))
    check(run("apply", str(src), str(d / "t.json")).returncode == 1, "refuses a missing caption")
    t["3"] = "  "; (d / "t.json").write_text(json.dumps(t))
    check(run("apply", str(src), str(d / "t.json")).returncode == 1, "refuses an empty caption")
    t["3"] = "x"; (d / "t.json").write_text(json.dumps(t))
    check(run("apply", str(src), str(d / "t.json"), "--out", str(src)).returncode == 1, "refuses to overwrite the original")
print(f"OK: {ok} checks")
