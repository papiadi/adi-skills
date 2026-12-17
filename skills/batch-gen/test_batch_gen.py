"""Checks the /batch-gen package: run python test_batch_gen.py (python3 on a Mac)."""
import importlib.util, pathlib, re, tempfile
HERE = pathlib.Path(__file__).parent
spec = importlib.util.spec_from_file_location("fetch", HERE / "fetch.py"); fetch = importlib.util.module_from_spec(spec); spec.loader.exec_module(fetch)
ok = 0
def check(c, m):
    global ok
    assert c, m; ok += 1
with tempfile.TemporaryDirectory() as d:
    d = pathlib.Path(d); src = d / "src.mp4"; src.write_bytes(b"\x00video")
    out = fetch.get(d / "out", [f"B1-Omni.mp4={src.as_uri()}"])
    check(out[0].read_bytes() == b"\x00video", "downloads the file under its name")
    src.write_bytes(b"\x00newer"); fetch.get(d / "out", [f"B1-Omni.mp4={src.as_uri()}"])
    check((d / "out" / "B1-Omni.mp4").read_bytes() == b"\x00newer", "a newer take replaces the old file")
    check(not list((d / "out").glob("*.part")), "no half-written files left")
    for bad in ["noequals", "a/b.mp4=https://x", "x.mp4=http://insecure"]:
        try: fetch.get(d / "out", [bad]); check(False, f"accepted {bad}")
        except ValueError: check(True, "")
    check(fetch.downloads_dir("B9").parts[-2:] == ("Downloads", "B9-new-clips"), "batch folder lives in Downloads")
STAGES = ["plan.md", "stills.md", "check.md", "clips.md", "finish.md"]
core = (HERE / "SKILL.md").read_text(encoding="utf-8")
skill = core + "".join((HERE / f).read_text(encoding="utf-8") for f in STAGES + ["checker.md", "why.md", "state_template.md"])
check(not re.search(r"asset-generation/|/Users/|_practices/|\bsips\b|\bcurl\b", skill), "the skill reaches nothing outside its own folder and uses no Mac-only command")
for f in ["review_page.html", "presets.md", "fetch.py", "overview.py", "settings.example.json", "SETUP.md", "recheck.py", "gate.py", "checker.md", "line_match.py", "lexicon.json", "lines.py", "state_template.md", "why.md", "roughcut.py", "roughcut_page.html", *STAGES]:
    check((HERE / f).exists() and f in skill + (HERE / "SETUP.md").read_text(encoding="utf-8"), f"{f} ships and is referenced")
