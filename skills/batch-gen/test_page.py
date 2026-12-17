#!/usr/bin/env python3
"""python3 test_page.py [pictures folder] [--song file.mp3] [--board cards.json ...] : uses review_page.html like a person
would, in a hidden Chrome with real mouse and keyboard. The claude.ai storage is a stand-in, so nothing live is touched.
--song also plays lines of a real recording. --board also opens a saved copy of an old board (a list of {id, data}) on this
page and on --old <the page that board was made with>, and says what looks different. Mac only, needs Chrome and ffmpeg."""
import argparse, array, base64, http.server, json, math, os, re, secrets, socket, struct, subprocess, sys, tempfile, threading, time, urllib.request
HERE = os.path.dirname(os.path.abspath(__file__))
ap = argparse.ArgumentParser(); ap.add_argument("pics", nargs="?"); ap.add_argument("--song"); ap.add_argument("--board", action="append", default=[]); ap.add_argument("--old")
ap.add_argument("--page", default=os.path.join(HERE, "review_page.html"))
A = ap.parse_args()
PICS = A.pics or tempfile.mkdtemp(); os.makedirs(PICS, exist_ok=True)
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
bad = n_ok = 0

# The stand-in for claude.ai: a small document store with live listeners, and a tap on the speakers, so what is heard is measured.
STUB = """<style>[hidden]{display:none!important}</style><script>
window.store=%s;window.failSave=false;window.writes=[];
const copy=x=>JSON.parse(JSON.stringify(x)),subs=[],snap=(id,d)=>({id,exists:d!==undefined,data:()=>d===undefined?undefined:copy(d)});
window.fire=()=>subs.forEach(f=>f());
const db={doc:p=>({set:async d=>{store[p]=copy(d);fire()},update:async d=>{if(failSave){const e=new Error('no');e.code='unavailable';throw e}if(!store[p])throw new Error('no document '+p);
   Object.entries(d).forEach(([k,v])=>{if(k.includes('.')||v===undefined)throw new Error('bad field '+k);store[p][k]=copy(v)});writes.push([p,copy(d)]);setTimeout(fire,20)},
   onSnapshot:f=>{const g=()=>f(snap(p.split('/')[1],store[p]));subs.push(g);setTimeout(g,10)}}),
 collection:c=>({onSnapshot:f=>{const g=()=>f({metadata:{fromCache:false},docs:Object.entries(store).filter(([k])=>k.startsWith(c+'/')).map(([k,d])=>snap(k.split('/')[1],d))});subs.push(g);setTimeout(g,10)}})};
window.claude={use:async n=>n==='db'?db:n==='user'?{can:async()=>true}:n==='assets'?{upload:async b=>({id:'x',url:'/_blob/pic',name:b.name})}:null};
window.pressed=0;document.addEventListener('mousedown',()=>{window.pressed=performance.now()},true);
window.heard=[];const oc=AudioNode.prototype.connect;AudioNode.prototype.connect=function(to,...r){if(to===this.context.destination&&!this.tap){this.tap=true;const c=this.context,
   p=c.createScriptProcessor(1024,1,1);p.onaudioprocess=e=>{const d=e.inputBuffer.getChannelData(0);heard.push([performance.now(),e.playbackTime,c.sampleRate,Array.from(d)])};oc.call(this,p);oc.call(p,c.destination)}return oc.call(this,to,...r)};
</script>"""


def make(args, out):
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *args, out], check=True)
    return open(out, "rb").read()


