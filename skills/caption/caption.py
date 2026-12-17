"""/caption: burn script-true captions into a 9:16 ad, inside the safe zone, never over faces or the focal point.

Steps (each a subcommand; the work folder holds every intermediate file):
  prep   <video> <work> [--end S]  audio, word timings (faster-whisper), shot cuts, contact sheets per shot
  time   <work>                     reads <work>/splits.txt, matches it to the voice, writes caps.json
  render <work> [--style outline]   reads <work>/positions.json, writes guide.mp4 (safe zone on) and
                                    captioned.mp4 (safe zone off), plus check sheets chk*.jpg; --style outline draws
                                    large cream text with a dark outline instead of the white boxes;
                                    --karaoke (outline only) lights up each word while it is sung
tx.json, the word timings [[word, start, end, probability], ...], can come from a closer source than prep's: for a song,
time each word against the isolated voice and write the file yourself before `time`.
splits.txt: one script sentence per line, captions split by " / ", lines inside a caption by " | ".
  "[Caption] hook words" is a hook's one static caption; a hook with "Caption: none" shows its own spoken line the same way.
positions.json: {"<shot index>": y_centre, ..., "cap<k>": y_centre for each static hook caption k}; x is always centred.
  A value {"y": Y, "full_width": true} lets that caption use the safe zone's full width over the right strip (only when Adi placed it there).
  {"y": Y, "size": S} draws it at S px, for a label that does not fit its spot at the style's size.
  {"y": Y, "then": [[T, Y2]]} moves a hook's label to Y2 at T seconds, for a hook with no height that is clean in every shot.
Run with this folder's .venv python. faster-whisper and OpenCV clash in one process, so each step imports only what it needs.
"""
import argparse, json, os, re, subprocess, sys, difflib

MAX_WORDS_LINE = 7      # a line holds up to 7 words; only then does the caption wrap (Adi, B420 2026-12-08)
MAX_WORDS = 11          # per caption
MAX_LINES = 2
MAX_LINE_PX = 880       # text width of one line: a box up to 932 px fits the safe zone above y 958 (below it, 836 px; render checks)
SNAP = 0.4              # a caption change this close to a shot cut moves onto the cut
FONT_PATH, FONT_INDEX, FONT_SIZE = '/System/Library/Fonts/Helvetica.ttc', 1, 62   # Helvetica Bold
LINE_H, PAD_X, PAD_Y, RADIUS = 66, 26, 16, 22
RED = (225, 0, 0, 255)                          # highlighted hook words
# box: Adi's Premiere preset, black text on white shapes (B420, 2026-12-08), the default.
# outline: for a brief that asks for it, large cream text with a dark outline and no box (B429, 2026-12-15).
STYLES = {'box': dict(FONT_SIZE=62, LINE_H=66, PAD_X=26, PAD_Y=16),
          'outline': dict(FONT_SIZE=70, LINE_H=80, PAD_X=10, PAD_Y=10)}
STYLE = 'box'
CREAM, DARK, STROKE = (255, 243, 214, 255), (25, 18, 10, 255), 6
GOLD = (255, 196, 0, 255)                       # the word being sung (--karaoke)
POP = 0.05                                      # how much bigger it gets; less where the line has no room
WORD_GAP = 0                                    # extra px between words; --karaoke uses 12, less where the line would not fit
SCENE = 0.25            # ffmpeg scene-change threshold for shot cuts
HERE = os.path.dirname(os.path.abspath(__file__))
SAFEZONE = os.path.join(HERE, 'safezone.png')


NUMS = {'one': '1', 'two': '2', 'three': '3', 'four': '4', 'five': '5', 'six': '6', 'seven': '7', 'eight': '8',
        'nine': '9', 'ten': '10', 'eleven': '11', 'twelve': '12'}


def set_style(name):
    global STYLE
    STYLE = name; globals().update(STYLES[name])


def norm(s):
    s = re.sub(r"[^a-z0-9']", "", s.lower())
    return NUMS.get(s, s)                       # the voice says "six", the script writes "6"


EMOJI = re.compile('([\U0001F300-\U0001FAFF\u2600-\u27BF]\uFE0F?)')      # a hook label can end in one (B434, 2026-12-16: 😡)
EMOJI_FONT = '/System/Library/Fonts/Apple Color Emoji.ttc'


def run_len(s, font):
    """Width of a text with emojis in it, each drawn as a square a little larger than the capitals."""
    return font.getlength(EMOJI.sub('', s)) + round(FONT_SIZE * 1.08) * len(EMOJI.findall(s))


