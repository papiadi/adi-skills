#!/usr/bin/env python3
"""python3 test_page.py <board.mp4> <cuts.json> [pictures folder] : uses draft_page.html like a person would, in a hidden
Chrome with real mouse, keyboard and paste. The claude.ai storage is a stand-in, so nothing live is touched. Mac only."""
import base64, http.server, json, os, re, secrets, socket, struct, subprocess, sys, tempfile, threading, time, urllib.request
HERE = os.path.dirname(os.path.abspath(__file__))
VIDEO, CUTS = sys.argv[1], json.load(open(sys.argv[2]))
PICS = sys.argv[3] if len(sys.argv) > 3 else tempfile.mkdtemp()
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
bad = 0
STUB = """<script>
window.store={'meta/cut':{title:'Test cut 1',subtitle:'s',version:1,video:'/_blob/one',cuts:CUTS}};window.files={};window.failSave=false;window.failUpload=false;window.gone=[];
const subs=[],snap=(id,d)=>({id,exists:d!==undefined,data:()=>d===undefined?undefined:JSON.parse(JSON.stringify(d))});window.fire=()=>subs.forEach(f=>f());
const db={doc:p=>({set:async d=>{if(failSave)throw new Error('no');store[p]=JSON.parse(JSON.stringify(d));fire()},delete:async()=>{delete store[p];fire()},onSnapshot:f=>{const g=()=>f(snap(p.split('/')[1],store[p]));subs.push(g);g()}}),
 collection:c=>({onSnapshot:f=>{const g=()=>f({docs:Object.entries(store).filter(([k])=>k.startsWith(c+'/')).map(([k,d])=>snap(k.split('/')[1],d))});subs.push(g);g()}})};
const assets={upload:async b=>{if(failUpload)throw new Error('refused');const id='f'+Object.keys(files).length;const r=await fetch('/up/'+id,{method:'POST',body:b});files[id]={type:b.type,size:b.size,name:b.name};return {id,url:'/_blob/'+id,sizeBytes:b.size,contentType:b.type}},delete:async id=>{gone.push(id)}};
window.claude={use:async n=>n==='db'?db:n==='assets'?assets:n==='user'?{can:async()=>true}:null};
</script>"""
blobs = {"one": open(VIDEO, "rb").read()}
blobs["two"] = blobs["one"]
page = open(os.path.join(HERE, "draft_page.html"), encoding="utf-8").read().replace("<script>\n(function(){", STUB.replace("CUTS", json.dumps(CUTS)) + "\n<script>\n(function(){", 1)