page = (HERE / "review_page.html").read_text(encoding="utf-8")
check("window.claude" in page and "fetch(" in page, "page template is the live one")
sm = re.search(r"function showMatch\(id\)\{(.*?)\n", page).group(1)
check(sm.index("st==='discarded')return false") < sm.index("switch(show)") and "case 'discarded':return st==='discarded'" in sm, "a discarded card hides from every view except Show: Discarded")
check('<option value="discarded">' in page and "const to=(cards[id].status==='discarded')?'review':'discarded'" in page, "Discard toggles to discarded and Restore puts it back to review")
check("`discarded`:** leave alone" in skill, "check never re-makes or videos a discarded card")
check("Never put the Higgsfield CDN link in `video.url`" in skill, "videos go on the page from its asset store, not the CDN link")
rd = re.search(r"function render\(\)\{(.*?)\n  \}", page, re.S).group(1)
check("['video_ready','approved','revise'].includes(d.status)" in page and "st==='video_ready'&&d.video" not in page, "a card with a video keeps playing it when it is approved or has a note, not the still (B410, 2026-11-27)")
check("function vidsOf(d)" in page and "d.old_videos" in page and "pick_video:w>=0&&w<vl.length-1?vl[w].url:''" in page, "earlier videos sit in the same card and the editor's choice of one is saved (Adi, B434 2026-12-16)")
check("case 'review':return st==='review'||st==='video_ready';case 'review_img':return st==='review';case 'review_vid':return st==='video_ready';" in page and 'value="review_img"' in page and 'value="review_vid"' in page, "To review shows stills and videos waiting; (img) and (vid) split them (B410, 2026-11-27)")
check("grid.appendChild(n)});" not in rd and "cur.join('|')!==want.join('|')" in rd and "ae.focus(" in rd, "a live update never moves cards unless their order changed, so typing in a note box is never interrupted (B410, 2026-11-27)")
check("if(document.activeElement!==ta)" in page, "a live update never overwrites the note being typed")
check('id="undo"' in page and "pushUndo(id,before,{status}" in page and "pushUndo(id,before,{hidden:to}" in page and "e.key.toLowerCase()!=='z'" in page and "t.tagName==='TEXTAREA'" in page and "Claude has already changed that card" in page, "Ctrl/Cmd+Z and the Undo button undo every saved action one by one, leave typing undo to the note box, and never overwrite a card Claude changed since (Adi, 2026-11-30)")
fl = re.search(r"function fill\(node,id\)\{(.*?)\n  \}", page, re.S).group(1)
check("node.classList.toggle('info',info)" in fl and ".card.info .pill,.card.info label.l,.card.info textarea,.card.info .actions,.card.info .attach,.card.info .nhint,.card.info .nimgs{display:none}" in page, "an info card (the look card, the editor's own uploads) shows no pill, note box or buttons (Adi, 2026-12-02)")
check("if(d.info)return show==='all'" in sm and "if(d.info||(cp&&pageOf(k)!==cp))return;" in page, "an info card never shows under To review or any status filter and is left out of the counts")
check("`info: true`" in skill, "the skill says which cards are info cards")
check('<textarea placeholder="Type a note. Paste or drop images here too."></textarea>' in page and "ta.addEventListener('paste'" in page and "ta.addEventListener('drop'" in page and 'class="nfile" type="file" accept="image/*"' in page and "await a.upload(f)" in page, "the note box takes images by paste, drop or Attach image, uploaded to the page's asset store (Adi, 2026-12-02)")
check(page.count("pushUndo(id,before,{note_imgs:") == 2, "attaching and removing a note image can both be undone")
check("`note_imgs`" in skill, "check reads the images attached to a note")
check('"E1 · char-cat"' in skill, "reference cards carry an E-code before their name, like H1 and B1 on frames (Adi, 2026-12-02)")
check('id="pages"' in page and "cards[id].page==='references'" in page and "if(cp&&pageOf(id)!==cp)return false" in page and "`page: \"references\"`" in skill, "reference cards live on a References page and frames on a Frames page, with a switch at the top (Adi, 2026-12-02)")
check('id="selbar"' in page and "function multi(id,btn,fn,label)" in page and all(f"multi(id,'{b}'" in page for b in [".send",".approve",".vid",".discard",".hide",".dl"]), "every card button goes through multi(): pressed on a selected card it applies to all selected cards (Adi, 2026-12-02)")
check("if(!(selected.has(id)&&selected.size>1))return [id]" in page, "a button on a card outside the selection acts on that card alone")
check("e.metaKey||e.ctrlKey" in page and "e.shiftKey&&anchor" in page and "e.key.toLowerCase()==='a'" in page and "e.key==='Escape'" in page and "'marquee'" in page, "select like desktop icons: drag box, Cmd/Ctrl-click, Shift-click range, Cmd/Ctrl+A, Esc clears")
check("t.tagName==='TEXTAREA'||t.tagName==='INPUT'" in page.split("Multi-select")[1], "Cmd/Ctrl+A inside a note box still selects the text, not the cards")
check("hist.push({group:grp" in page and "function undoGroup()" in page, "a multi-card action is one undo step that restores every card it changed")
check("[hidden]{display:none!important}" in page, "the page hides cards by itself, also where its host has no such rule (B438, 2026-12-17)")
check(all(x in skill for x in ["`want`", "lines.py time", "lines.py page", "lines.py split", "lines.py cut", "gate.py sound", "`line_id`", "`page: \"sound\"`"]), "the skill uses every part of the line cards: the sound first, one card per line, asking for another clip, the cut (Adi, 2026-12-17)")
check("`selected`" in skill or "multi-select" in skill.lower(), "the skill tells the editor about multi-select")
spec2 = importlib.util.spec_from_file_location("overview", HERE / "overview.py"); ov = importlib.util.module_from_spec(spec2); spec2.loader.exec_module(ov)
with tempfile.TemporaryDirectory() as d:
    d = pathlib.Path(d); th = d / "t.png"; th.write_bytes(b"\x89PNG")
    plan = {"title": "T · Prompts overview", "items": [{"id": "B2", "summary": "s", "elements": [{"name": "E4 NOSE", "id": "abc-1", "role": "NOSE", "thumb": str(th)}], "prompt": "STYLE <<<abc-1>>> is NOSE"},
                                                    {"id": "B2-NOSE", "under": "B2", "prompt": "p", "ask": "q?"}]}
    pg = ov.build(plan, d / "out").read_text(encoding="utf-8")
    check("<mark>@E4 NOSE</mark>" in pg and "&lt;&lt;&lt;abc-1" not in pg, "the overview highlights each tagged Element by name in the full prompt")
    check((d / "out" / "img").is_dir() and 'src="img/el_abc-1.png"' in pg and "https://" not in pg.split("<style>")[1].split("fonts.googleapis")[0], "the overview copies every picture next to the page, so no picture depends on an outside link")
    check('class="card under"' in pg and "2 prompts" in pg and "1 question for you" in pg, "the overview indents an item under its block and counts prompts and questions")
check("`/batch-gen overview`" in skill and "Generate only after the editor says go" in skill, "the skill has the overview command, and nothing is generated before go (Adi, 2026-12-02)")
check("const selectable=n=>!n.hidden;" in page, "every card on show can be selected, info cards too (Adi, 2026-12-02: the look and talking-line cards could not be Cmd-clicked)")
check("K=MAC?'Cmd':'Ctrl'" in page, "the page names Cmd on a Mac and Ctrl elsewhere, detected from the browser, never asked")
check('class="mic"' in page and "claude.use('dictation')" in page and "ta.dispatchEvent(new Event('input'))" in page and "body.nodict .mic{opacity:.5}" in page and "press the Globe (fn) key twice" in page and "Windows+H" in page, "every note box shows a Speak button with a mic icon: dictated words go into that box and save like typing; where dictation is not offered it is greyed and says why when clicked (Adi, 2026-12-02)")
check("dictation: {}" in skill, "the skill declares the dictation capability when it publishes a board")
check("Read the note box of every card that comes back, whatever its status or button" in skill and "A note on an approved card is direction for its next step" in skill, "check reads the note box on every card whatever button was pressed, drafts included; a note on an approved card goes into its video prompt (Adi, 2026-12-02)")
check("reaches Claude with any button you press" in page, "the page tells the editor every note reaches Claude, whatever button they press")
check("1. HOOK 1-SWIPING THE PHOTOS-1-OMNI.mp4" in skill and "`file_name`" in skill and "no copy in Downloads" in skill, "approved clips are numbered in edit order, only in broll (Adi, B434 2026-12-16)")
print(f"PASS: {ok} checks")