def emoji_png(ch):
    from PIL import Image, ImageDraw, ImageFont
    im = Image.new('RGBA', (320, 320), (0, 0, 0, 0))           # twice its size: on a tight canvas the top was cut flat
    ImageDraw.Draw(im).text((80, 80), ch[0], font=ImageFont.truetype(EMOJI_FONT, 160), embedded_color=True)
    im = im.crop(im.getbbox()); side = round(FONT_SIZE * 1.08); k = side / max(im.size)
    im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
    out = Image.new('RGBA', (side, side), (0, 0, 0, 0)); out.paste(im, ((side - im.width) // 2, (side - im.height) // 2)); return out


def set_size(size=None):
    """One caption's own text size (positions.json {"y": Y, "size": S}); None goes back to the style's."""
    global FONT_SIZE, LINE_H
    st = STYLES[STYLE]; FONT_SIZE = size or st['FONT_SIZE']; LINE_H = round(st['LINE_H'] * FONT_SIZE / st['FONT_SIZE'])


def text_w(s, font=None):
    from PIL import ImageFont
    font = font or ImageFont.truetype(FONT_PATH, FONT_SIZE, index=FONT_INDEX)
    s = s.replace('*', '')
    if EMOJI.search(s):
        return round(run_len(s, font))
    b = font.getbbox(s); return b[2] - b[0] + WORD_GAP * s.count(' ')


def wrap(words, max_px=MAX_LINE_PX, lines=None):
    """One line when it fits (up to MAX_WORDS_LINE words and max_px). Otherwise two lines split as evenly as the
    words allow, the top line the longer, and never one word alone on a line. lines=2 forces two."""
    fits = lambda ws: len(ws) <= MAX_WORDS_LINE and text_w(' '.join(ws)) <= max_px
    if lines == 1:
        return [' '.join(words)] if fits(words) else None
    if fits(words) and lines != 2:
        return [' '.join(words)]
    best = None
    for i in range(1, len(words)):
        a, b = words[:i], words[i:]
        if not (fits(a) and fits(b)) or (len(words) > 2 and min(len(a), len(b)) < 2):
            continue
        wa, wb = text_w(' '.join(a)), text_w(' '.join(b))
        score = abs(wa - wb) + (0 if wa >= wb else 120)
        if best is None or score < best[0]:
            best = (score, [' '.join(a), ' '.join(b)])
    return best and best[1]


def parse_splits(text):
    """splits.txt: one script sentence per line, captions split by ' / '; a '|' inside a caption forces the line break.
    A line '[Static caption] spoken text ...' is a hook: the brief's one caption, shown for all of that spoken text
    (hook and bridge) at one fixed spot. Lines are wrapped at render time, to the width the safe zone allows where the
    caption sits. Returns [{'s', 'words', 'lines' (forced or None), 'match', 'static'}]."""
    caps = []
    for si, line in enumerate(l for l in text.strip().split('\n') if l.strip()):
        static = line.startswith('[')
        if static:
            cap, spoken = line[1:].split(']', 1)
            pieces = [cap]
        else:
            pieces = line.split(' / ')
        for c in pieces:
            forced = [l.strip() for l in c.split('|')] if '|' in c else None
            words = c.replace('|', ' ').split()
            if not static:
                if len(words) > MAX_WORDS or (forced and len(forced) > MAX_LINES):
                    raise ValueError(f'caption too long ({len(words)} words): {c!r}')
                if forced and any(len(l.split()) > MAX_WORDS_LINE for l in forced):
                    raise ValueError(f'line over {MAX_WORDS_LINE} words: {c!r}')
            caps.append({'s': si, 'words': words, 'lines': forced, 'static': static,
                         'match': spoken.split() if static else words})
    return caps


def time_captions(caps, words, end=None, cuts=()):
    """words: [(word, start, end, prob)]. Each caption shows from its first spoken word to the next caption's first word.
    A start within SNAP seconds of a shot cut moves onto the cut, so text and picture change on the same frame."""
    tw = [norm(w[0]) for w in words]
    sw, own = [], []
    for k, c in enumerate(caps):
        for w in c.get('match', c['words']):
            sw.append(norm(w)); own.append(k)
    st, en, heard = {}, {}, {}
    for a, b, n in difflib.SequenceMatcher(None, sw, tw, autojunk=False).get_matching_blocks():
        for t in range(n):
            k = own[a + t]; st.setdefault(k, words[b + t][1]); en[k] = words[b + t][2]
            heard[a + t] = [words[b + t][1], words[b + t][2]]
    missing = [k for k in range(len(caps)) if k not in st]
    if missing:
        raise ValueError('no spoken match for captions: ' + ', '.join(' '.join(caps[k]['words']) for k in missing))
    for k in range(1, len(caps)):
        near = [c for c in cuts if abs(c - st[k]) <= SNAP and c > st[k - 1] + 0.2]
        if not near and (caps[k].get('static') or caps[k - 1].get('static')):
            near = [c for c in cuts if en[k - 1] <= c <= st[k]]    # a hook's label starts with its picture, even when the voice comes later
        if near:
            st[k] = min(near, key=lambda c: abs(c - st[k]))
    if st[0] <= SNAP:
        st[0] = 0.0                                            # a video that opens on its caption has it from the first frame
    for k, c in enumerate(caps):
        nxt = st[k + 1] if k + 1 < len(caps) else en[k] + 0.5
        t1 = nxt if end is None else min(nxt, end)
        c['show'] = [round(st[k], 3), round(t1, 3)]
        c['sung'] = sung_words(c, [heard.get(i) for i in range(len(own)) if own[i] == k])
    return caps


def sung_words(c, heard):
    """[start, end] of every word the caption shows, for --karaoke. A word the voice timing missed shares the gap between
    its neighbours. A hook headline whose words are not what is sung gets None: nothing lights up."""
    shown, said = [norm(w) for w in c['words']], [norm(w) for w in c.get('match', c['words'])]
    at = next((i for i in range(len(said) - len(shown) + 1) if said[i:i + len(shown)] == shown), None)
    if at is None:
        return None
    w = [h and list(h) for h in heard[at:at + len(shown)]]
    if not any(w):
        return None
    for i in range(len(w)):
        if w[i] is None:
            j = next((j for j in range(i, len(w)) if w[j]), None)
            a = w[i - 1][1] if i else w[j][0] - 0.25 * j
            b = w[j][0] if j is not None else a + 0.25 * (len(w) - i)
            step = max(0, b - a) / ((j if j is not None else len(w)) - i)
            w[i] = [a, a + step]
    return [[round(a, 3), round(b, 3)] for a, b in w]


def cmd_prep(a):
    os.makedirs(a.work, exist_ok=True)
    src = os.path.join(a.work, 'src.mp4')
    trim = ['-t', str(a.end)] if a.end else []
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', a.video] + trim + ['-c', 'copy', src], check=True)
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', src, '-vn', '-ac', '1', '-ar', '16000',
                    os.path.join(a.work, 'audio.wav')], check=True)
    r = subprocess.run(['ffmpeg', '-hide_banner', '-i', src, '-vf', f"select='gt(scene,{SCENE})',showinfo", '-f', 'null', '-'],
                       capture_output=True, text=True)
    dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', src],
                               capture_output=True, text=True).stdout)
    cuts = [0.0] + [float(x) for x in re.findall(r'pts_time:([0-9.]+)', r.stderr)] + [dur]
    json.dump({'cuts': cuts, 'end': dur}, open(os.path.join(a.work, 'shots.json'), 'w'))
    subprocess.run([sys.executable, __file__, '_transcribe', a.work], check=True)
    subprocess.run([sys.executable, __file__, '_sheets', a.work], check=True)
    print(f'{len(cuts) - 1} shots; sheets in {a.work}/sheet*.jpg; transcript in {a.work}/tx.json')