class H(http.server.BaseHTTPRequestHandler):
    def log_message(self, *a): pass

    def do_POST(self):
        blobs[self.path.split("/")[-1]] = self.rfile.read(int(self.headers["Content-Length"]))
        self.send_response(204); self.end_headers()

    def do_GET(self):
        b = page.encode() if self.path == "/" else blobs.get(self.path.split("/")[-1])
        if b is None:
            self.send_response(404); self.end_headers(); return
        a, z, r = 0, len(b) - 1, re.match(r"bytes=(\d+)-(\d*)", self.headers.get("Range") or "")
        if r:
            a, z = int(r[1]), int(r[2]) if r[2] else z
        self.send_response(206 if r else 200)
        self.send_header("Content-Type", "text/html; charset=utf-8" if self.path == "/" else "image/png" if b[:4] == b"\x89PNG" else "video/mp4")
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
prof = tempfile.mkdtemp()
chrome = subprocess.Popen([CHROME, "--headless=new", "--mute-audio", f"--user-data-dir={prof}", "--no-first-run", "--remote-debugging-port=0", "--autoplay-policy=no-user-gesture-required",
                           "--window-size=1280,1100", "about:blank"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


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

    def js(self, code):
        r = self.cmd("Runtime.evaluate", expression=f"(async()=>{{{code}}})()", awaitPromise=True, returnByValue=True, userGesture=True)
        if "exceptionDetails" in r:
            raise AssertionError(r["exceptionDetails"])
        return r["result"].get("value")

    def wait(self, cond, why):
        for _ in range(80):
            if self.js("return !!(" + cond + ")"):
                return True
            time.sleep(.1)
        check(False, "waited for: " + why)

    def mouse(self, kind, x, y):
        self.cmd("Input.dispatchMouseEvent", type=kind, x=x, y=y, button="left", buttons=0 if kind == "mouseReleased" else 1, clickCount=1)

    def click(self, sel):
        x, y = self.js(f"const e=document.querySelector({json.dumps(sel)});e.scrollIntoView({{block:'nearest'}});const r=e.getBoundingClientRect();return [r.x+r.width/2,r.y+r.height/2]")
        self.mouse("mousePressed", x, y); self.mouse("mouseReleased", x, y)

    def drag(self, pts):
        """pts: fractions of the picture"""
        x, y, w, h = self.js("const r=document.getElementById('ink').getBoundingClientRect();return [r.x,r.y,r.width,r.height]")
        q = [(x + a * w, y + b * h) for a, b in pts]
        self.mouse("mousePressed", *q[0])
        for a in q[1:]:
            self.mouse("mouseMoved", *a)
        self.mouse("mouseReleased", *q[-1])

    def type(self, s): self.cmd("Input.insertText", text=s)

    def key(self, k, code, mod=0):
        for t in ("keyDown", "keyUp"):
            self.cmd("Input.dispatchKeyEvent", type=t, key=k, code=k, windowsVirtualKeyCode=code, modifiers=mod, **({"text": "\r"} if k == "Enter" and t == "keyDown" and not mod else {}))

    def shot(self, name):
        open(os.path.join(PICS, name), "wb").write(base64.b64decode(self.cmd("Page.captureScreenshot", format="png")["data"]))


def check(ok, what):
    global bad
    bad += not ok
    print("ok  " if ok else "FAIL", what, flush=True)


def notes(): return T.js("return Object.entries(store).filter(([k])=>k.startsWith('comments/')).map(([k,d])=>({...d,id:k.split('/')[1]})).sort((a,b)=>a.at<b.at?-1:1)")
def seek(t): T.js(f"const v=document.getElementById('v');v.currentTime={t};await new Promise(r=>v.addEventListener('seeked',r,{{once:true}}))")
INK = "const i=document.getElementById('ink'),d=i.getContext('2d').getImageData(0,0,i.width,i.height).data;let n=0;for(let k=3;k<d.length;k+=4)if(d[k]>40)n++;return n"
card = lambda t: next(c["card"] for c in CUTS if c["t0"] <= t < c["t1"])
try:
    T = Tab(); T.cmd("Runtime.enable"); T.cmd("Page.enable")
    T.cmd("Page.navigate", url=f"http://127.0.0.1:{srv.server_port}/")
    T.wait("document.getElementById('v')&&document.getElementById('v').readyState>=2", "the video to load")
    end = CUTS[-1]["t1"]; t1, t2, t3 = end * .2, end * .5, end * .8

    # 1. type while it plays
    seek(t1); T.js("const v=document.getElementById('v');v.muted=true;await v.play()"); time.sleep(.3)
    T.click("#note"); T.type("Too fast here"); time.sleep(.1)
    stop = T.js("const v=document.getElementById('v');return [v.paused,v.currentTime]")
    T.click("#add"); T.wait("document.querySelectorAll('#list li').length===1", "the first comment")
    n = notes()[0]
    check(stop[0] and abs(n["t"] - stop[1]) < .02 and n["card"] == card(n["t"]) and n["text"] == "Too fast here" and n["cut"] == 1 and "drawing" not in n, f"typing pauses the video and the comment holds its time and clip ({n['t']} s, {n['card']})")

    # 2. draw: pen, arrow, box, words; undo
    seek(t2); T.click("#draw")
    check(T.js("return document.body.classList.contains('drawing')&&!document.getElementById('v').controls"), "Draw on this frame turns the picture into paper")
    T.drag([(.2 + .004 * i, .3 + .05 * ((i % 10) / 10)) for i in range(60)])
    T.click("[data-tool=arrow]"); T.click("[data-color='#ffd60a']"); T.drag([(.8, .8), (.7, .7), (.55, .55)])
    T.click("[data-tool=box]"); T.drag([(.1, .6), (.3, .7), (.4, .75)])
    T.click("[data-tool=text]"); T.drag([(.15, .12)]); time.sleep(.15); T.type("make this bigger"); T.key("Enter", 13)
    T.click("[data-tool=pen]"); T.drag([(.9, .1), (.95, .2)]); T.click("#undo")
    T.shot("draw.png"); drawn = T.js(INK)
    T.click("#draw"); T.click("#note"); T.type("See the marks"); T.key("Enter", 13, 4)
    T.wait("document.querySelectorAll('#list li').length===2", "the comment with a drawing")
    n = notes()[1]; m = n.get("marks", [])
    check([x["k"] for x in m] == ["pen", "arrow", "box", "text"] and m[1]["c"] == "#ffd60a" and m[3]["s"] == "make this bigger", "the pen, arrow, box and typed words are saved, and Undo took one back")
    check(all(abs(a - b) < .01 for a, b in zip(m[1]["p"], [.8, .8, .55, .55])) and len(m[0]["p"]) < 80, "marks sit where they were drawn, with few points")
    check(abs(n["t"] - t2) < .02 and n["card"] == card(t2), "the drawing belongs to the frame it was drawn on")
    png = blobs.get(n.get("drawing", {}).get("id"), b"")
    check(png[:4] == b"\x89PNG" and struct.unpack(">II", png[16:24]) == (1080, 1920), "the drawing is saved as a see-through picture the size of the cut")
    open(os.path.join(PICS, "marks.png"), "wb").write(png); json.dump(n, open(os.path.join(PICS, "comment.json"), "w"))

    # 3. come back to it
    seek(t3); check(T.js(INK) == 0, "the drawing is not on other frames")
    T.click("#list li.c:nth-child(2) .t"); T.wait("!document.getElementById('v').seeking", "the jump"); time.sleep(.2)
    check(abs(T.js("return document.getElementById('v').currentTime") - n["t"]) < .01 and abs(T.js(INK) - drawn) < drawn * .02, "clicking its time goes back to the frame and shows the drawing")
    T.js("await document.getElementById('v').play()"); time.sleep(.5); check(T.js(INK) == 0, "the drawing goes away when the video plays")
    T.js("document.getElementById('v').pause()")

    # 4. paste images, with no words; remove one; enlarge
    seek(t3); paste = "const c=document.createElement('canvas');c.width=60;c.height=90;c.getContext('2d').fillRect(0,0,60,90);const b=await new Promise(r=>c.toBlob(r,'image/png'));const d=new DataTransfer();d.items.add(new File([b],'ref.png',{type:'image/png'}));document.activeElement.dispatchEvent(new ClipboardEvent('paste',{clipboardData:d,bubbles:true,cancelable:true}))"
    T.click("#note"); T.js(paste); T.wait("document.querySelectorAll('#pics .pic').length===1", "the pasted image")
    T.js(paste); T.wait("document.querySelectorAll('#pics .pic').length===2", "the second image"); T.click("#pics .pic:nth-child(2) .x")
    T.shot("paste.png"); T.click("#add"); T.wait("document.querySelectorAll('#list li').length===3", "the comment with an image")
    n = notes()[2]
    check(len(n.get("imgs", [])) == 1 and n["text"] == "" and abs(n["t"] - t3) < .02 and len(T.js("return gone")) == 1, "a pasted image is saved with its time, even with no words, and a removed one is deleted")
    T.click("#list li.c:nth-child(3) .pic button"); check(T.js("return document.getElementById('big').open"), "clicking the image opens it larger"); T.click("#big button")

    # 5. failures keep the comment
    seek(t1); T.js("failSave=true"); T.click("#note"); T.type("Keep me"); T.click("#add"); time.sleep(.3)
    check(T.js("return document.getElementById('note').value") == "Keep me" and "Could not save" in T.js("return document.getElementById('hint').textContent"), "a save that fails keeps the words and says so")
    T.js("failSave=false;failUpload=true"); T.click("#note"); T.js(paste); time.sleep(.3)
    check("did not upload" in T.js("return document.getElementById('hint').textContent") and not T.js("return document.getElementById('add').disabled"), "an image that fails says so, and the comment can still be added")
    T.click("#draw"); T.drag([(.2, .2), (.5, .5)]); T.click("#add"); time.sleep(.3)
    check(T.js(INK) > 0 and len(notes()) == 3, "a drawing that fails to upload stays on the picture")
    T.js("failUpload=false")

    # 6. a new cut lands while the comment is being written
    T.js("store['meta/cut']={...store['meta/cut'],version:2,title:'Test cut 2',video:'/_blob/two'};fire()"); time.sleep(.2)
    check(T.js("return document.getElementById('v').src").endswith("one") and "new cut is ready" in T.js("return document.getElementById('status').textContent"), "a new cut waits until the comment is finished")
    T.click("#add"); T.wait("document.getElementById('v').src.endsWith('two')", "the new cut to open")
    n = notes()[3]
    check(n["cut"] == 1 and n["text"] == "Keep me" and len(n["marks"]) == 1, "the comment belongs to the cut it was written on, and then the new cut opens")
    T.js("const k=Object.keys(store).find(k=>store[k].text==='See the marks');store[k]={...store[k],done:true,reply:'Done in cut 2: made it bigger.'};fire()")
    check(T.js("return document.querySelectorAll('#list li.old').length") == 4 and "Done in cut 2" in T.js("return document.getElementById('list').textContent") and T.js("return document.getElementById('count').textContent") == "0 comments on this cut", "older comments stay, marked with their cut, with Claude's answer under them")
    T.wait("document.getElementById('v').readyState>=2", "the new video"); T.shot("list.png")

    # 7. delete, discard, small screen
    k = len(T.js("return gone")); T.click("#list li.c:nth-child(1) .del"); T.wait("document.querySelectorAll('#list li').length===3", "the delete")
    check(len(T.js("return gone")) == k + 1, "deleting a comment also deletes its drawing")
    T.click("#note"); T.type("never mind"); T.click("#drop"); check(T.js("return document.getElementById('note').value===''&&document.getElementById('drop').hidden") and len(notes()) == 3, "Discard empties the comment without saving")
    T.cmd("Emulation.setDeviceMetricsOverride", width=390, height=844, deviceScaleFactor=2, mobile=True); time.sleep(.3)
    check(T.js("return document.documentElement.scrollWidth<=390"), "it fits a phone"); T.shot("phone.png")
    check(not T.errors, "no errors on the page " + "; ".join(T.errors)[:300])
finally:
    chrome.terminate(); srv.shutdown()
print("PASS" if not bad else f"{bad} FAILED")
sys.exit(bool(bad))
