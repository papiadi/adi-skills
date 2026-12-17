"""Checks lines.py: run python test_lines.py (python3 on a Mac). Nothing is listened to here: the words are given.
Every rule is tried on a case that must be caught and on the same case made right."""
import contextlib, io, json, os, pathlib, subprocess, sys, tempfile, unittest

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import lines as L


def words(text, t=0.0, each=0.4, gap=0.1):
    out = []
    for w in text.split():
        if w.startswith("~"): t += float(w[1:]); continue
        out.append({"word": w, "from": round(t, 2), "to": round(t + each, 2)}); t += each + gap
    return out


class Place(unittest.TestCase):
    def times(self, script, heard, length=20.0):
        ls = [{"id": str(n), **(l if isinstance(l, dict) else {"line": l})} for n, l in enumerate(script, 1)]
        got, look = L.place(ls, heard, length)
        return [(g["t0"], g["t1"]) for g in got.values()], " | ".join(look), got

    def test_each_line_runs_to_the_start_of_the_next(self):
        t, look, _ = self.times(["My bowl is slimy.", "Scrub it again."], words("~0.5 My bowl is slimy ~1 Scrub it again"), 6.0)
        self.assertEqual(t, [(0.0, 3.5), (3.5, 6.0)]); self.assertEqual(look, "")

    def test_a_chorus_that_comes_back_gets_its_own_times(self):
        t, _, _ = self.times(["The loop goes round", "Lie two", "The loop goes round"], words("The loop goes round Lie two The loop goes round"))
        self.assertEqual([a for a, _ in t], [0.0, 2.0, 3.0])

    def test_numbers_and_near_misses_still_match(self):
        t, look, _ = self.times(["Forty dollars, two of three cats' fountains", "E. coli"], words("40 dollars 2 of 3 cats fountain E. coli"), 5.0)
        self.assertEqual(t[1][0], 3.5); self.assertEqual(look, "")

    def test_a_missed_first_word_gets_its_time_back_but_never_from_the_line_before(self):
        t, look, _ = self.times(["One bowl here", "Germs grow on steel"], words("One bowl here ~1 grow on steel"))
        self.assertAlmostEqual(t[1][0], 2.2); self.assertIn("not heard: Germs", look)
        t, _, _ = self.times(["One bowl here", "Germs grow on steel"], words("One bowl here grow on steel")); self.assertAlmostEqual(t[1][0], 1.4)

    def test_a_line_nobody_sang_is_called_out(self):
        t, look, _ = self.times(["One bowl here", "Germs grow on steel", "Scrub it again"], words("One bowl here ~2 Scrub it again"))
        self.assertIn("LOOK 2: only 0 of its 4 words", look); self.assertTrue(t[0][0] < t[1][0] < t[2][0])
        self.assertIn("aren't in the script", self.times(["One bowl here"], words("One bowl here ~2 buy it now at the store"))[1])
        with self.assertRaises(L.Stop): self.times(["One bowl here"], words("completely different thing"))

    def test_long_silence_is_called_out_and_can_be_a_line_of_its_own(self):
        heard = words("One bowl here ~6 Scrub it again"); self.assertIn("without a word after it", self.times(["One bowl here", "Scrub it again"], heard, 9)[1])
        t, look, _ = self.times(["One bowl here", {"line": "", "after": 1.5}, "Scrub it again"], heard, 9)
        self.assertEqual(t, [(0.0, 1.5), (1.5, 7.5), (7.5, 9)]); self.assertNotIn("LOOK", look)