def cmd_transcribe(a):
    from faster_whisper import WhisperModel
    m = WhisperModel('small.en', device='cpu', compute_type='int8')
    segs, _ = m.transcribe(os.path.join(a.work, 'audio.wav'), word_timestamps=True, language='en', beam_size=5)
    words = [(w.word.strip(), round(w.start, 2), round(w.end, 2), round(w.probability, 2)) for s in segs for w in s.words]
    json.dump(words, open(os.path.join(a.work, 'tx.json'), 'w'))
    print(' '.join(w[0] for w in words))


def overlay_safezone(f, sz):
    import numpy as np
    al = sz[..., 3:4] / 255.0
    return (f * (1 - al) + sz[..., :3] * al).astype(np.uint8)


def cmd_sheets(a):
    import cv2, numpy as np
    sh = json.load(open(os.path.join(a.work, 'shots.json'))); cuts = sh['cuts']
    sz = cv2.imread(SAFEZONE, cv2.IMREAD_UNCHANGED)
    cap = cv2.VideoCapture(os.path.join(a.work, 'src.mp4')); rows = []
    for i in range(len(cuts) - 1):
        s, e = cuts[i], cuts[i + 1]; row = []
        for t in [s + 0.15, (s + e) / 2, max(s + 0.15, e - 0.15)]:
            cap.set(cv2.CAP_PROP_POS_MSEC, t * 1000); ok, f = cap.read()
            if not ok: f = np.zeros((1920, 1080, 3), np.uint8)
            f = overlay_safezone(f.astype(float), sz)
            for y in range(300, 1600, 100):
                cv2.line(f, (0, y), (1080, y), (0, 255, 255), 2)
                cv2.putText(f, str(y), (10, y - 8), cv2.FONT_HERSHEY_SIMPLEX, 1.4, (0, 255, 255), 3)
            cv2.putText(f, f'S{i} {t:.1f}s', (380, 250), cv2.FONT_HERSHEY_SIMPLEX, 2.2, (255, 255, 255), 6)
            row.append(cv2.resize(f, (324, 576)))
        rows.append(np.hstack(row))
    for g in range(0, len(rows), 3):
        cv2.imwrite(os.path.join(a.work, f'sheet{g // 3}.jpg'), np.vstack(rows[g:g + 3]), [cv2.IMWRITE_JPEG_QUALITY, 80])


