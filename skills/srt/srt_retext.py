"""Rewrite an .srt's caption words without touching its timings.

Usage:
  python3 srt_retext.py extract <file.srt> <texts.json>
      Writes {"1": "caption text", ...} for every caption (line breaks kept as \n).
  python3 srt_retext.py apply <file.srt> <texts.json> [--out <new.srt>]
      Writes a new .srt with the same numbering and timings and the texts from the JSON.
      Default output: "<name> (script).srt" next to the original. The original is never overwritten.
Exit code 1 if the JSON doesn't have exactly one non-empty text per caption, or the output would overwrite the source.
"""
import json, re, sys, pathlib

TIME = re.compile(r"^\d\d:\d\d:\d\d,\d{3} --> \d\d:\d\d:\d\d,\d{3}")


def parse(text):
    text = text.lstrip("\ufeff").replace("\r\n", "\n").strip()
    caps = []
    for block in re.split(r"\n\s*\n", text):
        lines = block.split("\n")
        if len(lines) < 2 or not TIME.match(lines[1]):
            raise ValueError(f"not an srt block: {lines[:2]}")
        caps.append((lines[0].strip(), lines[1].strip(), "\n".join(lines[2:])))
    return caps


def render(caps, texts):
    return "\n\n".join(f"{n}\n{t}\n{texts[n]}" for n, t, _ in caps) + "\n"


def apply(src, texts, out):
    caps = parse(pathlib.Path(src).read_text(encoding="utf-8-sig"))
    ids = [n for n, _, _ in caps]
    if sorted(texts) != sorted(ids):
        missing = [i for i in ids if i not in texts]; extra = [k for k in texts if k not in ids]
        raise ValueError(f"texts don't match captions (missing {missing}, extra {extra})")
    empty = [k for k, v in texts.items() if not str(v).strip()]
    if empty:
        raise ValueError(f"empty text for captions {empty}")
    if pathlib.Path(out).resolve() == pathlib.Path(src).resolve():
        raise ValueError("refusing to overwrite the original .srt")
    pathlib.Path(out).write_text(render(caps, {k: str(v).strip() for k, v in texts.items()}), encoding="utf-8")
    new = parse(pathlib.Path(out).read_text(encoding="utf-8"))
    assert [(n, t) for n, t, _ in new] == [(n, t) for n, t, _ in caps], "timings changed"
    return len(new)


def main(argv):
    if len(argv) < 3 or argv[0] not in ("extract", "apply"):
        print(__doc__); return 1
    src = pathlib.Path(argv[1])
    try:
        if argv[0] == "extract":
            caps = parse(src.read_text(encoding="utf-8-sig"))
            pathlib.Path(argv[2]).write_text(json.dumps({n: x for n, _, x in caps}, ensure_ascii=False, indent=1), encoding="utf-8")
            print(f"OK: {len(caps)} captions -> {argv[2]}"); return 0
        out = argv[argv.index("--out") + 1] if "--out" in argv else str(src.with_name(f"{src.stem} (script).srt"))
        n = apply(src, json.loads(pathlib.Path(argv[2]).read_text(encoding="utf-8")), out)
        print(f"OK: {n} captions, timings unchanged -> {out}"); return 0
    except (ValueError, AssertionError) as e:
        print(f"FAIL: {e}"); return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