tmp = tempfile.mkdtemp()
# Each second of the test song is its own note (200 Hz, 300 Hz, 400 Hz ...), so the note that is heard says which second is playing.
tones = os.path.join(tmp, "tones.wav"); SR = 44100
with open(tones, "wb") as f:
    pcm = array.array("h", (int(12000 * math.sin(2 * math.pi * (200 + 100 * (i // SR)) * i / SR)) for i in range(SR * 12)))
    f.write(b"RIFF" + struct.pack("<I", 36 + len(pcm) * 2) + b"WAVEfmt " + struct.pack("<IHHIIHH", 16, 1, 1, SR, SR * 2, 2, 16) + b"data" + struct.pack("<I", len(pcm) * 2) + pcm.tobytes())
files = {"/sound/tones.wav": open(tones, "rb").read(), "/sound/tones.mp3": make(["-i", tones, "-b:a", "160k"], os.path.join(tmp, "t.mp3"))}
if A.song:
    files["/sound/song.mp3"] = open(A.song, "rb").read()
blobs = {"pic": make(["-f", "lavfi", "-i", "color=c=0x6b8e7f:s=270x480", "-frames:v", "1"], os.path.join(tmp, "p.png")),
         "clip": make(["-f", "lavfi", "-i", "testsrc=s=270x480:r=24:d=3", "-pix_fmt", "yuv420p", "-movflags", "+faststart"], os.path.join(tmp, "c.mp4"))}
pages = {}


class H(http.server.BaseHTTPRequestHandler):
    def log_message(self, *a): pass

    def do_GET(self):
        path = self.path.split("?")[0]
        b = pages.get(path) or files.get(path) or (blobs["clip" if "clip" in path else "pic"] if path.startswith("/_blob/") and "gone" not in path else None)
        if b is None:
            self.send_response(404); self.end_headers(); return
        a, z, r = 0, len(b) - 1, re.match(r"bytes=(\d+)-(\d*)", self.headers.get("Range") or "")
        if r:
            a, z = int(r[1]), int(r[2]) if r[2] else z
        self.send_response(206 if r else 200)
        self.send_header("Content-Type", "text/html; charset=utf-8" if path in pages else "audio/wav" if path.endswith("wav") else "audio/mpeg" if path.endswith("mp3") else "image/png" if b[:4] == b"\x89PNG" else "video/mp4")
        self.send_header("Accept-Ranges", "bytes")
        if r:
            self.send_header("Content-Range", f"bytes {a}-{z}/{len(b)}")
        self.send_header("Content-Length", str(z - a + 1)); self.end_headers()
        try:
            self.wfile.write(b[a:z + 1])
        except OSError:
            pass


srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), H)
threading.Thread(target=srv.serve_forever, daemon=True).start()
URL = f"http://127.0.0.1:{srv.server_address[1]}"
prof = tempfile.mkdtemp()
chrome = subprocess.Popen([CHROME, "--headless=new", "--mute-audio", f"--user-data-dir={prof}", "--no-first-run", "--remote-debugging-port=0", "--window-size=1280,1000", "about:blank"],
                          stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


class Tab:
    """just enough of the Chrome DevTools protocol"""
    def __init__(self):
        for _ in range(100):
            try:
                port = open(os.path.join(prof, "DevToolsActivePort")).readline().strip(); break
            except OSError:
                time.sleep(.1)
        t = next(x for x in json.load(urllib.request.urlopen(f"http://127.0.0.1:{port}/json")) if x["type"] == "page")
        self.s = socket.create_connection(("127.0.0.1", int(port))); self.n = 0; self.errors = []
        self.s.sendall(f"GET {t['webSocketDebuggerUrl'].split(port, 1)[1]} HTTP/1.1\r\nHost: 127.0.0.1:{port}\r\nUpgrade: websocket\r\nConnection: Upgrade\r\nSec-WebSocket-Key: {base64.b64encode(secrets.token_bytes(16)).decode()}\r\nSec-WebSocket-Version: 13\r\n\r\n".encode())
        self.f = self.s.makefile("rb")
        while self.f.readline().strip():
            pass

    def read(self):
        out = b""
        while True:
            a, b = self.f.read(2); n = b & 127
            n = struct.unpack(">H", self.f.read(2))[0] if n == 126 else struct.unpack(">Q", self.f.read(8))[0] if n == 127 else n
            out += self.f.read(n)
            if a & 128:
                return json.loads(out)

    def cmd(self, method, **params):
        self.n += 1
        d = json.dumps({"id": self.n, "method": method, "params": params}).encode(); m = secrets.token_bytes(4)
        head = bytes([129]) + (bytes([128 | len(d)]) if len(d) < 126 else bytes([254]) + struct.pack(">H", len(d)) if len(d) < 65536 else bytes([255]) + struct.pack(">Q", len(d)))
        self.s.sendall(head + m + bytes(c ^ m[i % 4] for i, c in enumerate(d)))
        while True:
            r = self.read()
            if r.get("method") == "Runtime.exceptionThrown":
                self.errors.append(r["params"]["exceptionDetails"].get("exception", {}).get("description", "?"))
            if r.get("id") == self.n:
                return r.get("result", r)

    def js(self, code, gesture=False):
        r = self.cmd("Runtime.evaluate", expression=f"(async()=>{{{code}}})()", awaitPromise=True, returnByValue=True, userGesture=gesture)
        if "exceptionDetails" in r:
            raise AssertionError(r["exceptionDetails"])
        return r["result"].get("value")

    def wait(self, cond, why, secs=8):
        for _ in range(int(secs * 10)):
            if self.js("return !!(" + cond + ")"):
                time.sleep(.15)  # the page hears about a saved change a moment later
                return True
            time.sleep(.1)
        check(False, "waited for: " + why)
        return False

    def click(self, sel, text=None, mod=0):
        at = self.js(f"const e=[...document.querySelectorAll({json.dumps(sel)})].find(e=>e.offsetParent&&({json.dumps(text)}===null||e.textContent.includes({json.dumps(text)})));if(!e)return null;"
                     "e.scrollIntoView({block:'center'});await new Promise(r=>setTimeout(r,60));const r=e.getBoundingClientRect();const x=r.x+r.width/2,y=r.y+r.height/2,t=document.elementFromPoint(x,y);return [x,y,e===t||e.contains(t)]")
        if not at or not at[2]:
            check(False, f"could not press {sel} {text or ''}: " + ("it isn't on the page" if not at else "something covers it")); return
        for k, b in (("mousePressed", 1), ("mouseReleased", 0)):
            self.cmd("Input.dispatchMouseEvent", type=k, x=at[0], y=at[1], button="left", buttons=b, clickCount=1, modifiers=mod)

    def type(self, s): self.cmd("Input.insertText", text=s)

    def key(self, k, code, mod=0):
        for t in ("keyDown", "keyUp"):
            self.cmd("Input.dispatchKeyEvent", type=t, key=k, code="Key" + k.upper(), windowsVirtualKeyCode=code, modifiers=mod)

    def size(self, w, h, phone=False): self.cmd("Emulation.setDeviceMetricsOverride", width=w, height=h, deviceScaleFactor=1, mobile=phone)

    def shot(self, name, full=False):
        p = {}
        if full:
            w, h = self.js("return [innerWidth,Math.min(document.documentElement.scrollHeight,6000)]"); p = {"captureBeyondViewport": True, "clip": {"x": 0, "y": 0, "width": w, "height": h, "scale": 1}}
        open(os.path.join(PICS, name), "wb").write(base64.b64decode(self.cmd("Page.captureScreenshot", format="png", **p)["data"]))

    def open(self, store, page=None, path="/"):
        html = open(page or A.page, encoding="utf-8").read()
        assert html.count("<script>\n") == 1
        pages[path] = html.replace("<script>\n", STUB % json.dumps(store).replace("</", "<\\/") + "\n<script>\n", 1).encode()
        self.errors.clear()
        self.cmd("Page.navigate", url=URL + path); time.sleep(.3)
        self.js("try{localStorage.clear()}catch(e){}")
        self.cmd("Page.navigate", url=URL + path + "?" + secrets.token_hex(4))
        self.wait("document.querySelector('.card,.lcard')", "the board to load")


def check(ok, what):
    global bad, n_ok
    bad += not ok; n_ok += bool(ok)
    print("ok  " if ok else "FAIL", what, flush=True)


def sql(s): return T.js("return " + s)


def heard(after=0):
    """What came out of the speakers, from that many seconds after the last press: [(clock, note in Hz, or None when silent)], one row per 1024 samples."""
    out = []
    for _, at, rate, d in T.js(f"return heard.filter(r=>r[0]>=pressed+{after * 1000})"):
        if max(map(abs, d)) < .01:
            out.append((at, None)); continue
        cross = [i - d[i] / (d[i + 1] - d[i]) for i in range(len(d) - 1) if d[i] <= 0 < d[i + 1]]
        out.append((at, round(rate * (len(cross) - 1) / (cross[-1] - cross[0])) if len(cross) > 2 else 0))
    return out


def played():
    """(start second, end second) of the test song that was heard, from its notes."""
    rows = [(a, h) for a, h in heard() if h]
    if not rows:
        return None
    step = 1024 / T.js("return heard[0][2]")
    secs = lambda h: (h - 200) / 100
    first = [r for r in rows if abs(r[1] - rows[2][1]) < 12]; last = [r for r in rows if abs(r[1] - rows[-3][1]) < 12]
    return round(secs(rows[2][1])) + 1 - len(first) * step, round(secs(rows[-3][1])) + len(last) * step


card = lambda line, clip, **k: {"order": 1, "line_id": line, "clip": clip, "line": "the words", "label": f"{line} clip {clip}", "idea": "what it shows", "status": "review",
                                "versions": [{"model": "GPT Image 2.6", "change": "first", "takes": [{"img": f"/_blob/pic-{line}-{clip}", "job": f"j-{line}-{clip}"}]}], "pick": 0, "pick_take": 0, **k}
video = {"url": "/_blob/clip-a", "job": "v1", "from": 0}
LINES = {
    "meta/batch": {"batch": "T1", "title": "Test batch"},
    "cards/song": {"order": 0, "page": "sound", "status": "review", "label": "Song", "line": "The whole song", "versions": [{"model": "Suno", "change": "first", "takes": [
        {"sound": "sound/tones.mp3", "job": "s1", "label": "Hook 1A", "lines": [{"t0": 1, "text": "Line one", "who": "Grey cat"}, {"t0": 3, "text": "Line two"}]},
        {"sound": "sound/tones.wav", "job": "s2", "label": "Hook 1B", "lines": [{"t0": 0, "text": "Other hook"}]}]}]},
    "cards/ref1": {"order": -5, "page": "references", "status": "approved", "label": "E1 · char-cat", "line": "Character", "versions": [{"model": "m", "change": "c", "takes": [{"img": "/_blob/pic-ref", "job": "r"}]}]},
    "lines/a": {"order": 1, "label": "1A.1", "block": "Hook 1A", "text": "I drink from a bowl.", "sound": "sound/tones.mp3", "t0": 1.0, "t1": 3.0},
    "lines/b": {"order": 2, "label": "2.1", "block": "Block 2", "text": "My bowl's water sits there all day.", "sound": "sound/tones.mp3", "t0": 3.0, "t1": 7.0},
    "lines/c": {"order": 3, "label": "2.2", "block": "Block 2", "text": "Hair and dust from my paws float in and stay.", "sound": "sound/tones.wav", "t0": 7.0, "t1": 10.0},
    "lines/d": {"order": 4, "label": "2.3", "block": "Block 2", "text": "No picture here yet.", "sound": "sound/tones.mp3", "t0": 10.0, "t1": 11.0},
    "lines/e": {"order": 5, "label": "2.4", "block": "Block 2", "text": "No sound here yet."},
    "cards/a1": card("a", 1),
    "cards/b1": card("b", 1, video=video, status="video_ready"), "cards/b2": card("b", 2, at=2.5),
    "cards/c1": card("c", 1), "cards/c2": card("c", 2), "cards/c3": card("c", 3),
    "cards/x1": {"order": 9, "status": "review", "label": "End card", "line": "No line of its own", "versions": [{"model": "m", "change": "c", "takes": [{"img": "/_blob/pic-x", "job": "x"}]}]},
}
SHOWN = "Object.fromEntries([...document.querySelectorAll('.lcard')].map(n=>[n.dataset.line,[...n.querySelectorAll('.card')].filter(c=>c.offsetParent).map(c=>c.dataset.id)]))"
PILL = lambda l: sql(f"document.querySelector('#line-{l} .lhead .pill').textContent")
T = Tab()
try:
    T.cmd("Runtime.enable"); T.cmd("Page.enable"); T.size(1280, 1000)
    T.open(LINES)
    T.wait("document.querySelectorAll('.lcard').length===5", "five line cards")
    time.sleep(.3)

    # -- one card a line, its clips inside it
    check(sql("[...document.querySelectorAll('#pages button')].filter(b=>!b.hidden).map(b=>b.textContent).join()") == "Sound,References,Frames", "the page has a Sound, a References and a Frames page")
    check(sql("[...document.querySelectorAll('#grid>.card,#grid>.lcard')].filter(n=>n.offsetParent).map(n=>n.id).join()") == "line-a,line-b,line-c,line-d,line-e,card-x1", "the lines stand in script order, and a clip with no line keeps its own card: " + sql("[...document.querySelectorAll('#grid>.card,#grid>.lcard')].filter(n=>n.offsetParent).map(n=>n.id).join()"))
    check(sql(SHOWN) == {"a": ["a1"], "b": ["b1"], "c": ["c1"], "d": [], "e": []}, "each line shows one clip at a time")
    check("5 lines done" in sql("document.getElementById('counts').textContent"), "the counts say how many lines are done")
    check(sql("document.querySelector('#line-e .play').disabled") and not sql("document.querySelector('#line-d .play').disabled"), "a line with no sound can't be played; a line with no picture can")
    check(sql("document.querySelector('#line-b .ltabs').textContent") == "Clip 1 · 0.0–2.5 sClip 2 · 2.5–4.0 s+ Clip", "each clip says which seconds of the line it covers: " + str(sql("document.querySelector('#line-b .ltabs').textContent")))
    check("1.0–2.0" in sql("document.querySelector('#line-c .ltabs').textContent"), "clips with no times of their own share the line evenly")
    T.shot("1_lines.png", full=True)

    # -- a line plays, from its own second to its own second
    def play(line, secs):
        T.js("heard.length=0"); t = time.time(); T.click(f"#line-{line} .play"); T.wait("heard.some(r=>Math.max(...r[3])>.01)", f"sound on line {line}", 4)
        return time.time() - t
    for line, a, z in (("a", 1, 3), ("b", 3, 7), ("c", 7, 10)):
        play(line, z - a)
        T.wait(f"document.querySelector('#line-{line} .play').getAttribute('aria-pressed')==='false'", f"line {line} to stop by itself", z - a + 3)
        time.sleep(.15); got = played()
        check(got and abs(got[0] - a) < .2 and abs(got[1] - z) < .2, f"line {line} plays {a}.00 to {z}.00 s of the sound: heard {got[0]:.2f} to {got[1]:.2f}" if got else f"line {line} made no sound")

    # -- the picture follows the line
    T.js("window.seen=[];window.iv=setInterval(()=>{const c=[...document.querySelectorAll('#line-c .card')].find(x=>x.offsetParent);seen.push([performance.now(),c&&c.dataset.id])},20)")
    T.click("#line-c .play"); T.wait("document.querySelector('#line-c .play').getAttribute('aria-pressed')==='true'", "line c to play"); time.sleep(3.4)
    seen = T.js("clearInterval(iv);return seen.filter(s=>s[0]>=pressed)"); at = {}
    for t, c in seen:
        at.setdefault(c, t)
    check(list(at) == ["c1", "c2", "c3"] and all(abs((at[b] - at[a]) / 1000 - 1) < .2 for a, b in (("c1", "c2"), ("c2", "c3"))), "three clips take turns while their line plays, one second each: " + ", ".join(f"{k} {(v - at['c1']) / 1000:.2f}" for k, v in at.items()))
    T.click("#line-b .play"); T.wait("document.querySelector('#card-b1 video')&&!document.querySelector('#card-b1 video').paused", "the clip to run with its line")
    check(sql("document.querySelector('#card-b1 video').muted"), "a clip is silent under the line, so nothing sings twice")
    # -- one sound at a time
    T.js("heard.length=0"); T.click("#line-a .play"); time.sleep(.6)
    check(sql("[...document.querySelectorAll('.play[aria-pressed=true]')].map(b=>b.closest('.lcard').dataset.line).join()") == "a", "starting another line stops the first")
    notes = {h for _, h in heard(.1) if h}
    check(notes and all(abs(h - 300) < 12 for h in notes), f"and only the new one is heard: {sorted(notes)} Hz, and line a is 300")
    T.click("#line-a .play"); time.sleep(.5)
    check(sql("document.querySelectorAll('.play[aria-pressed=true]').length") == 0 and not any(h for _, h in heard(.1)), "the same button stops it")

    # -- the buttons act on the clip on show, and only on it
    T.click("#line-c .ltabs button", "Clip 2"); check(sql(SHOWN)["c"] == ["c2"], "pressing Clip 2 shows clip 2")
    T.click("#card-c2 .approve"); T.wait("store['cards/c2'].status==='approved'", "clip 2 approved")
    check([sql(f"store['cards/c{i}'].status") for i in (1, 3)] == ["review"] * 2 and "1 of 3 approved" in PILL("c"), "Approve on clip 2 approves clip 2 alone: " + PILL("c"))
    T.click("#line-c .ltabs button", "Clip 1"); T.click("#card-c1 textarea"); T.type("make her look up"); time.sleep(.2)
    T.js("store['cards/x1'].label='End card 2';fire()"); time.sleep(.2)
    check(sql("document.activeElement.closest('.card')&&document.activeElement.closest('.card').dataset.id") == "c1" and sql("document.activeElement.value") == "make her look up", "another change on the page leaves the note being typed alone")
    T.click("#card-c1 .send"); T.wait("store['cards/c1'].status==='revise'", "the note sent")
    check(sql("store['cards/c1'].note") == "make her look up" and sql("store['cards/c3'].note||''") == "", "a note lands on the clip on show alone")
    T.js("store['cards/c1'].status='approved';fire()"); time.sleep(.2)
    T.click("#line-c .ltabs button", "Clip 3"); T.click("#card-c3 .approve"); T.wait("store['cards/c3'].status==='approved'", "clip 3 approved"); time.sleep(.2)
    check(PILL("c") == "done" and sql("document.getElementById('line-c').dataset.state") == "done", "the card is done at the last approval")
    check("1 of 5 lines done" in sql("document.getElementById('counts').textContent"), "and the count follows")
    T.click("#line-c .ltabs button", "Clip 3"); T.click("#card-c3 .discard"); T.wait("store['cards/c3'].status==='discarded'", "clip 3 discarded"); time.sleep(.2)
    check(PILL("c") == "done" and "Clip 3" not in sql("document.querySelector('#line-c .ltabs').textContent") and "0.0–1.5" in sql("document.querySelector('#line-c .ltabs').textContent"), "a discarded clip leaves the line, and the rest share its time")
    T.click("#undo"); T.wait("store['cards/c3'].status==='approved'", "undo to bring clip 3 back")

    # -- asking for another clip
    T.click("#line-a .ltabs .add"); check(sql("document.activeElement.closest('.lask')!==null"), "+ Clip opens a box to say what it should show")
    T.type("a close-up of the bowl"); T.shot("2_ask.png"); T.click("#line-a .lask .yes"); T.wait("(store['lines/a'].want||[]).length===1", "the request saved")
    w = sql("store['lines/a']"); check(w["want"][0]["note"] == "a close-up of the bowl" and w["touched_at"] == w["want"][0]["at"] or abs(len(w["touched_at"]) - 24) < 2, "the request keeps its note and the time it was made")
    time.sleep(.2); check(PILL("a") == "1 more asked for" and "Clip 2 · asked for" in sql("document.querySelector('#line-a .ltabs').textContent"), "the card says one more was asked for")
    T.click("#line-a .ltabs .asked"); T.wait("store['lines/a'].want.length===0", "the request taken back"); T.click("#undo"); T.wait("store['lines/a'].want.length===1", "undo to bring the request back")
    T.js("store['cards/a2']={...JSON.parse(JSON.stringify(store['cards/a1'])),clip:2,label:'a clip 2'};store['lines/a'].want=[];fire()"); time.sleep(.3)
    check("Clip 2 · 1.0–2.0 s" in sql("document.querySelector('#line-a .ltabs').textContent") and sql("document.querySelectorAll('#line-a .card').length") == 2, "the new clip lands in the same card")
    # the sound file is missing
    T.js("window.was=store['lines/d'].sound;store['lines/d'].sound='sound/gone.mp3';fire()"); time.sleep(.2); T.click("#line-d .play"); time.sleep(.5)
    check("The sound did not play" in sql("document.getElementById('status').textContent"), "a sound that is missing says so instead of staying silent")
    T.js("store['lines/d'].sound=was;fire()"); time.sleep(.2)
    # a save somewhere else redraws the page while a button is held down: the press must still count
    T.js("window.held=document.querySelector('#line-d .ltabs .add');fire()"); time.sleep(.2)
    check(sql("held===document.querySelector('#line-d .ltabs .add')"), "a save somewhere else doesn't swap a button from under the mouse")
    T.js("failSave=true"); T.click("#line-d .ltabs .add"); T.click("#line-d .lask .yes"); time.sleep(.4)
    check("did not save" in sql("document.getElementById('status').textContent") and sql("!document.querySelector('#line-d .lask').hidden"), "a request that can't be saved says so and keeps the box open")
    T.js("failSave=false"); T.click("#line-d .lask .no")

    # -- the song is made again: new times, approvals kept
    before = {k: sql(f"store['cards/{k}'].status") for k in ("c1", "c2", "c3")}
    T.js("Object.assign(store['lines/c'],{t0:2,t1:4,sound:'sound/tones.mp3'});fire()"); time.sleep(.3)
    play("c", 2); T.wait("document.querySelector('#line-c .play').getAttribute('aria-pressed')==='false'", "line c to end", 5); time.sleep(.15); got = played()
    check(got and abs(got[0] - 2) < .2 and abs(got[1] - 4) < .2 and {k: sql(f"store['cards/{k}'].status") for k in before} == before and PILL("c") == "done", f"with new times the same card plays the new stretch ({got[0]:.2f} to {got[1]:.2f}) and stays approved")

    # -- filters, search, select all
    T.js("const s=document.getElementById('show');s.value='review';s.dispatchEvent(new Event('change'))"); time.sleep(.2)
    check(sql("[...document.querySelectorAll('.lcard')].filter(n=>n.offsetParent).map(n=>n.dataset.line).join()") == "a,b", "To review shows only the lines that still wait")
    T.js("const s=document.getElementById('show');s.value='all';s.dispatchEvent(new Event('change'));const q=document.getElementById('q');q.value='dust paws';q.dispatchEvent(new Event('input'))"); time.sleep(.4)
    check(sql("[...document.querySelectorAll('.lcard,#grid>.card')].filter(n=>n.offsetParent).map(n=>n.id).join()") == "line-c", "search finds a line by its words")
    T.js("const q=document.getElementById('q');q.value='';q.dispatchEvent(new Event('input'));document.activeElement.blur()"); time.sleep(.4)
    T.key("a", 65, 4); time.sleep(.2); sel = sql("[...document.querySelectorAll('.card.sel')].map(c=>c.dataset.id)")
    check(sel and all(sql(f"!!document.getElementById('card-{c}').offsetParent") for c in sel), f"Cmd+A selects only the clips you can see: {sel}")
    T.js("document.getElementById('selclear').click()")

    # -- the Sound page
    T.click("#pages button", "Sound"); time.sleep(.3)
    check(sql("[...document.querySelectorAll('.card,.lcard')].filter(n=>n.offsetParent).map(n=>n.id).join()") == "card-song", "the Sound page holds the recording and nothing else")
    T.click("#card-song .slines button", "Line two"); T.wait("document.querySelector('#card-song audio').currentTime>=3&&!document.querySelector('#card-song audio').paused", "the recording to play from line two")
    check(sql("document.querySelector('#card-song .slines [aria-current=true]').textContent").endswith("Line two"), "the line being sung is marked")
    T.type(""); T.click("#card-song textarea"); T.type("the tabby is too fast"); time.sleep(.5)
    check(not sql("document.querySelector('#card-song audio').paused"), "typing a note doesn't stop the song")
    T.click("#card-song .ltabs button", "Hook 1B"); time.sleep(.2); check(sql("document.querySelector('#card-song audio').src").endswith("tones.wav"), "each recording has its own button")
    T.shot("3_sound.png", full=True)
    T.click("#card-song .approve"); T.wait("store['cards/song'].status==='approved'", "the sound approved")
    check(not sql("[...document.querySelectorAll('#card-song .vid,#card-song .dl')].some(b=>b.offsetParent)"), "a recording has no video or download button")

    # -- a phone
    T.size(390, 800, True); T.click("#pages button", "Frames"); time.sleep(.3)
    check(sql("document.documentElement.scrollWidth<=innerWidth"), "on a phone nothing runs off the side"); T.shot("4_phone.png")
    T.size(1280, 1000); check(not T.errors, f"no errors on the page: {T.errors[:2]}")

    # -- a real recording
    if A.song:
        T.open({**{k: v for k, v in LINES.items() if not k.startswith("lines/")}, **{"lines/a": {"order": 1, "label": "1", "text": "real", "sound": "sound/song.mp3", "t0": 31.4, "t1": 34.1}}})
        T.wait("document.querySelector('#line-a .play')", "the real song's line"); t = time.time(); T.click("#line-a .play")
        T.wait("heard.some(r=>Math.max(...r[3])>.01)", "the real song", 15); first = time.time() - t
        T.wait("document.querySelector('#line-a .play').getAttribute('aria-pressed')==='false'", "its line to end", 8); time.sleep(.2)
        raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", A.song, "-ac", "1", "-ar", str(T.js("return heard[0][2]")), "-f", "f32le", "-"], capture_output=True, check=True).stdout
        src = array.array("f", raw); rows = T.js("return heard"); rate = rows[0][2]; live = [r for r in rows if max(map(abs, r[3])) > .001]
        def where(piece, near):
            lo, best = int((near - .4) * rate), (-9, 0)
            for step, span in ((24, range(0, int(.8 * rate), 24)), (1, range(-30, 31))):
                base = lo if step == 24 else best[1]
                for o in span:
                    s = src[base + o:base + o + 1024]
                    if len(s) == 1024:
                        c = sum(x * y for x, y in zip(piece[::4], s[::4]))
                        if c > best[0]:
                            best = (c, base + o)
            return best[1] / rate
        a, z = where(live[3][3], 31.4) - 3 * 1024 / rate, where(live[-4][3], 34.1) + 4 * 1024 / rate
        check(abs(a - 31.4) < .2 and abs(z - 34.1) < .2, f"a real song's line, 31.40 to 34.10 s, is heard from {a:.2f} to {z:.2f} ({first:.1f} s after the first press, the song loading included)")
        check(not T.errors, f"no errors with the real song: {T.errors[:2]}")

    # -- boards made before this version
    LOOK = ("[...document.querySelectorAll('#grid>.card,#grid>.lcard')].filter(n=>n.offsetParent).map(n=>{const r=n.getBoundingClientRect(),f=n.querySelector('.frame'),q=f.getBoundingClientRect();"
            "return [n.id,Math.round(r.x),Math.round(r.y+scrollY),Math.round(r.width),Math.round(r.height),Math.round(q.width),Math.round(q.height),n.innerText.replace(/\\s+/g,' '),f.querySelectorAll('img').length,f.querySelectorAll('video').length,[...n.querySelectorAll('button')].filter(b=>b.offsetParent).length]})")
    for b in A.board:
        docs = {"cards/" + d["id"]: d["data"] for d in json.load(open(b))}; name = os.path.basename(b)
        looks = []
        for which in (A.old, A.page):
            T.open(docs, which); time.sleep(1.2); views = {}
            for v in ("all", "review", "approved", "discarded"):
                T.js(f"const s=document.getElementById('show');s.value='{v}';s.dispatchEvent(new Event('change'))"); time.sleep(.4); views[v] = T.js("return " + LOOK)
            first = next(d for d, x in docs.items() if x.get("status") == "approved" and not x.get("info")).split("/")[1]
            T.js("const s=document.getElementById('show');s.value='all';s.dispatchEvent(new Event('change'))"); time.sleep(.3); T.js("writes.length=0")
            T.click(f"#card-{first} textarea"); T.type(" one more thing"); T.click(f"#card-{first} .send"); time.sleep(.4); T.click("#undo"); time.sleep(.4)
            wrote = [[p, {k: v for k, v in d.items() if k not in ("touched_at", "updated_by_adi", "draft_at")}] for p, d in T.js("return writes")]
            looks.append((views, wrote, list(T.errors), sql("document.getElementById('pages').hidden"), sql("document.getElementById('counts').textContent")))
        old, new = looks
        diff = [(v, o[0]) for v in old[0] for o, n in zip(old[0][v], new[0][v]) if o != n] + [v for v in old[0] if len(old[0][v]) != len(new[0][v])]
        check(not diff and old[3:] == new[3:], f"{name}: {len(docs)} cards stand in the same place, size and words as on the page they were made with, in all four views" + (f": {diff[:3]}" if diff else ""))
        check(old[1] == new[1] and old[1], f"{name}: typing a note, sending it and undoing it saves the same {len(old[1])} changes")
        check(not new[2], f"{name}: no errors: {new[2][:2]}")
finally:
    chrome.terminate()
print(f"\n{'PASS' if not bad else 'FAIL'}: {n_ok} checks passed, {bad} failed. Pictures in {PICS}")
sys.exit(bool(bad))