def cmd_time(a):
    caps = parse_splits(open(os.path.join(a.work, 'splits.txt')).read())
    words = json.load(open(os.path.join(a.work, 'tx.json')))
    sh = json.load(open(os.path.join(a.work, 'shots.json')))
    caps = [c for c in time_captions(caps, words, sh['end'], sh['cuts'][1:-1]) if c['show'][0] < sh['end']]
    json.dump(caps, open(os.path.join(a.work, 'caps.json'), 'w'), indent=1)
    for k, c in enumerate(caps):
        print(k, c['show'], ('[static] ' if c['static'] else '') + ' '.join(c['words']))


def caption_png(lines, path):
    """Each line gets its own white shape sized to that line; the shapes join and every corner, outer and inner
    (where a shorter line meets a longer one), is rounded by RADIUS, like Adi's reference."""
    import numpy as np, cv2
    from PIL import Image, ImageDraw, ImageFont
    font = ImageFont.truetype(FONT_PATH, FONT_SIZE, index=FONT_INDEX)
    ws = [text_w(l, font) + 2 * PAD_X for l in lines]
    bw, bh = max(ws), len(lines) * LINE_H + 2 * PAD_Y
    if STYLE == 'outline':                          # no background: cream letters inside a dark outline
        im = Image.new('RGBA', (bw, bh), (0, 0, 0, 0)); t = ImageDraw.Draw(im)
        for i, l in enumerate(lines):
            plain = l.replace('*', ''); lw = text_w(plain, font)
            x0, y = (bw - lw) / 2 - font.getbbox(plain)[0], PAD_Y + i * LINE_H + LINE_H / 2
            done = ''
            for j, part in enumerate(l.split('*')):
                for piece in re.findall(r'\S+\s*|\s+', part) if WORD_GAP else [part]:
                    if piece:
                        t.text((x0 + font.getlength(done) + WORD_GAP * done.count(' '), y), piece, font=font, fill=RED if j % 2 else CREAM,
                               anchor='lm', stroke_width=STROKE, stroke_fill=DARK)
                    done += piece
        im.save(path); return bw, bh
    pad = RADIUS + 2
    m = np.zeros((bh + 2 * pad, bw + 2 * pad), np.uint8)
    for i, w in enumerate(ws):
        x0 = pad + (bw - w) // 2
        y0 = pad + i * LINE_H                      # every line keeps PAD_Y above and below its own text,
        y1 = pad + (i + 1) * LINE_H + 2 * PAD_Y    # so a longer line never sits tight under the seam
        m[y0:y1, x0:x0 + w] = 255
    k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * RADIUS + 1, 2 * RADIUS + 1))
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, k)   # rounds the inner corners
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, k)    # rounds the outer corners
    m = cv2.resize(cv2.resize(m, None, fx=4, fy=4, interpolation=cv2.INTER_CUBIC), None, fx=.25, fy=.25,
                   interpolation=cv2.INTER_AREA)  # soften the edge
    m = cv2.GaussianBlur(m, (3, 3), 0)[pad:pad + bh, pad:pad + bw]
    im = Image.new('RGBA', (bw, bh), (255, 255, 255, 0)); im.putalpha(Image.fromarray(m))
    t = ImageDraw.Draw(im)
    for i, l in enumerate(lines):                   # text between *stars* is red (Adi, B420-4 2026-12-08)
        plain = l.replace('*', ''); lw = text_w(plain, font)
        x0, y = (bw - lw) / 2 - font.getbbox(plain)[0], PAD_Y + i * LINE_H + LINE_H / 2
        done = ''
        for j, part in enumerate(l.split('*')):
            for piece in EMOJI.split(part):
                if EMOJI.fullmatch(piece):
                    e = emoji_png(piece); im.alpha_composite(e, (round(x0 + run_len(done, font)), round(y - e.height / 2)))
                elif piece:
                    t.text((x0 + run_len(done, font), y), piece, font=font, fill=RED if j % 2 else (0, 0, 0, 255), anchor='lm')
                done += piece
    im.save(path); return bw, bh


