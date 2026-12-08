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


if __name__ == '__main__':
    fns = [v for k, v in dict(globals()).items() if k.startswith('test_')]
    for f in fns: f()
    print(f'{len(fns)} checks passed')
