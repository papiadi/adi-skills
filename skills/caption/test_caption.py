"""Proves /caption's rules. Run: .venv/bin/python -m pytest -q test_caption.py  (or plain python: it runs the checks itself).
Properties, not values: every line fits, no caption joins two sentences, timings are ordered, pieces follow shot cuts,
and every caption box drawn at a legal spot sits inside the safe zone."""
import os, json, tempfile
import caption as C

SPLITS = """[New Filter. | The Water Is Making Her Sick.] Every time you put a new filter in your cat's fountain, you tell yourself this time the water is clean.
Nobody told you / that fountain is making her sick."""
WORDS = [(w, i * 0.4, i * 0.4 + 0.3, 0.9) for i, w in enumerate(
    "Every time you put a new filter in your cat's fountain, you tell yourself this time the water is clean. "
    "Nobody told you that fountain is making her sick".split())]


def test_line_limit_enforced():
    for bad in ["one two three four five six seven eight nine ten eleven twelve", "a | b | c"]:
        try:
            C.parse_splits(bad); assert False, bad
        except ValueError:
            pass


def test_lines_fill_before_wrapping_and_never_orphan():
    assert C.wrap("Every time she drinks,".split()) == ["Every time she drinks,"]
    two = C.wrap("and comes right back up to her bowl.".split())
    assert len(two) == 2 and all(len(l.split()) >= 2 for l in two)
    assert C.text_w(two[0]) >= C.text_w(two[1])                    # the top line is the longer
    for l in C.wrap("a little spit, hair and food fall into her water.".split()):
        assert len(l.split()) <= C.MAX_WORDS_LINE and C.text_w(l) <= C.MAX_LINE_PX


def test_hook_is_one_static_caption_over_its_spoken_text():
    caps = C.parse_splits(SPLITS)
    assert caps[0]['static'] and caps[0]['lines'] == ['New Filter.', 'The Water Is Making Her Sick.']
    assert all(c['s'] == 1 for c in caps[1:])                        # a body caption belongs to one sentence
    caps = C.time_captions(caps, WORDS)
    first = {w[0].strip(',.'): w[1] for w in WORDS}
    assert caps[0]['show'] == [first['Every'], first['Nobody']]     # from the hook's first word to the next caption


def test_timings_ordered_and_snap_to_cuts():
    caps = C.time_captions(C.parse_splits(SPLITS), WORDS)
    shows = [c['show'] for c in caps]
    assert all(a < b for a, b in shows)
    assert all(abs(shows[i][1] - shows[i + 1][0]) < 1e-9 for i in range(len(shows) - 1))
    start = caps[2]['show'][0]
    cut = start - C.SNAP / 2                                         # a cut just before a caption starts
    snapped = C.time_captions(C.parse_splits(SPLITS), WORDS, cuts=[cut])
    assert snapped[2]['show'][0] == cut and snapped[1]['show'][1] == cut


def test_unspoken_caption_is_reported():
    try:
        C.time_captions(C.parse_splits("Zebra | quokka"), WORDS); assert False
    except ValueError as e:
        assert 'Zebra' in str(e)


def test_pieces_split_at_cuts():
    caps = [{'show': [1.0, 4.0]}, {'show': [4.0, 5.0]}]
    segs = C.segments(caps, [0, 2.5, 10])
    assert [(k, s) for k, *_, s in segs] == [(0, 0), (0, 1), (1, 1)]
    assert segs[0][2] == 2.5 and segs[1][1] == 2.5


def test_box_inside_safe_zone_at_a_legal_spot():
    import numpy as np
    from PIL import Image
    safe = np.array(Image.open(C.SAFEZONE))[..., 3] == 0
    with tempfile.TemporaryDirectory() as d:
        bw, bh = C.caption_png(['comes back', 'a few days'], os.path.join(d, 'c.png'))
    for xc, yc in [(540, 400), (540, 1455), (265, 385)]:
        x, y = int(xc - bw / 2), int(yc - bh / 2)
        assert safe[y:y + bh, x:x + bw].all()
    x, y = int(540 - bw / 2), int(200 - bh / 2)       # top band is not safe
    assert not safe[y:y + bh, x:x + bw].all()