def lit_frames(sung, f_end, fps):
    """[first, last] frame each word is lit: from the frame it starts on until the next word starts, or a little past its
    own end when the singer pauses."""
    on = [int(a * fps + 1e-6) for a, _ in sung]
    out = []
    for i, (a, b) in enumerate(sung):
        stop = round((b + 0.15) * fps)
        if i + 1 < len(sung):
            stop = on[i + 1] if sung[i + 1][0] - b < 0.5 else min(stop, on[i + 1])
        out.append([on[i], max(on[i], min(stop, f_end + 1) - 1)])
    return out


def word_look(n, first, last, pop=POP):
    """(how gold 0 to 1, size) of a word at frame n: gold at once, with a small pop that settles, then back within 2."""
    if n < first or n > last + 2:
        return 0.0, 1.0
    if n > last:
        k = [0.35, 0.1][n - last - 1]
        return k, 1 + pop * k
    k = n - first
    return 1.0, 1 + pop * ([0.5, 1.1, 1.4, 1.2][k] if k < 4 else 1)


class Karaoke:
    """Draws one caption piece, frame by frame, with the sung word lit. Outline style only."""
    def __init__(self, lines, sung, f_end, fps):
        from PIL import ImageFont
        self.font = ImageFont.truetype(FONT_PATH, FONT_SIZE, index=FONT_INDEX)
        self.big = ImageFont.truetype(FONT_PATH, FONT_SIZE * 3, index=FONT_INDEX)
        self.w = max(text_w(l, self.font) for l in lines) + 2 * PAD_X; self.h = len(lines) * LINE_H + 2 * PAD_Y
        self.pad, self.words, self.cache = 24, [], {}
        gap, self.pop = WORD_GAP, POP if WORD_GAP >= 8 else POP * .4
        red = False
        for i, l in enumerate(lines):
            plain = l.replace('*', ''); x0 = (self.w - text_w(plain, self.font)) / 2 - self.font.getbbox(plain)[0]
            done = ''
            for raw in l.split(' '):
                red_here = red or raw.startswith('*'); red = red ^ (raw.count('*') % 2 == 1)
                t = raw.replace('*', ''); a = x0 + self.font.getlength(done) + gap * done.count(' '); done += t + ' '
                self.words.append((t, a + self.font.getlength(t) / 2, PAD_Y + i * LINE_H + LINE_H / 2, RED if red_here else CREAM))
        if len(sung) != len(self.words):
            raise ValueError(f'{len(sung)} timings for {len(self.words)} words: {lines}')
        self.lit = lit_frames(sung, f_end, fps)

    def sprite(self, i, gold, size):
        from PIL import Image, ImageDraw
        key = (i, round(gold, 2), round(size, 3))
        if key not in self.cache:
            t, _, _, col = self.words[i]
            W, H = int(self.big.getlength(t)) + 90, LINE_H * 3 + 90
            im = Image.new('RGBA', (W, H), DARK[:3] + (0,))
            fill = tuple(round(a + (b - a) * gold) for a, b in zip(col, GOLD))
            ImageDraw.Draw(im).text((W / 2, H / 2), t, font=self.big, fill=fill, anchor='mm', stroke_width=STROKE * 3, stroke_fill=DARK)
            self.cache[key] = im.resize((round(W * size / 3), round(H * size / 3)), Image.LANCZOS)
        return self.cache[key]

    def frame(self, n):
        """RGBA picture of the caption at frame n, `pad` px larger on every side than its box."""
        from PIL import Image
        looks = tuple(word_look(n, *f, self.pop) for f in self.lit)
        if looks not in self.cache:
            im = Image.new('RGBA', (self.w + 2 * self.pad, self.h + 2 * self.pad), (0, 0, 0, 0))
            for i in sorted(range(len(looks)), key=lambda i: looks[i]):          # the lit word goes on top
                _, cx, cy, _ = self.words[i]; sp = self.sprite(i, *looks[i])
                im.alpha_composite(sp, (max(0, round(cx + self.pad - sp.width / 2)), max(0, round(cy + self.pad - sp.height / 2))))
            self.cache[looks] = im
        return self.cache[looks]