class FirstWord(unittest.TestCase):
    """A long first word starts where the voice comes in (the Country Vet song, 2026-12-17: up to 1.6 s early without this)."""
    def sound(self, voice_from, d):
        f = pathlib.Path(d) / "s.wav"  # a low hum, and a voice-like tone from voice_from on
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-i", "sine=frequency=90:duration=4", "-f", "lavfi", "-i", "sine=frequency=800:duration=4",
                        "-filter_complex", f"[1:a]volume=0:enable='lt(t,{voice_from})'[v];[0:a][v]amix=inputs=2", str(f)], check=True); return f

    def test_it_starts_where_the_voice_comes_in(self):
        with tempfile.TemporaryDirectory() as d:
            f = self.sound(2.0, d); self.assertAlmostEqual(L.first_word(f, "So", 0.5, 2.3, True), 2.0, delta=0.06)
            self.assertEqual(L.first_word(f, "So", 2.0, 2.3, True), 2.0, "a short word is left alone")

    def test_a_held_first_word_keeps_its_start(self):
        with tempfile.TemporaryDirectory() as d: self.assertEqual(L.first_word(self.sound(0.5, d), "Mom", 0.5, 2.3, True), 0.5)


class Split(unittest.TestCase):
    def line(self, text, length):
        return {"t0": 10.0, "t1": 10.0 + length, "words": [[w["word"], w["from"], w["to"]] for w in words(text, 10.0)]}

    def test_clips_start_on_a_word_and_after_a_comma_when_one_is_near(self):
        l = self.line("But my Japanese one? It works another way.", 4.0)
        self.assertEqual(L.split(l, 1), [0.0]); self.assertEqual(L.split(l, 2), [0.0, 2.0])
        self.assertEqual([p[2] for p in L.parts(l, L.split(l, 2))], ["But my Japanese one?", "It works another way."])
        l = self.line("Ten times a day, I drink what is there now", 5.0); self.assertEqual(L.split(l, 2), [0.0, 2.0], "the comma wins over the exact middle")

    def test_every_clip_gets_room_and_every_word_one_clip(self):
        l = self.line("one two three four five six seven eight nine ten", 6.0)
        for n in (2, 3, 4):
            s = L.split(l, n); self.assertEqual(len(s), n); self.assertTrue(all(b - a >= 1.0 for a, b in zip(s, s[1:] + [6.0])), s)
            self.assertEqual(" ".join(p[2] for p in L.parts(l, s)), "one two three four five six seven eight nine ten")

    def test_words_nobody_heard_fall_back_to_an_even_split(self):
        l = {"t0": 0.0, "t1": 6.0, "words": [["a", None, None], ["b", None, None]]}; self.assertEqual(L.split(l, 3), [0.0, 2.0, 4.0])


