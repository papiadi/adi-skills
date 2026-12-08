"""Coverage check: brief lines against the frames of a prompts .md.

Usage: python3 coverage.py <brief.md> <prompts.md>     (exit code 1 if anything is flagged)
Frame ids look like h1, h3.1, b6, b12A. In the brief, an id is the first token of a cell or line
("h2. a-roll …", "| b6 |"). In the prompts file, ids come from "## <id> —" headings.
"""
import re, sys
from collections import Counter

ID = r"([hb]\d+(?:\.\d+)?[A-Z]?)"

def brief_ids(text):
    ids = []
    for line in text.split("\n"):
        cells = [c.strip() for c in line.split("|")] if "|" in line else [line.strip()]
        for c in cells:
            c = re.sub(r"^[\s>*#_`-]+", "", c)          # markdown bullets, bold, headings
            m = re.match(ID + r"[*_`]*[.\s:)—·-]", c + " ", re.I)
            if m:
                ids.append(m.group(1).lower()); break
    return ids

def prompt_ids(text):
    return [m.group(1).lower() for m in re.finditer(r"^#{2,3} " + ID + r"\b", text, re.M | re.I)]

def check(brief, prompts):
    b, p = brief_ids(brief), set(prompt_ids(prompts))
    parent = lambda i: re.sub(r"[a-z]$", "", i)           # h1a, h1b → h1 (split shots)
    covered = p | {parent(i) for i in p}
    flags = []
    for i, c in Counter(b).items():
        if c > 1:
            flags.append(f"duplicate id in the brief: {i} appears {c} times; ask which is which, never merge")
    for i in dict.fromkeys(b):
        if i not in covered:
            flags.append(f"brief line with no frame: {i}")
    for i in sorted(x for x in p if x not in set(b) and parent(x) not in set(b)):
        flags.append(f"frame not in the brief: {i}; flag it, don't build it silently")
    return b, p, flags

if __name__ == "__main__":
    b, p, flags = check(open(sys.argv[1]).read(), open(sys.argv[2]).read())
    print("\n".join(flags) if flags else f"OK: {len(set(b))} brief ids, all covered, nothing extra")
    sys.exit(1 if flags else 0)