def segments(caps, cuts):
    """Split each caption at shot cuts so it moves with the shot. Returns [(caption index, t0, t1, shot)]."""
    shot = lambda t: max(i for i in range(len(cuts) - 1) if cuts[i] <= t + 1e-6)
    out = []
    for k, c in enumerate(caps):
        t0, t1 = c['show']
        b = [t0] + [x for x in cuts if t0 < x < t1] + [t1]
        out += [(k, x, y, shot(x)) for x, y in zip(b, b[1:]) if y - x >= 0.05]
    return out


def merge_static(segs, caps):
    """A static hook caption is one piece for its whole length, never re-drawn at a cut (a re-draw can blink)."""
    out = []
    for k, t0, t1, sh in segs:
        if out and caps[k]['static'] and out[-1][0] == k:
            out[-1] = (k, out[-1][1], t1, out[-1][3])
        else:
            out.append((k, t0, t1, sh))
    return out


def frame_spans(segs, fps):
    """Times to inclusive frame ranges. A piece ends one frame before the next starts: no gap, no overlap
    (Adi, B420-2 2026-12-08: seconds-based ranges left a frame with no caption at some cuts)."""
    return [(k, round(t0 * fps), round(t1 * fps) - 1, sh) for k, t0, t1, sh in segs]


def label_moves(spans, caps, pos, fps):
    """Cuts a hook's label at each "then" of its position. Returns [(k, f0, f1, shot, position)]."""
    out = []
    for k, f0, f1, s in spans:
        v = pos.get(f'cap{k}') if caps[k]['static'] else None
        for t, y in (v.get('then', []) if isinstance(v, dict) else []):
            f = round(t * fps)
            if not f0 < f <= f1:
                raise ValueError(f'cap{k} moves at {t} s, outside its own time')
            out.append((k, f0, f - 1, s, v)); f0, v = f, {**v, 'y': y}
        out.append((k, f0, f1, s, v))
    return out


def safe_half_widths(safe, cx=540):
    """Per row, the largest half-width around cx that stays inside the safe zone (0 where cx itself is unsafe)."""
    import numpy as np
    H, W = safe.shape; out = np.zeros(H, int)
    for y in range(H):
        row = safe[y]
        if not row[cx]: continue
        l = cx - 1
        while l >= 0 and row[l]: l -= 1
        r = cx + 1
        while r < W and row[r]: r += 1
        out[y] = min(cx - l - 1, r - cx - 1)
    return out


def layout(c, yc, half):
    """Lines for caption c centred at height yc: forced lines, else one line if it fits, else two."""
    for n in ([len(c['lines'])] if c['lines'] else [1, 2]):
        bh = n * LINE_H + 2 * PAD_Y; y0 = int(yc - bh / 2)
        if y0 < 0 or y0 + bh > len(half): continue
        if c['lines']:                                         # forced lines: each needs room only where it sits itself
            room = [2 * int(half[y0 + i * LINE_H:y0 + (i + 1) * LINE_H + 2 * PAD_Y].min()) - 2 * PAD_X for i in range(n)]
            if all(text_w(l) <= m for l, m in zip(c['lines'], room)):
                return c['lines']
            continue
        max_px = min(2 * int(half[y0:y0 + bh].min()) - 2 * PAD_X, MAX_LINE_PX if not c['static'] else 10 ** 6)
        lines = wrap(c['words'], max_px, lines=n)
        if lines and all(text_w(l) <= max_px for l in lines):
            return lines
    return None