def test_hook_label_starts_with_its_picture():
    # B434 (2026-12-16): hook 4's voice came 0.6 s after its first frame, so hook 3's label sat on hook 4's picture.
    words = [('one', 0, .3, 1), ('two', .4, .7, 1), ('three', 2.0, 2.3, 1), ('four', 2.4, 2.7, 1), ('five', 4.0, 4.3, 1)]
    caps = C.time_captions(C.parse_splits("[A] one two\n[B] three four\nfive"), words, cuts=[1.2, 3.1])
    assert [c['show'][0] for c in caps] == [0.0, 1.2, 3.1]


def test_emoji_is_drawn_in_colour_and_counted():
    import numpy as np
    from PIL import Image
    assert C.text_w('MARKETING 😡') > C.text_w('MARKETING') + C.FONT_SIZE * .9
    with tempfile.TemporaryDirectory() as d:
        f = os.path.join(d, 'c.png'); bw, bh = C.caption_png(['DO NOT', 'MARKETING 😡'], f)
        a = np.array(Image.open(f)).astype(int)
    col = (a[..., 3] > 200) & (a[..., 0] - a[..., 2] > 80)             # its red face
    ys, xs = np.where(col)
    assert col.sum() > 1000 and xs.max() < bw - C.PAD_X / 2 and ys.min() > C.LINE_H    # inside the box, on its own line


def test_emoji_is_whole():
    # B434 (2026-12-16): the top of the face was cut flat. A whole round face is as wide near its top as near its bottom.
    import numpy as np
    a = np.array(C.emoji_png('😡'))[..., 3] > 128
    w = a.sum(1); rows = np.where(w)[0]; top, bottom = w[rows[0] + 2], w[rows[-1] - 2]
    assert abs(top - bottom) < a.shape[1] * .15 and top < a.shape[1] * .6


def test_label_moves_once_without_a_gap():
    caps = [{'static': True}, {'static': False}]; spans = [(0, 0, 99, 0), (1, 100, 120, 1)]
    out = C.label_moves(spans, caps, {'cap0': {'y': 856, 'then': [[2.0, 435]]}, '1': 1450}, 30)
    assert [(o[1], o[2]) for o in out] == [(0, 59), (60, 99), (100, 120)]      # back to back, nothing lost
    assert out[0][4]['y'] == 856 and out[1][4]['y'] == 435 and out[2][4] is None
    assert C.label_moves(spans, caps, {'cap0': 856, '1': 1450}, 30)[0][1:3] == (0, 99)


def test_own_size_and_back():
    w = C.text_w('CAT FOUNTAIN'); C.set_size(58); small = C.text_w('CAT FOUNTAIN'); C.set_size()
    assert small < w == C.text_w('CAT FOUNTAIN')


def test_caption_never_blinks_at_a_cut():
    # B420-2 (Adi, 2026-12-08): the hook caption vanished for one frame at every cut. Times like 3.0334 s
    # against a frame at 3.0333 s fell in neither piece. Pieces are now whole frames, back to back.
    fps = 30
    cuts = [0, 3.0334, 6.2333, 9.0334, 11.5]
    caps = [{'show': [0.0, 11.5], 'static': True}, {'show': [11.5, 13.0], 'static': False}]
    spans = C.frame_spans(C.merge_static(C.segments(caps, cuts), caps), fps)
    frames = [f for _, f0, f1, _ in spans for f in range(f0, f1 + 1)]
    assert frames == list(range(frames[0], frames[-1] + 1))      # every frame covered exactly once
    assert len([s for s in spans if s[0] == 0]) == 1             # the hook is one piece, never re-drawn