class Batch(unittest.TestCase):
    SCRIPT = [{"id": "1A.1", "block": "Hook 1A", "line": "I drink from a bowl.", "ads": ["1A"]}, {"id": "1B.1", "block": "Hook 1B", "line": "Day one, a bowl.", "ads": ["1B"]},
              {"id": "2.1", "block": "Block 2", "line": "My bowl's water sits there, all day long, all week long."}, {"id": "2.2", "block": "Block 2", "line": "Hair floats in."}]

    def setUp(self):
        self.t = tempfile.TemporaryDirectory(); self.b = (pathlib.Path(self.t.name) / "B999").resolve(); self.b.mkdir()
        (self.b / "lines.json").write_text(json.dumps(self.SCRIPT))
        self.home = pathlib.Path(self.t.name) / "home"; self.home.mkdir()
        self.env = {**os.environ, "BATCH_GEN_HOME": str(self.home), "CLAUDE_CONFIG_DIR": str(self.home), "CLAUDE_CODE_SESSION_ID": "chat1"}
        self.sound("1A", "I drink from a bowl ~0.5 My bowl's water sits there all day long all week long Hair floats in", 11.0)
        self.sound("1B", "Day one a bowl ~1 My bowl's water sits there ~1.5 all day long all week long Hair floats in", 12.5)

    def tearDown(self): self.t.cleanup()

    def run_(self, *a): return subprocess.run([sys.executable, str(HERE / "lines.py"), a[0], str(self.b), *a[1:]], capture_output=True, text=True, env=self.env)
    def ok(self, *a): r = self.run_(*a); self.assertEqual(r.returncode, 0, r.stderr); return r.stdout
    def no(self, *a): r = self.run_(*a); self.assertEqual(r.returncode, 1, r.stdout + r.stderr); return r.stderr

    def sound(self, ad, text, secs, hz=440):
        f, w = self.b / f"{ad.replace(',', '-')}.mp3", self.b / "w.json"; w.write_text(json.dumps(words(text)))
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-i", f"sine=frequency={hz}:duration={secs}", str(f)], check=True)
        return self.ok("time", "--ad", ad, "--sound", str(f), "--words", str(w))

    def page(self):
        self.ok("page"); return {d["path"]: d["data"] for d in json.loads((self.b / "page_lines.json").read_text())["lines"]}

    def test_the_page_gets_one_document_per_line_with_its_own_stretch_of_sound(self):
        p = self.page(); self.assertEqual(list(p), ["lines/1A_1", "lines/1B_1", "lines/2_1", "lines/2_2"])
        self.assertEqual([p["lines/2_1"][k] for k in ("order", "label", "block", "t0")], [3, "2.1", "Block 2", 3.0])
        self.assertTrue(p["lines/1B_1"]["sound"].startswith("sound/1B-")); self.assertTrue(p["lines/2_2"]["sound"].startswith("sound/1A-"))
        self.assertTrue((self.b / p["lines/1A_1"]["sound"]).is_file()); self.assertNotIn("want", p["lines/2_1"], "the editor's own field is never written over")
        take = json.loads((self.b / "page_lines.json").read_text())["takes"][1]; self.assertEqual([x["text"] for x in take["lines"]], ["Day one, a bowl.", self.SCRIPT[2]["line"], "Hair floats in."])

    def test_a_line_over_four_seconds_starts_with_two_clips(self):
        out = self.ok("page"); self.assertIn("2.1     clip 2 of 2  card 2_1_2", out); self.assertIn("2.2     clip 1 of 1  card 2_2 ", out)
        self.assertIn("5 clips to start with", self.ok("page")); self.assertIn("clip 3 of 3", self.ok("split", "2.1", "3"))

    def test_a_song_made_again_moves_the_lines_and_gets_a_new_name(self):
        was = self.page()["lines/2_1"]; out = self.sound("1A", "I drink from a bowl ~2 My bowl's water sits there all day long all week long Hair floats in", 12.5, 220)
        now = self.page()["lines/2_1"]; self.assertEqual((was["t0"], now["t0"]), (3.0, 4.5)); self.assertNotEqual(was["sound"], now["sound"])
        self.assertFalse((self.b / was["sound"]).exists()); self.assertIn(was["sound"] + " off it", out)

    # --- the cut
    def clips(self, **more):
        made, items, cards = {"1A_1": 4, "1B_1": 4, "2_1": 4, "2_1_2": 4, "2_2": 4}, [], []
        for n, (c, secs) in enumerate(made.items()):
            f = self.b / f"{c}.mp4"
            if not f.exists(): subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-i", f"color=c=gray:s=108x192:r=24:d={secs}", str(f)], check=True)
            items.append({"card": c, "kind": "video", "job": f"j-{c}", "file": str(f), "verdict": {"result": "pass"}})
            line = "2_1" if c == "2_1_2" else c
            cards.append({"id": c, "version": 1, "data": {"line_id": line, "clip": 2 if c == "2_1_2" else 1, **({"at": 2.5} if c == "2_1_2" else {}), "status": "approved", "video": {"url": f"/_blob/{c}", "job": f"j-{c}"}, **more.get(c, {})}})
        (self.b / "checks.json").write_text(json.dumps({"board": "page-1", "items": items, "making": {}}))
        self.saved = self.b / "saved.json"; self.saved.write_text(json.dumps(cards)); return cards

    def cut(self, ad="1A"):
        out = self.ok("cut", "--ad", ad, "--cards", str(self.saved)); return json.loads((self.b / "roughcut" / f"plan_{ad}.json").read_text()), out

    def test_the_cut_follows_from_the_approved_clips(self):
        self.clips(); p, _ = self.cut(); t = json.loads((self.b / "times.json").read_text())["1A"]["lines"]
        self.assertEqual([c["card"] for c in p["cuts"]], ["1A_1", "2_1", "2_1_2", "2_2"])
        self.assertEqual([c["t0"] for c in p["cuts"]], [0.0, t["2.1"]["t0"], t["2.1"]["t0"] + 2.5, t["2.2"]["t0"]])
        self.assertTrue(all(a["t1"] == b["t0"] for a, b in zip(p["cuts"], p["cuts"][1:]))); self.assertAlmostEqual(p["cuts"][-1]["t1"], 11.0, delta=0.06)
        self.assertEqual(p["audio"][0]["path"], str(self.b / "1A.mp3"))
        b, out = self.cut("1B"); self.assertEqual(b["cuts"][0]["card"], "1B_1"); self.assertGreater(b["cuts"][2]["t0"] - b["cuts"][1]["t0"], 2.5, "the second clip starts later where the line is sung slower")

    def test_the_cut_waits_until_every_clip_is_approved(self):
        for card, bad, says in (("2_1_2", {"status": "video_ready"}, "2.1 clip 2 (2_1_2): not approved yet"), ("2_2", {"status": "discarded"}, "2.2: no clip"),
                                ("1A_1", {"video": None, "needs_clip": True, "versions": [{"takes": [{"img": "x", "job": "j-1A_1"}]}]}, "its clip isn't made"), ("2_2", {"video": {"url": "u", "job": "gone"}}, "isn't on this computer")):
            self.clips(**{card: bad}); self.assertIn(says, self.no("cut", "--ad", "1A", "--cards", str(self.saved)))
        self.clips(**{"2_1_2": {"status": "discarded"}}); self.assertEqual([c["card"] for c in self.cut()[0]["cuts"]], ["1A_1", "2_1", "2_2"], "a dropped clip leaves its place to the other one")

    def test_the_clip_the_editor_went_back_to_is_the_one_in_the_cut(self):
        self.clips(**{"2_2": {"video": {"url": "/new", "job": "j-1A_1"}, "old_videos": [{"url": "/old", "job": "j-2_2"}], "pick_video": "/old"}})
        self.assertTrue(self.cut()[0]["cuts"][-1]["file"].endswith("2_2.mp4"))

    def test_a_clip_too_short_for_its_place_is_called_out(self):
        self.clips(**{"2_1_2": {"status": "discarded"}}); self.assertIn("LOOK 2.1 (2_1): the clip is 4.0 s", self.cut()[1])

    def test_the_cards_come_from_what_this_chat_read_on_this_page(self):
        cards = self.clips(); self.assertIn("No cards were read", self.no("cut", "--ad", "1A"))
        log = self.home / "projects" / "x" / "chat1.jsonl"; log.parent.mkdir(parents=True)
        use = lambda i, page, coll="cards": json.dumps({"type": "assistant", "message": {"content": [{"type": "tool_use", "id": i, "name": "db_list", "input": {"slug": page, "collection": coll}}]}})
        got = lambda i, docs: json.dumps({"type": "user", "message": {"content": [{"type": "tool_result", "tool_use_id": i, "content": [{"type": "text", "text": '{"count":1}'}, {"type": "text", "text": "<untrusted>\n" + "\n".join(map(json.dumps, docs)) + "\n</untrusted>"}]}]}})
        old = [{**c, "version": 0, "data": {**c["data"], "status": "review"}} for c in cards]
        log.write_text("\n".join([use("a", "page-1"), got("a", cards[:3]), use("b", "page-1"), got("b", cards[3:]), use("c", "page-1"), got("c", old), use("d", "other-page"), got("d", [{**c, "version": 9, "data": {**c["data"], "status": "review"}} for c in cards])]))
        self.assertIn("4 shots over 3 lines", self.ok("cut", "--ad", "1A"))
        more = [use("e", "page-1", "lines"), got("e", [{"id": "2_2", "version": 1, "data": {"order": 4, "want": [{"id": "w", "note": "closer"}]}}])]
        whole = log.read_text(); log.write_text(whole + "\n" + "\n".join(more)); self.assertIn("2.2: the editor asked for another clip", self.no("cut", "--ad", "1A"))
        log.write_text(whole + "\n" + "\n".join(more + [use("f", "page-1", "lines"), got("f", [{"id": "2_2", "version": 2, "data": {"order": 4, "want": []}}])])); self.ok("cut", "--ad", "1A")
        kept = self.b / "long.txt"; kept.write_text("\n".join(map(json.dumps, cards)))
        log.write_text("\n".join([use("a", "page-1"), json.dumps({"type": "user", "message": {"content": [{"type": "tool_result", "tool_use_id": "a", "content": f"Output too large (90KB). Full output saved to: {kept}\n"}]}})]))
        self.assertIn("4 shots over 3 lines", self.ok("cut", "--ad", "1A"))

    def test_one_voiceover_file_with_every_hook_and_the_body_gives_each_ad_its_own_cut(self):
        """Adi's voiceovers are one file: every hook in order, then the body (2026-12-15)."""
        self.clips(); was = [self.b / json.loads((self.b / "times.json").read_text())[ad]["page"] for ad in ("1A", "1B")]
        self.sound("1A,1B", "I drink from a bowl ~0.5 Day one a bowl ~0.5 My bowl's water sits there all day long all week long Hair floats in", 13.5)
        d = json.loads((self.b / "times.json").read_text()); self.assertEqual(list(d), ["1A", "1B"]); self.assertEqual(d["1A"]["page"], d["1B"]["page"])
        self.assertEqual([p.exists() for p in was], [False, False], "the recordings nothing plays any more are gone")
        p = self.page(); self.assertEqual([(p[k]["t0"], p[k]["t1"]) for k in ("lines/1A_1", "lines/1B_1", "lines/2_1")], [(0.0, 3.0), (3.0, 5.5), (5.5, 11.0)])
        takes = json.loads((self.b / "page_lines.json").read_text())["takes"]; self.assertEqual([(t["label"], len(t["lines"])) for t in takes], [("1A, 1B", 4)], "one file is one thing to listen to")
        a, b = self.cut("1A")[0], self.cut("1B")[0]
        self.assertEqual([(x["from"], x["to"]) for x in a["audio"]], [(0.0, 3.0), (5.5, 13.5)]); self.assertEqual([(x["from"], x["to"]) for x in b["audio"]], [(3.0, 13.5)], "hook 1B runs straight into the body")
        for cut, cards, secs in ((a, ["1A_1", "2_1", "2_1_2", "2_2"], 11.0), (b, ["1B_1", "2_1", "2_1_2", "2_2"], 10.5)):
            self.assertEqual([c["card"] for c in cut["cuts"]], cards); self.assertEqual(cut["cuts"][0]["t0"], 0); self.assertAlmostEqual(cut["cuts"][-1]["t1"], secs, delta=0.06)
            self.assertTrue(all(x["t1"] == y["t0"] for x, y in zip(cut["cuts"], cut["cuts"][1:])))
        self.assertEqual(a["cuts"][1]["t0"], 3.0, "the body starts where hook 1A ends in the cut, not where it is in the file")

    def test_the_rough_cut_script_takes_the_plan_as_it_is(self):
        self.clips(); self.cut(); out = self.b / "out"
        subprocess.run([sys.executable, str(HERE / "roughcut.py"), str(self.b / "roughcut" / "plan_1A.json"), str(out)], check=True, capture_output=True)
        self.assertEqual(len(json.loads((out / "cuts.json").read_text())), 4)
        secs = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(out / "roughcut.mp4")], capture_output=True, text=True).stdout)
        self.assertAlmostEqual(secs, 11.0, delta=0.15)


if __name__ == "__main__":
    unittest.main(verbosity=1)