def cmd_render(a):
    import numpy as np
    from PIL import Image
    CX = 540                                                   # captions are always centred (Adi, B420 2026-12-08)
    set_style(a.style)
    global WORD_GAP
    caps = json.load(open(os.path.join(a.work, 'caps.json')))
    sh = json.load(open(os.path.join(a.work, 'shots.json')))
    pos = json.load(open(os.path.join(a.work, 'positions.json')))
    safe = np.array(Image.open(SAFEZONE))[..., 3] == 0
    half = safe_half_widths(safe, CX)
    # full_width: Adi placed this caption himself over the right strip (the platform buttons); only the outer edges count
    wide = safe.copy(); xs = np.where(safe.any(0))[0]; wide[:, xs[0]:xs[-1] + 1] |= safe.any(1)[:, None]
    half_wide = safe_half_widths(wide, CX)
    fps = eval(subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=r_frame_rate',
                               '-of', 'csv=p=0', os.path.join(a.work, 'src.mp4')], capture_output=True, text=True).stdout.strip())
    segs, bad, sing, order = [], [], {}, []
    if a.karaoke and STYLE != 'outline':
        sys.exit('--karaoke needs --style outline')
    if STYLE == 'outline' and any(EMOJI.search(w) for c in caps for w in c['words']):
        sys.exit('emojis are drawn in the box style only')
    pdir = os.path.join(a.work, 'png'); os.makedirs(pdir, exist_ok=True)
    for n, (k, f0, f1, s, v) in enumerate(label_moves(frame_spans(merge_static(segments(caps, sh['cuts']), caps), fps), caps, pos, fps)):
        c = caps[k]; t0, t1 = f0 / fps, (f1 + 1) / fps
        key = f'cap{k}' if c['static'] else str(s)             # a hook keeps one spot for its whole length
        if key not in pos:
            sys.exit(f"positions.json has no '{key}' ({'static caption' if c['static'] else 'shot'} for '{' '.join(c['words'])}')")
        v = pos[key] if v is None else v; full = isinstance(v, dict) and v.get('full_width'); yc = v['y'] if isinstance(v, dict) else v
        ok_zone = wide if full else safe
        zone = half_wide if full else half
        set_size(v.get('size') if isinstance(v, dict) else None)
        WORD_GAP = 0; lines = layout(c, yc, zone)
        for gap in (12, 8, 4) if a.karaoke and lines else ():  # room for the word that grows, where the line allows it
            WORD_GAP = gap; wider = layout(c, yc, zone)
            if wider and len(wider) == len(lines):
                lines = wider; break
        else:
            WORD_GAP = 0
        if not lines:
            bad.append(f"caption {k} '{' '.join(c['words'])}' does not fit centred at y={yc} (shot {s})"); continue
        p = os.path.join(pdir, f'c{n:03d}.png'); bw, bh = caption_png(lines, p)
        x, y = int(CX - bw / 2), int(yc - bh / 2)
        ink = np.array(Image.open(p))[..., 3] > 0
        if x < 0 or y < 0 or ok_zone[y:y + bh, x:x + bw].shape != ink.shape or not ok_zone[y:y + bh, x:x + bw][ink].all():
            bad.append(f"caption {k} '{' '.join(lines)}' in shot {s} at ({x},{y},{bw}x{bh})"); continue
        segs.append((p, x, y, t0, t1, f0, f1))
        if a.karaoke and c.get('sung'):
            sing[n] = Karaoke(lines, c['sung'], f1, fps)
        order.append(n)
    if bad:
        sys.exit('cannot place:\n' + '\n'.join(bad))
    json.dump(segs, open(os.path.join(a.work, 'segs.json'), 'w'))
    src = os.path.join(a.work, 'src.mp4')
    if a.karaoke:
        karaoke_video(a.work, src, segs, [sing.get(n) for n in order], fps)
    for out, guide in [] if a.karaoke else [('guide.mp4', True), ('captioned.mp4', False)]:
        inp = ['-i', src] + sum([['-i', p] for p, *_ in segs], []) + (['-i', SAFEZONE] if guide else [])
        f, last = [], '0:v'
        for i, (p, x, y, t0, t1, f0, f1) in enumerate(segs):
            f.append(f"[{last}][{i + 1}:v]overlay={x}:{y}:enable='between(n,{f0},{f1})'[v{i}]"); last = f'v{i}'
        if guide:
            f.append(f'[{last}][{len(segs) + 1}:v]overlay=0:0[g]'); last = 'g'
        subprocess.run(['ffmpeg', '-loglevel', 'error', '-y'] + inp + ['-filter_complex', ';'.join(f), '-map', f'[{last}]',
                        '-map', '0:a?', '-c:v', 'libx264', '-crf', '18', '-preset', 'fast', '-c:a', 'aac', '-b:a', '192k',
                        os.path.join(a.work, out)], check=True)
    subprocess.run([sys.executable, __file__, '_check', a.work], check=True)
    print(f'{len(segs)} caption pieces, all centred inside the safe zone. {a.work}/captioned.mp4, guide.mp4, chk*.jpg')


