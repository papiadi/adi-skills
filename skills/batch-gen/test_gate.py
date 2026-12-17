"""Checks gate.py, line_match.py and the mouth sheet's maths: run python test_gate.py (python3 on a Mac).
Every rule is tried on a case it must refuse and on the same case made right."""
import json, os, pathlib, re, subprocess, sys, tempfile, time, unittest

HERE = pathlib.Path(__file__).resolve().parent
BOARD = "11111111-2222-3333-4444-555555555555"
A, B, C = "aaaaaaaa-1", "bbbbbbbb-2", "cccccccc-3"


class Gate(unittest.TestCase):
    def setUp(self):
        self.t = tempfile.TemporaryDirectory(); root = pathlib.Path(self.t.name)
        self.b = root / "B999"; self.b.mkdir(); self.home = root / "home"
        self.env = {**os.environ, "BATCH_GEN_HOME": str(self.home), "CLAUDE_CODE_SESSION_ID": "s1"}
        self.ok("open", "--board", BOARD, "--url", "https://claude.ai/artifact/ShortId9")
        (self.b / "reuse.json").write_text("[]")
        self.ok("sound", "--none", "a test"); self.ok("match", "--none", "a test"); self.ok("budget", "--credits", "1000", "--for", "a test", "--said", "go")
        self.clip = self.b / "c.mp4"; self.clip.write_bytes(b"clip one")
        self.still = self.b / "s.png"; self.still.write_bytes(b"still one")

    def tearDown(self):
        self.t.cleanup()

    def run_(self, cmd, *a, stdin=None):
        args = [sys.executable, str(HERE / "gate.py"), cmd] + ([] if cmd == "hook" else [str(self.b)]) + list(a)
        return subprocess.run(args, capture_output=True, text=True, env=self.env, input=stdin)

    def ok(self, *a):
        r = self.run_(*a); self.assertEqual(r.returncode, 0, r.stderr); return r.stdout

    def no(self, *a):
        r = self.run_(*a); self.assertEqual(r.returncode, 1, r.stdout + r.stderr); return r.stderr

    def hook(self, tool, inp, agent=None, sid="s1", transcript=None):
        ev = {"tool_name": tool, "tool_input": inp, "session_id": sid, "transcript_path": transcript}
        if agent: ev["agent_id"] = agent
        r = self.run_("hook", stdin=json.dumps(ev)); self.assertIn(r.returncode, (0, 2), r.stderr)
        return r.stderr if r.returncode == 2 else None

    def arm(self, **k):
        self.assertIsNone(self.hook("Bash", {"command": "python3 gate.py link x"}, **k))

    def start(self, card="9_1", kind="video", method="Seedance", *more):
        return ["start", "--kind", kind, "--cards", card, "--method", method, "--credits", "10", *(["--scene", "9"] if kind == "video" else []), *more]

    def book(self):
        return json.loads((self.b / "checks.json").read_text())

    def add(self, card="9_1", job=A, f=None, *more):
        self.ok("add", "--card", card, "--file", str(f or self.clip), "--job", job, "--line", "she takes a sip", *more)

    def judge(self, item, result="pass", n=1, sheets=True, mouth=None):
        if sheets:  # stands in for `gate.py sheets`, which needs a real video; the real one is proved on real clips
            p = self.b / "checks.json"; d = json.loads(p.read_text())
            i = next(i for i in d["items"] if i["id"] == item); i["sheets"] = {"sha": i["sha"], "mouth": mouth}; p.write_text(json.dumps(d))
        a = ["verdict", item, result, "--story", "the germ rises from the water, rides the tongue up and goes into the mouth at two seconds"]
        for _ in range(n): a += ["--answer", "yes: seen at 2 s" if result == "pass" else "no: it slides back"]
        return a + (["--frame", "1.4 s", "--why", "the germ slides back into the water"] if result == "fail" else [])

    def write(self, **data):
        return self.hook("mcp__claude-artifacts__db_write", {"slug": BOARD, "ops": [{"op": "merge", "path": "cards/9_1", "data": data}]})

    # --- the sound comes first (Adi, 2026-12-17)
    def no_sound(self, **more):
        p = self.b / "checks.json"; d = self.book(); d.pop("sound", None); d.update(more); p.write_text(json.dumps(d))

    def timed(self, **files):
        (self.b / "times.json").write_text(json.dumps({ad: {"sha": s, "sound": "x.mp3", "page": "sound/x.mp3", "length": 9, "lines": {}} for ad, s in files.items()}))

    def test_nothing_is_made_before_the_sound_is_approved(self):
        self.no_sound()
        for kind in ("ref", "still", "video"): self.assertIn("The sound comes first", self.no(*self.start("9_1", kind)))
        self.assertIn("no times yet", self.no("sound", "--said", "love it"))
        self.timed(**{"1A": "aaa"}); self.assertIn("The sound comes first", self.no(*self.start("9_1", "ref")), "timed is not approved")
        self.assertIn("--said", self.no("sound")); self.ok("sound", "--said", "love it")
        for kind in ("ref", "still", "video"): self.ok(*self.start("9_1", kind))

    def test_a_new_recording_needs_its_own_yes(self):
        self.no_sound(); self.timed(**{"1A": "aaa"}); self.ok("sound", "--said", "yes"); self.ok(*self.start())
        self.timed(**{"1A": "aaa", "1B": "bbb"}); self.assertIn("1B", self.no(*self.start())); self.ok("sound", "--said", "yes both"); self.ok(*self.start())
        self.timed(**{"1A": "new", "1B": "bbb"}); e = self.no(*self.start()); self.assertIn("1A", e); self.assertNotIn("1B", e)
        (self.b / "times.json").unlink(); self.assertIn("times.json is gone", self.no(*self.start()))

    def test_a_batch_already_under_way_is_not_stopped(self):
        self.ok(*self.start()); self.add(); self.no_sound(); self.ok(*self.start("9_2"))
        self.no_sound(items=[], making={}); self.assertIn("The sound comes first", self.no(*self.start()))

    def test_the_sound_card_reaches_the_page_and_a_picture_cannot_hide_in_it(self):
        v = lambda *takes: self.write(page="sound", status="review", versions=[{"takes": list(takes)}])
        song = {"sound": "sound/1A-abc123.mp3", "job": "suno-1", "label": "1A", "lines": []}
        self.assertIsNone(v(song)); self.assertIsNone(v({**song, "job": None}))
        self.assertIn("no pass", v(song, {"img": "/_blob/1", "job": A})); self.assertIn("no pass", v({**song, "img": "/_blob/1", "job": A}))

    # --- before anything is spent
    def test_nothing_starts_before_the_past_is_read(self):
        (self.b / "reuse.json").unlink(); self.assertIn("past is read", self.no(*self.start()))
        (self.b / "reuse.json").write_text("[]"); self.ok(*self.start())

    def test_a_generation_needs_a_start_that_covers_it(self):
        gen, req = "mcp__claude_ai_Higgsfield__generate_video_batch", {"requests": [{}, {}]}
        self.assertIn("Nothing was spent", self.hook(gen, req))
        self.ok(*self.start("9_1,9_2")); self.assertIsNone(self.hook(gen, req))
        self.assertIn("0 left", self.hook(gen, req))
        four = {"params": {"model": "x", "count": 4}}
        self.ok(*self.start()); self.assertIn("makes 4", self.hook("mcp__claude_ai_Higgsfield__generate_video", four))
        self.ok(*self.start("9_1", "video", "Seedance", "--n", "4")); self.assertIsNone(self.hook("mcp__claude_ai_Higgsfield__generate_video", four))
        self.ok(*self.start("9_1", "still", "GPT edit")); self.assertIn("not for a video", self.hook("mcp__claude_ai_Higgsfield__generate_video", {}))
        self.assertIsNone(self.hook("mcp__claude_ai_Higgsfield__generate_image", {}))

    def test_one_scene_waits_for_the_yes(self):
        self.ok(*self.start())
        other = ["start", "--kind", "video", "--cards", "3_1", "--method", "Hailuo", "--scene", "3", "--credits", "10"]
        self.assertIn("hasn't said yes", self.no(*other))
        self.ok("start", "--kind", "video", "--cards", "9_2", "--method", "Hailuo", "--scene", "9", "--credits", "10")
        self.assertIn("one yes", self.ok(*self.start("9_3"))); self.ok("scene-yes", "--said", "yes this is the look, go", "--credits", "15"); self.ok(*other)
        self.assertIsNone(self.hook("mcp__x__generate_video", {})); self.assertIn("15 credits for the rest", self.no(*self.start("3_2", "video", "Hailuo")))

    def test_tries_have_no_limit_but_each_one_says_what_is_different(self):
        self.ok(*self.start()); self.add(job="j1"); self.ok(*self.judge("9_1.video.1", "fail"))
        e = self.no(*self.start()); self.assertIn("slides back", e); self.assertIn("what is different", e)
        for k in range(2, 8):
            self.ok(*self.start("9_1", "video", "Seedance", "--change", f"9_1=way {k}")); self.add(job=f"j{k}"); self.ok(*self.judge(f"9_1.video.{k}", "fail"))
        e = self.no(*self.start()); self.assertIn("try 1 (Seedance): ", e); self.assertIn("try 7 (Seedance, way 7): ", e)

    def test_what_the_editor_sent_back_is_in_the_history(self):
        self.ok(*self.start()); self.add(); self.ok(*self.judge("9_1.video.1"))
        self.ok(*self.start("9_1", "video", "Seedance", "--note", "9_1=they still fall out")); self.add(job=B); self.ok(*self.judge("9_1.video.2", "fail", n=2))
        self.assertIn('the editor sent it back: "they still fall out"', self.no(*self.start()))

    # --- the credits
    def test_nothing_is_spent_before_the_editor_says_yes_to_credits(self):
        p = self.b / "checks.json"; d = self.book(); d.pop("budget"); p.write_text(json.dumps(d))
        self.assertIn("hasn't said yes to any credits", self.no(*self.start()))
        self.assertIn("--said", self.no("budget", "--credits", "20", "--for", "one clip")); self.ok("budget", "--credits", "20", "--for", "one clip", "--said", "ok")
        self.ok(*self.start())

    def test_the_spending_stops_at_what_the_editor_said_yes_to(self):
        self.ok("budget", "--credits", "25", "--for", "scene 9", "--said", "ok"); v = {"params": {"count": 1}}
        for k in (1, 2):
            self.ok(*self.start("9_1", "video", "Seedance", "--change", "9_1=x")); self.assertIsNone(self.hook("mcp__x__generate_video", v))
            self.add(job=f"j{k}"); self.ok(*self.judge(f"9_1.video.{k}", "fail"))
        e = self.no(*self.start("9_1", "video", "Seedance", "--change", "9_1=x")); self.assertIn("25 credits for scene 9", e); self.assertIn("20 are used", e)
        self.assertIn("Nothing was spent", self.hook("mcp__x__generate_video", v))
        self.ok("budget", "--credits", "10", "--for", "9_1 again", "--said", "10 more"); self.ok(*self.start("9_1", "video", "Seedance", "--change", "9_1=x"))

    def test_the_log_wins_when_it_says_more_was_spent(self):
        head = "date,editor,batch,shot,model,reason,credits,cost_usd\n"; (self.b / "log.csv").write_text(head + "d,e,b,1,m,first,500,1\n")
        self.ok("budget", "--credits", "60", "--for", "x", "--said", "ok"); self.ok(*self.start())
        (self.b / "log.csv").write_text(head + "d,e,b,1,m,first,500,1\nd,e,b,9_1,m,first,48,3\nd,e,b,9_2,m,first,,\n")
        self.assertIn("48 are used", self.no(*self.start("9_2", "video", "Seedance", "--credits", "13")))

    def test_what_was_never_made_costs_nothing(self):
        self.ok("budget", "--credits", "20", "--for", "x", "--said", "ok"); self.ok(*self.start("9_1,9_2", "video", "S", "--credits", "20"))
        self.assertIsNone(self.hook("mcp__x__generate_video", {})); self.assertEqual(self.book()["budget"]["started"], 20)
        self.ok(*self.start("9_2")); self.assertEqual(self.book()["budget"]["started"], 20)
        self.assertIn("10 of 20", self.ok("budget", "--back", "10", "--why", "failed, not billed"))

    # --- the editor's looks and what has to match
    def test_a_note_for_the_whole_batch_is_asked_of_every_later_clip(self):
        self.ok(*self.start("9_1,9_2")); self.add(); self.assertEqual(len(self.book()["items"][0]["asks"]), 1)
        self.ok("look", "--say", "she never smiles"); self.ok("look", "--say", "the zoom is slow", "--on", "video"); self.add("9_2", B)
        self.assertIn('"she never smiles"', self.book()["items"][1]["asks"][1]); self.assertIn("needs 3 --answer", self.no(*self.judge("9_2.video.1", n=1)))
        s = (self.b / "state.md").read_text(); self.assertIn('"she never smiles"', s); self.assertLess(s.index("## Settled looks"), s.index("she never smiles"))
        out = self.ok(*self.start("1_1", "still", "GPT")); self.assertIn("she never smiles", out); self.assertNotIn("zoom", out)
        self.add("1_1", C, self.still); self.assertEqual(len(self.book()["items"][2]["asks"]), 2)
        self.ok("look", "--drop", "1"); self.assertNotIn("never smiles", (self.b / "state.md").read_text()); self.assertIn("zoom", (self.b / "state.md").read_text())

    def test_a_part_of_a_still_can_be_enlarged(self):
        pic = self.b / "real.png"; subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-i", "testsrc=size=400x800", "-frames:v", "1", str(pic)], check=True)
        self.ok(*self.start("1_1", "still", "GPT")); self.add("1_1", A, pic)
        out = self.ok("sheets", "1_1.still.1", "--box", "0.5,0.5,0.25,0.25"); zoom = re.search(r"enlarged: (.+)", out).group(1)
        size = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=width,height", "-of", "csv=p=0", zoom], capture_output=True, text=True).stdout.strip()
        self.assertEqual(size, "600,1200")

    def test_what_has_to_look_right_goes_to_the_checker_with_its_pictures(self):
        p = self.b / "checks.json"; d = self.book(); d.pop("match_none"); p.write_text(json.dumps(d))
        self.assertIn("what has to look right", self.no(*self.start("1_1", "still", "GPT"))); self.ok(*self.start("r1", "ref", "GPT"))
        self.assertIn("--what", self.no("match", "--name", "the fountain", "--file", str(self.still)))
        self.ok("match", "--name", "The fountain", "--file", str(self.still), "--what", "its shape and parts", "--real")
        two = self.b / "two.png"; two.write_bytes(b"approved frame"); self.ok("match", "--name", "the fountain", "--file", str(two), "--said", "use the one in 10.2")
        m = self.book()["match"]; self.assertEqual((len(m), len(m[0]["pictures"])), (1, 2)); two.unlink()
        self.assertTrue(all(pathlib.Path(x["file"]).is_file() for x in m[0]["pictures"]), "the pictures are kept in the batch's folder")
        out = self.ok(*self.start("1_1", "still", "GPT")); self.assertIn(m[0]["pictures"][1]["file"], out)
        self.add("1_1", A, self.still); self.assertIn("The fountain", self.book()["items"][0]["asks"][1]); self.assertIn("its shape and parts", self.book()["items"][0]["asks"][1])
        sheets = self.ok("sheets", "1_1.still.1"); self.assertIn("its height against its width", sheets); self.assertIn("the real thing " + m[0]["pictures"][0]["file"], sheets); self.assertIn("approved by the editor " + m[0]["pictures"][1]["file"], sheets)
        self.ok("look", "--say", "warm light"); self.assertIn("warm light", self.ok("sheets", "1_1.still.1"), "a look given before the check still counts")
        self.assertNotIn("the note wins", sheets); self.ok(*self.start("2_1", "still", "GPT", "--note", "2_1=one wall in the middle")); self.add("2_1", B, self.still)
        self.assertIn("the note wins", self.ok("sheets", "2_1.still.1"), "what the editor asks for is never a mismatch")

    def test_the_editor_can_overrule_the_checker(self):
        v = {"status": "video_ready", "video": {"url": "/_blob/1", "job": A, "from": 0}}
        self.ok(*self.start()); self.add(); self.ok(*self.judge("9_1.video.1", "fail")); self.assertIn("no pass", self.write(**v))
        self.ok("hold", "--card", "9_1", "--why", "x"); self.ok("accept", "--card", "9_1", "--said", "its fine, keep it")
        self.assertIsNone(self.write(**v)); self.arm(); self.assertIn("Review page", self.ok("link"))

    # --- the checker
    def test_the_note_reaches_the_checker_word_for_word(self):
        self.ok(*self.start("9_1", "video", "Seedance", "--note", "9_1=germs = IN, never out!")); self.add()
        i = json.loads((self.b / "checks.json").read_text())["items"][0]
        self.assertIn('"germs = IN, never out!"', i["asks"][0]); self.assertEqual(len(i["asks"]), 2)
        self.assertIn("needs 2 --answer", self.no(*self.judge(i["id"], n=1)))

    def test_only_a_helper_can_save_a_verdict(self):
        for c in ('python3 "/x/gate.py" verdict b i pass', "G=/x/gate.py; python3 $G verdict b i pass"):
            self.assertIn("Only a checker", self.hook("Bash", {"command": c}))
            self.assertIsNone(self.hook("Bash", {"command": c}, agent="a1"))

    def test_a_pass_needs_the_sheets_every_yes_and_the_same_file(self):
        self.ok(*self.start()); self.add()
        self.assertIn("read every sheet first", self.no(*self.judge("9_1.video.1", sheets=False)))
        a = self.judge("9_1.video.1"); a[a.index("yes: seen at 2 s")] = "no: it comes back"; self.assertIn("is a no", self.no(*a))
        a[a.index("no: it comes back")] = "probably fine"; self.assertIn("starts with yes or no", self.no(*a))
        self.clip.write_bytes(b"swapped"); self.assertIn("changed or is gone", self.no(*self.judge("9_1.video.1", sheets=False)))

    def test_a_sung_clip_cannot_pass_without_its_mouth_sheet(self):
        self.ok(*self.start()); self.add("9_1", A, None, "--sung")
        for mouth in (None, {"ran": False, "words": 0}):
            self.assertIn("mouth sheet was never made", self.no(*self.judge("9_1.video.1", n=2, mouth=mouth)))
        self.ok(*self.judge("9_1.video.1", n=2, mouth={"ran": True, "words": 9}))

    def test_a_small_thing_passes_and_is_told_to_the_editor(self):
        self.ok("open", "--board", BOARD, "--url", "https://claude.ai/x"); self.arm()
        self.ok(*self.start()); self.add()
        self.ok(*self.judge("9_1.video.1"), "--small", "the smoke ends beside the nostril at 3 s", "--small", "a light blinks")
        out = self.ok("link"); self.assertIn("the smoke ends beside the nostril", out); self.assertNotIn("blinks", out)
        self.ok(*self.start()); self.add(job=B)
        self.ok(*self.judge("9_1.video.2", "fail"), "--small", "the sign is cropped at 3 s")
        self.assertIn("Also seen: the sign is cropped at 3 s", self.no("link"))

    def test_the_checkers_message_says_nothing_about_how_it_was_made(self):
        self.ok(*self.start(method="Seedance secret method")); self.add()
        w = self.ok("work"); self.assertIn("9_1.video.1", w); self.assertNotIn("secret", w); self.assertNotIn("try", w.split("--- message")[1])

    # --- the link
    def test_no_link_until_everything_new_has_passed(self):
        self.ok(*self.start("9_1,9_2")); self.arm()
        self.assertIn("nothing was added", self.no("link")); self.add(); self.add("9_2", B)
        self.assertIn("not checked yet", self.no("link"))
        self.ok(*self.judge("9_1.video.1")); self.ok(*self.judge("9_2.video.1", "fail"))
        e = self.no("link"); self.assertIn("9_2", e); self.assertNotIn("9_1 (", e); self.assertNotIn("claude.ai/artifact/ShortId9", e)
        self.ok("hold", "--card", "9_2", "--why", "the germs won't go in yet")
        out = self.ok("link"); self.assertIn("https://claude.ai/artifact/ShortId9", out); self.assertIn("germs won't go in yet", out)

    def test_no_link_when_the_guard_is_off(self):
        self.assertIn("guard", self.no("link")); self.arm(sid="another chat"); self.assertIn("guard", self.no("link"))
        self.arm(); self.assertIn("https://claude.ai/artifact/ShortId9", self.ok("link"))

    def test_a_full_chat_is_told_to_hand_over(self):
        log = self.b / "t.jsonl"; use = lambda n: json.dumps({"type": "assistant", "message": {"usage": {"input_tokens": 5, "cache_read_input_tokens": n}}})
        log.write_text(use(399000)); self.arm(transcript=str(log)); self.assertNotIn("chat is full", self.ok("link"))
        log.write_text(use(401000)); self.arm(transcript=str(log)); self.assertIn("401k tokens", self.ok("link"))
        log.write_text(json.dumps({"type": "system", "subtype": "compact_boundary"}) + "\n" + use(50000))
        self.arm(transcript=str(log)); self.assertIn("summarised itself 1 time)", self.ok("link"))

    # --- the page
    def test_an_unchecked_clip_cannot_reach_the_page(self):
        v = {"status": "video_ready", "video": {"url": "/_blob/1", "job": A, "from": 0}}
        self.ok(*self.start()); self.add(); self.assertIn("no pass", self.write(**v))
        self.ok(*self.judge("9_1.video.1", "fail")); self.assertIn("no pass", self.write(**v))
        self.ok(*self.start("9_1", "video", "Seedance", "--change", "9_1=x")); self.add(job=B); self.ok(*self.judge("9_1.video.2"))
        self.assertIn("no pass", self.write(**v)); v["video"]["job"] = B; self.assertIsNone(self.write(**v))
        self.assertIn("no pass", self.write(status="approved", video={"url": "/_blob/9", "job": C}))
        by_link = {"slug": "https://claude.ai/artifact/ShortId9", "ops": [{"op": "merge", "path": "cards/9_1", "data": {"video": {"url": "/_blob/9", "job": C}}}]}
        self.assertIn("no pass", self.hook("mcp__claude-artifacts__db_write", by_link))

    def test_a_file_changed_after_its_pass_is_refused(self):
        up = lambda f: self.hook("mcp__claude-artifacts__upload_asset", {"slug": BOARD, "files": [{"name": "c.mp4", "path": str(f)}]})
        self.ok(*self.start()); self.add(); self.assertIn("no pass", up(self.clip))
        self.assertIn("old_videos", self.write(old_videos=[{"url": "/_blob/9", "job": A}]))  # a second new take hides nothing from the checker
        self.ok(*self.judge("9_1.video.1")); self.assertIsNone(up(self.clip))
        other = self.b / "trimmed.mp4"; other.write_bytes(b"trimmed"); self.assertIn("no pass", up(other))

    def test_stills_and_what_must_stay_writable(self):
        self.ok(*self.start("9_1", "still", "GPT")); self.add(f=self.still)
        v = {"status": "review", "versions": [{"takes": [{"img": "/_blob/0", "job": C}]}, {"takes": [{"img": "/_blob/1", "job": A}]}]}
        self.assertIn("no pass", self.write(**v)); self.ok(*self.judge("9_1.still.1")); self.assertIsNone(self.write(**v))
        two = lambda j: {"status": "review", "versions": [{"model": "Nano", "takes": [{"img": "/_blob/5", "job": j}]}, {"model": "GPT", "takes": [{"img": "/_blob/1", "job": A}]}]}
        self.ok(*self.start("9_1", "still", "Nano")); self.add(job=B, f=self.still); self.assertIn("in versions", self.write(**two(B))); self.ok(*self.judge("9_1.still.2")); self.assertIsNone(self.write(**two(B)))
        self.assertIsNone(self.write(note="a", status="revise")); self.assertIsNone(self.write(status="approved", needs_clip=False))
        self.assertIsNone(self.write(info=True, status="review", versions=[{"takes": [{"img": "x", "job": "y"}]}]))
        prev = {"slug": BOARD, "ops": [{"op": "set", "path": "cards/9_1-prev1", "data": {"status": "approved", "video": {"url": "u", "job": C}}}]}
        self.assertIsNone(self.hook("mcp__claude-artifacts__db_write", prev))
        self.assertIsNone(self.write(old_videos=[{"url": "/_blob/9", "job": "from-before-the-gate"}]))
        self.assertIsNone(self.hook("Bash", {"command": "ls"}))

    def test_an_unregistered_page_is_refused_but_other_pages_are_left_alone(self):
        w = lambda path, data: self.hook("ArtifactData", {"action": "batch", "url": "https://claude.ai/other", "writes": [{"path": path, "data": data}]})
        self.assertIn("isn't registered", w("cards/1", {"status": "video_ready"})); self.assertIsNone(w("todo/1", {"status": "review"}))

    # --- "check"
    def test_check_reads_only_what_changed_since_the_last_read(self):
        self.assertIn("never been read", self.ok("since")); self.ok("checked")
        out = self.ok("since"); last = json.loads((self.b / "checks.json").read_text())["last_check"]
        self.assertIn(last, out); self.assertIn("touched_at", out); self.assertIn("needs_clip", out)
        self.assertEqual(out.count(last), 2, "the cards and the lines (an asked-for clip sits on its line)"); self.assertIn("3. lines", out)
        self.assertLess(last, time.strftime("%Y-%m-%dT%H:%M:%S", time.gmtime(time.time() - 60)))
        self.ok("checked"); self.assertIn("since first", self.no("checked"))

    def test_the_page_stamps_every_write_the_editor_makes(self):
        page = (HERE / "review_page.html").read_text(encoding="utf-8")
        writes = [m for m in re.findall(r"db\.doc\('cards/'\+[\w.]+\)\.update\((\{.*?\})\)", page)]
        self.assertGreaterEqual(len(writes), 7)
        for w in writes:
            if not w.startswith(("{downloaded_url", "{hidden")): self.assertIn("touched_at:touch()", w)

    def test_checkers_can_save_at_the_same_time(self):
        cards = [f"c{n}" for n in range(8)]; self.ok(*self.start(",".join(cards)))
        for n, c in enumerate(cards): self.add(c, f"job{n}")
        cmds = [self.judge(f"{c}.video.1") for c in cards]
        ps = [subprocess.Popen([sys.executable, str(HERE / "gate.py"), a[0], str(self.b), *a[1:]], env=self.env, stdout=subprocess.DEVNULL) for a in cmds]
        self.assertEqual([p.wait() for p in ps], [0] * 8)
        self.assertEqual(sum(1 for i in json.loads((self.b / "checks.json").read_text())["items"] if i["verdict"]), 8)