def test_starred_words_are_red_and_take_no_space():
    # B420-4 (Adi, 2026-12-08): "sick" in hook 1 and "pink film" in hooks 2 and 3 are red.
    import numpy as np
    from PIL import Image
    with tempfile.TemporaryDirectory() as d:
        plain = C.caption_png(['That Pink Film Is Bacteria'], os.path.join(d, 'a.png'))
        marked = C.caption_png(['That *Pink Film* Is Bacteria'], os.path.join(d, 'b.png'))
        a = np.array(Image.open(os.path.join(d, 'a.png'))); b = np.array(Image.open(os.path.join(d, 'b.png')))
    assert plain == marked                                         # same box: the stars take no space
    red = lambda im: ((im[..., 0] > 150) & (im[..., 1] < 80) & (im[..., 3] > 200)).sum()
    assert red(a) == 0 and red(b) > 500
    cap = C.parse_splits('[That *Pink Film* Is Bacteria] the pink film is bacteria')[0]
    assert C.wrap(cap['words']) == ['That *Pink Film* Is Bacteria']


def test_hook_without_headline_shows_its_own_line_until_its_bridge_ends():
    # B429 (Adi, 2026-12-15): hook 1A's brief says "Caption: none"; its caption is the hook's own line, static from its
    # first word to the end of its bridge. The bridge says "I'm a country vet" before hook 1B does, and 1B's
    # headline must still start on 1B's own words.
    words = [(w, i * 0.4, i * 0.4 + 0.3, 0.9) for i, w in enumerate(
        "Stop changing the filter I'm a country vet I've seen it "
        "I'm a country vet and I'll tell you true Nobody told you".split())]
    caps = C.time_captions(C.parse_splits(
        "[Stop changing | the filter] Stop changing the filter I'm a country vet I've seen it\n"
        "[Your Cat's Fountain | Is Making Her Sick] I'm a country vet and I'll tell you true\n"
        "Nobody told you"), words)
    second_im = [w[1] for w in words if w[0] == "I'm"][1]
    assert caps[0]['static'] and caps[0]['show'] == [0.0, second_im]   # hook 1A holds until hook 1B starts
    assert caps[1]['static'] and caps[1]['show'][0] == second_im


def test_outline_style_has_no_box_and_cream_text_in_a_dark_outline():
    # B429's brief (2026-12-15): large cream type with a dark outline, easy to read for older eyes.
    import numpy as np
    from PIL import Image
    try:
        C.set_style('outline')
        with tempfile.TemporaryDirectory() as d:
            bw, bh = C.caption_png(['Lie one: if it moves,', "it's clean."], os.path.join(d, 'o.png'))
            im = np.array(Image.open(os.path.join(d, 'o.png')))
        big = C.text_w('Lie one: if it moves,')
    finally:
        C.set_style('box')
    assert big > C.text_w('Lie one: if it moves,')                   # larger than the house style
    assert im[0, 0, 3] == 0 and im[-1, -1, 3] == 0                   # corners clear: no box behind the text
    opaque = im[..., 3] > 200
    white = opaque & (im[..., :3].min(-1) > 250)
    cream = opaque & (im[..., 0] > 240) & (im[..., 2] < 230) & (im[..., 2] > 180)
    dark = opaque & (im[..., :3].max(-1) < 60)
    assert white.sum() == 0 and cream.sum() > 2000 and dark.sum() > 2000
    assert (im[..., 3] > 0).mean() < 0.6                             # mostly see-through


def test_karaoke_knows_when_each_shown_word_is_sung():
    caps = C.time_captions(C.parse_splits(SPLITS), WORDS)
    assert caps[0]['sung'] is None                                   # a headline that is not what is sung never lights up
    for c in caps[1:]:
        assert len(c['sung']) == len(c['words']) and all(a < b for a, b in c['sung'])
        assert all(p[1] <= q[0] + 1e-6 for p, q in zip(c['sung'], c['sung'][1:]))
    own = C.time_captions(C.parse_splits("[Stop changing | the filter] Stop changing the filter I'm a vet"),
                          [(w, i, i + .5, 1) for i, w in enumerate("Stop changing the filter I'm a vet".split())])[0]
    assert own['sung'] == [[0, .5], [1, 1.5], [2, 2.5], [3, 3.5]]    # a hook that shows its own sung line does
    missed = C.time_captions(C.parse_splits("one two three four"), [('one', 0, 1, 1), ('too', 1, 2, 1), ('three', 3, 4, 1), ('four', 4, 5, 1)])[0]
    assert missed['sung'] == [[0, 1], [1, 3], [3, 4], [4, 5]]        # a misheard word gets the gap


