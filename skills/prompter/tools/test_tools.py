"""Tests for count.py and coverage.py. Run: python3 test_tools.py"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import count, coverage, split

F = pathlib.Path(__file__).parent / "fixtures"   # travels with the skill
good = (F / "prompts_b395.md").read_text()
brief = (F / "brief_b395.md").read_text()
fails = []

def expect(name, cond):
    if not cond: fails.append(name)

expect("clean file passes", count.check(good)[1] == [])
expect("wrong count caught", any("real count" in e for e in count.check(good.replace("(1437 chars)", "(1400 chars)"))[1]))
expect("element tag in video caught", any("tags Elements" in e for e in count.check(good.replace("as in @Image1 — no border", "as in @b395v2-toilet-rust-ring — no border", 1))[1]))
expect("over cap caught", any("over the" in e for e in count.check(good.replace("AUDIO: Silent.", "AUDIO: Silent." + " x" * 400, 1))[1]))
expect("missing SPEED LOCK caught", any("SPEED LOCK" in e for e in count.check(good.replace("SPEED LOCK", "SPEEDY", 1))[1]))
se = "## b10 — x\n**Video prompt** (73 chars)\n```\nFrom the start frame to the end frame. SPEED LOCK: real-time. AUDIO: Silent\n```\n"
expect("start+end clip without @Image1 allowed", not any("never calls" in e for e in count.check(se)[1]))
b, p, flags = coverage.check(brief, good)
expect("duplicate b6 flagged", any("duplicate id in the brief: b6" in f for f in flags))
expect("b7 and b8 flagged as extra", sum("frame not in the brief" in f for f in flags) == 2)
expect("dropped frame flagged", any("brief line with no frame: b5" in f for f in coverage.check(brief, good.replace("## b5 —", "## x5 —"))[2]))
md_brief = "- **h1** · hook\n- **b2** · line\n"
md_prompts = "## h1A — a\n## h1B — b\n## b2 — c\n"
expect("markdown-bullet brief ids read, split shots cover parent", coverage.check(md_brief, md_prompts)[2] == [])
expect("missing frame still caught in markdown brief", any("no frame: b2" in f for f in coverage.check(md_brief, "## h1A — a\n")[2]))
# split: properties on the fixture forced into small parts
import re
cap = 6000
parts = split.split(good, cap)
cards = lambda t: re.findall(r"^## (\S+) — ", t, re.M)
hdr = split.units(good)[0]
expect("split makes several parts", len(parts) > 1)
expect("every part under the cap", all(len(p.encode()) <= cap for p in parts))
expect("every card exactly once, in order", sum((cards(p) for p in parts), []) == cards(good))
expect("header repeated in every part", all(p.startswith(hdr) for p in parts))
tail = good + "\n## Board edits (Canvas)\n\nEDIT prompt text that exists nowhere else.\n"
expect("a non-card section after the cards is kept", any("EDIT prompt text that exists nowhere else." in p for p in split.split(tail, cap)))
expect("count flags a file over 90 KB, not one under", count.too_big(good * 40) and not count.too_big(good))
print("\n".join("FAIL: " + f for f in fails) if fails else "PASS: 17 checks (count: 7, coverage: 5, split: 5)")
sys.exit(1 if fails else 0)