def karaoke_video(work, src, segs, sing, fps):
    """Feeds ffmpeg one see-through caption picture per frame and writes captioned.mp4 and guide.mp4 together."""
    import numpy as np
    from PIL import Image
    count = lambda f: int(subprocess.run(['ffprobe', '-v', 'error', '-count_packets', '-select_streams', 'v:0', '-show_entries', 'stream=nb_read_packets',
                                          '-of', 'csv=p=0', f], capture_output=True, text=True).stdout.strip().strip(','))
    total = count(src)
    enc = ['-map', '0:a?', '-c:v', 'libx264', '-crf', '18', '-preset', 'fast', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '320k', '-movflags', '+faststart']
    p = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-y', '-i', src, '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', '1080x1920', '-r', str(fps), '-i', '-',
                          '-i', SAFEZONE, '-filter_complex', # both count whole frames: times in decimals land a hair early and pair a frame with the caption before it
                          f'[0:v]settb=1/{fps},setpts=N[v];[1:v]settb=1/{fps},setpts=N[c];[v][c]overlay=0:0,split[a][b];[b][2:v]overlay=0:0[g]',
                          '-map', '[a]'] + enc + [os.path.join(work, 'captioned.mp4'), '-map', '[g]'] + enc + [os.path.join(work, 'guide.mp4')], stdin=subprocess.PIPE)
    still = {}; at = 0; empty = bytes(1080 * 1920 * 4); last = None
    for n in range(total):
        while at < len(segs) and n > segs[at][6]:
            at += 1
        if at == len(segs) or n < segs[at][5]:
            p.stdin.write(empty); continue
        png, x, y = segs[at][:3]; k = sing[at]
        if k:
            im = k.frame(n); x -= k.pad; y -= k.pad
        else:
            im = still.setdefault(at, Image.open(png).convert('RGBA'))
        if last is None or last[0] is not im or last[1] != (x, y):
            f = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0)); f.paste(im, (x, y)); last = (im, (x, y), f.tobytes())
        p.stdin.write(last[2])
    p.stdin.close()
    if p.wait():
        sys.exit('ffmpeg could not write the karaoke captions')
    if count(os.path.join(work, 'captioned.mp4')) != total:
        sys.exit(f"the captioned video has {count(os.path.join(work, 'captioned.mp4'))} frames, the source {total}")


def cmd_check(a):
    import cv2, numpy as np
    segs = json.load(open(os.path.join(a.work, 'segs.json')))
    cap = cv2.VideoCapture(os.path.join(a.work, 'guide.mp4')); th = []
    for i, (p, x, y, t0, t1, *_) in enumerate(segs):
        cap.set(cv2.CAP_PROP_POS_MSEC, (t0 + t1) / 2 * 1000); ok, f = cap.read()
        cv2.putText(f, f'{i} {t0:.1f}', (30, 1700), cv2.FONT_HERSHEY_SIMPLEX, 3, (0, 255, 255), 8)
        th.append(cv2.resize(f, (216, 384)))
    while len(th) % 15: th.append(np.zeros_like(th[0]))
    for g in range(0, len(th), 15):
        cv2.imwrite(os.path.join(a.work, f'chk{g // 15}.jpg'),
                    np.vstack([np.hstack(th[g + r * 5:g + r * 5 + 5]) for r in range(3)]), [cv2.IMWRITE_JPEG_QUALITY, 82])


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); sp = ap.add_subparsers(dest='cmd', required=True)
    p = sp.add_parser('prep'); p.add_argument('video'); p.add_argument('work'); p.add_argument('--end', type=float)
    for name in ['time', '_transcribe', '_sheets', '_check']:
        sp.add_parser(name).add_argument('work')
    p = sp.add_parser('render'); p.add_argument('work'); p.add_argument('--style', choices=list(STYLES), default='box')
    p.add_argument('--karaoke', action='store_true')
    a = ap.parse_args()
    {'prep': cmd_prep, 'time': cmd_time, 'render': cmd_render, '_transcribe': cmd_transcribe,
     '_sheets': cmd_sheets, '_check': cmd_check}[a.cmd](a)