def test_karaoke_lights_one_word_at_a_time_and_on_its_own_frame():
    sung = [[0.0, .3], [.3, .9], [2.0, 2.4]]
    lit = C.lit_frames(sung, 89, 30)
    assert [a for a, _ in lit] == [0, 9, 60]
    assert lit[0][1] == 8                                            # until the next word
    assert lit[1][1] < 40                                            # a pause: the word goes out
    assert lit[2][1] <= 89
    for n in range(90):
        assert sum(a <= n <= b for a, b in lit) <= 1


def test_karaoke_video_end_to_end():
    import subprocess, sys
    import numpy as np
    with tempfile.TemporaryDirectory() as d:
        p = lambda n: os.path.join(d, n)
        subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'lavfi', '-i', 'color=0x204060:s=1080x1920:r=30:d=4', '-f', 'lavfi', '-i', 'sine=300:d=4',
                        '-vf', 'settb=1/30000,setpts=N*1000-gt(N\\,0)*10', '-video_track_timescale', '30000',      # times a hair early, like a joined cut
                        '-pix_fmt', 'yuv420p', p('src.mp4')], check=True)
        open(p('splits.txt'), 'w').write("[Pink Film] hey you\nLie one it moves / it is clean")
        json.dump([['hey', .04, .3, 1], ['you', .3, .8, 1], ['Lie', 1, 1.5, 1], ['one', 1.5, 2, 1], ['it', 2, 2.2, 1], ['moves', 2.2, 2.5, 1],
                   ['it', 2.5, 2.8, 1], ['is', 2.8, 3, 1], ['clean', 3, 3.5, 1]], open(p('tx.json'), 'w'))
        json.dump({'cuts': [0, 59 / 30, 4.0], 'end': 4.0}, open(p('shots.json'), 'w'))
        json.dump({'cap0': 1200, '0': 600, '1': 1300}, open(p('positions.json'), 'w'))
        for a in (['time', d], ['render', d, '--style', 'outline', '--karaoke']):
            r = subprocess.run([sys.executable, C.__file__] + a, capture_output=True, text=True); assert r.returncode == 0, r.stderr[-600:]
        raw = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', p('captioned.mp4'), '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
        v = np.frombuffer(raw, np.uint8).reshape(-1, 1920, 1080, 3).astype(int)
    assert len(v) == 120
    gold = lambda n: np.argwhere((v[n][..., 0] > 220) & (v[n][..., 2] < 90) & (v[n][..., 1] > 150))
    cream = lambda n: np.argwhere((v[n][..., 0] > 230) & (v[n][..., 2] > 170))
    assert len(gold(15)) == 0 and len(cream(15)) > 500               # the headline shows, unlit
    assert len(cream(0)) > 500                                       # the hook is there on the very first frame, though it is sung a hair later
    assert abs(cream(58)[:, 0].mean() - 600) < 60 and abs(cream(59)[:, 0].mean() - 1300) < 60      # text and picture change on the same frame (59: one that decimals put a hair early)
    xs = {}
    for name, n in (('Lie', 36), ('one', 54), ('moves', 70), ('it', 80), ('clean', 98)):
        g = gold(n); assert len(g) > 300, name; xs[name] = g[:, 1].mean()
        want = 600 if n < 59 else 1300                               # the caption keeps to each shot's height
        assert abs(g[:, 0].mean() - want) < 60 and abs(cream(n)[:, 0].mean() - want) < 60, name
    assert xs['Lie'] < xs['one'] and xs['it'] < xs['clean']          # left to right
    assert len(gold(29)) == 0 and len(gold(30)) > 100                # lit on the very frame it is sung
    assert len(gold(44)) > 300 and gold(44)[:, 1].mean() < cream(44)[:, 1].mean()      # still "Lie" a frame before "one"
    assert len(gold(119)) == 0                                       # the last word goes out after it is sung


if __name__ == '__main__':
    fns = [v for k, v in dict(globals()).items() if k.startswith('test_')]
    for f in fns: f()
    print(f'{len(fns)} checks passed')