class Tools(unittest.TestCase):
    def test_the_hook_in_the_skill_calls_this_file_on_the_right_tools(self):
        head = (HERE / "SKILL.md").read_text(encoding="utf-8").split("---")[1]
        m = re.compile(json.loads('"' + re.search(r'matcher: "(.*)"', head).group(1) + '"'))
        for t in ("Bash", "PowerShell", "Artifact", "ArtifactData", "mcp__claude-artifacts__db_write", "mcp__claude-artifacts__upload_asset",
                  "mcp__claude_ai_Higgsfield__generate_video_batch", "mcp__higgsfield-tailo__generate_image"): self.assertTrue(m.search(t), t)
        for t in ("BashOutput", "Read", "mcp__claude-artifacts__db_query", "mcp__claude_ai_Higgsfield__generate_audio"): self.assertFalse(m.search(t), t)
        self.assertIn('skills/batch-gen/gate.py', head); self.assertIn("exit 0", head)

    def test_the_core_stays_short(self):
        self.assertLess(len((HERE / "SKILL.md").read_bytes()), 10500)

    def test_word_frames_stay_inside_the_word_and_the_clip(self):
        import recheck
        rows = recheck.word_frames([{"from": 1.0, "to": 1.5}, {"from": 4.7, "to": 5.4}, {"from": 2.0, "to": 2.02}], 24, 116)
        self.assertEqual((rows[0][0], rows[0][-1]), (24, 35)); self.assertTrue(all(f < 116 for r in rows for f in r)); self.assertEqual({len(r) for r in rows}, {6})
        with self.assertRaises(ValueError): recheck.parse_box("0.5,0.5,0.8,0.2")

    def test_sound_the_speech_to_text_missed_still_gets_mouth_rows(self):
        import recheck  # a sung clip on 2026-12-15 was heard as 4 of its 15 words, and the rest was never looked at
        heard = [{"word": w, "from": a, "to": b} for w, a, b in (("They", 0.0, 0.14), ("tested", 0.14, 1.12), ("cat", 1.12, 1.46), ("fountains", 1.46, 2.18))]
        rows = recheck.with_gaps(heard, [(0.0, 6.3)])
        covered = lambda t: any(r["from"] - 1e-6 <= t <= r["to"] + 1e-6 for r in rows)
        self.assertTrue(all(covered(i / 20) for i in range(127))); self.assertTrue(all(r["to"] - r["from"] <= 0.81 for r in rows if not r["word"]))
        self.assertEqual([r for r in rows if r["word"]], heard)
        self.assertEqual(recheck.with_gaps(heard, [(0.0, 2.2)]), heard, "silence gets no rows")
        self.assertEqual([r["word"] for r in recheck.with_gaps([], [(1.0, 1.7)])], [None])

    def test_no_higgsfield_id_ships_in_a_shared_file(self):
        for f in [*HERE.glob("*.md"), HERE / "lexicon.json"]:
            self.assertFalse(re.search(r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-", f.read_text(encoding="utf-8")), f.name)

    def test_one_shared_word_is_not_the_same_line(self):
        import line_match as lm
        u = lambda t: {"batch": "B1", "file": "", "id": t, "line": t, "scene": "", "img": "", "vid": "", "weight": 1.0, "_line": lm.tokens(t), "_scene": set()}
        units, lex = [u("my fountain."), u("Nobody told you.")], lm.load_lexicon()
        self.assertFalse(lm.match("They tested cat fountains, two in three", "", units, lex)["existing"])
        self.assertTrue(lm.match("It's not your fault, dear. Nobody told you.", "", units, lex)["existing"])
        self.assertTrue(lm.match("My fountain", "", units, lex)["existing"])

    def test_the_teams_records_are_read_by_their_line_column(self):
        import line_match as lm
        with tempfile.TemporaryDirectory() as t:
            e = pathlib.Path(t) / "B7 · Song (Petra)" / "editing"; (e / "prompts").mkdir(parents=True)
            (e / "2_guideline.md").write_text("| Line | Clip | Job |\n|---|---|---|\n| Not one says germs. | 3.1 the box | `0a1b2c3d` |\n\n| Hook | Clips |\n|---|---|\n| H1 | 01 |\n", encoding="utf-8")
            (e / "prompts" / "all_prompts.md").write_text("- `0a1b2c3d` · hailuo ✅\n- `ffffffff` · hailuo\n\n  > She turns the box\n  > to the camera.\n", encoding="utf-8")
            got = lm.load_records(t)
            self.assertEqual([(g["line"], g["scene"], g["vid"]) for g in got], [("Not one says germs.", "3.1 the box", "She turns the box to the camera.")])
            self.assertEqual(lm.load_records(t, ["B7"]), [])


if __name__ == "__main__":
    sys.path.insert(0, str(HERE)); unittest.main(verbosity=1)
