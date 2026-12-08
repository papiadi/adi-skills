"""Split a prompts .md into parts the Canvas agent can read whole (it reads about 100 KB of an attachment).

Usage: python3 split.py <prompts.md> [--max BYTES]      (default 90000)
Writes <name>_part1.md, <name>_part2.md ... next to the file. Every part repeats the header
(everything before the first reference section or card), then whole sections in order: the
References / Characters / Scenes sections, then one card per "## <id> — <title>" heading.
A card is never cut. Exit code 1 if one section alone can't fit.
"""
import re, sys, pathlib

MAX = 90000
SECTION = re.compile(r"^## (References|Characters|Scenes)\b|^## \S+ — ", re.I)


def units(text):
    """Return (header, [(heading, section_text), ...])."""
    lines = text.split("\n")
    starts = [i for i, l in enumerate(lines) if SECTION.match(l)]
    if not starts:
        return text, []
    header = "\n".join(lines[: starts[0]]).rstrip() + "\n"
    out = []
    # a section runs until the next level-2 heading of any kind; after the first card, every
    # level-2 heading (cards and any other section, e.g. "## Board edits") is its own unit, so nothing is dropped
    level2 = [i for i, l in enumerate(lines) if l.startswith("## ")] + [len(lines)]
    starts = [i for i in level2[:-1] if i >= starts[0]]
    for s in starts:
        e = next(i for i in level2 if i > s)
        out.append((lines[s], "\n".join(lines[s:e]).rstrip() + "\n"))
    return header, out


def card_id(heading):
    m = re.match(r"^## (\S+) — ", heading)
    return m.group(1) if m else heading[3:].split(" (")[0].strip()


def split(text, cap=MAX):
    header, secs = units(text)
    note = lambda k, n, a, b: f"\n> **Part {k} of {n}** · {a} to {b}. Build the parts in order; the header above applies to every part.\n\n"
    room = cap - len((header + note(99, 99, "x" * 12, "x" * 12)).encode())
    groups, cur, size = [], [], 0
    for h, body in secs:
        b = len(body.encode()) + 1
        if b > room:
            raise ValueError(f"{card_id(h)} alone is {b} bytes, more than a part can hold ({room})")
        if cur and size + b > room:
            groups.append(cur); cur, size = [], 0
        cur.append((h, body)); size += b
    if cur:
        groups.append(cur)
    n = len(groups)
    return [header + note(k, n, card_id(g[0][0]), card_id(g[-1][0])) + "\n".join(b for _, b in g)
            for k, g in enumerate(groups, 1)]


def main():
    args = sys.argv[1:]
    cap = MAX
    if "--max" in args:
        i = args.index("--max"); cap = int(args[i + 1]); del args[i:i + 2]
    src = pathlib.Path(args[0])
    try:
        parts = split(src.read_text(), cap)
    except ValueError as e:
        print(f"FAIL: {e}"); sys.exit(1)
    for k, p in enumerate(parts, 1):
        out = src.with_name(f"{src.stem}_part{k}.md")
        out.write_text(p)
        print(f"{out.name}: {len(p.encode()) // 1000} KB")
    print(f"OK: {len(parts)} part(s), each under {cap // 1000} KB")


if __name__ == "__main__":
    main()
