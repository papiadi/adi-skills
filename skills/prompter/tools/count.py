"""Check a prompts .md: every prompt's real character count, the 2,000 cap, and the video-prompt rules.

Usage: python3 count.py <prompts.md>      (exit code 1 if anything fails)
A prompt is a fenced block that follows a line containing "prompt" and "(N chars)".
"""
import re, sys

CAP = 2000
ATTACH = 90000   # the Canvas agent reads about 100 KB of an attachment; bigger files go in parts (split.py)

def too_big(text):
    """Return a note when the file is too big for the Canvas agent to read whole, else None."""
    kb = len(text.encode())
    return f"SPLIT: {kb // 1000} KB, over the {ATTACH // 1000} KB the Canvas agent reads whole. Attach the parts from: python3 split.py <this file>" if kb > ATTACH else None

def prompts(text):
    """Yield (frame heading, label line, stated count or None, prompt text)."""
    frame = ""
    lines = text.split("\n")
    i = 0
    while i < len(lines):
        l = lines[i]
        if l.startswith("## ") or l.startswith("### "):
            frame = l.lstrip("# ").strip()
        if "prompt" in l.lower() and i + 1 < len(lines) and lines[i + 1].startswith("```"):
            m = re.search(r"\((\d[\d,]*) chars\)", l)
            j = i + 2
            body = []
            while j < len(lines) and not lines[j].startswith("```"):
                body.append(lines[j]); j += 1
            yield frame, l, int(m.group(1).replace(",", "")) if m else None, "\n".join(body)
            i = j
        i += 1

def check(text):
    errs, n = [], 0
    for frame, label, stated, body in prompts(text):
        n += 1
        where = f"{frame} · {label.strip('* ')[:40]}"
        if stated is None:
            errs.append(f"{where}: no '(N chars)' count shown")
        elif stated != len(body):
            errs.append(f"{where}: shows {stated} chars, real count is {len(body)}")
        if len(body) > CAP:
            errs.append(f"{where}: {len(body)} chars, over the {CAP} cap")
        if "video prompt" in label.lower():
            start_end = "start frame" in body.lower() and "end frame" in body.lower()
            if "@Image1" not in body and not start_end and "Attach: none" not in body and "description only" not in body.lower():
                errs.append(f"{where}: video prompt never calls the start still @Image1")
            tags = [t for t in re.findall(r"@([a-z0-9][\w-]+)", body) if not re.match(r"Image\d", t, re.I)]
            if tags:
                errs.append(f"{where}: video prompt tags Elements ({', '.join('@'+t for t in tags[:3])}); video nodes can't read them, describe them in words")
            if "SPEED LOCK" not in body:
                errs.append(f"{where}: no SPEED LOCK")
    return n, errs

if __name__ == "__main__":
    text = open(sys.argv[1]).read()
    n, errs = check(text)
    print("\n".join(errs) if errs else f"OK: {n} prompts, all counts true, all at or under {CAP}, video rules met")
    if too_big(text):
        print(too_big(text))
    sys.exit(1 if errs else 0)
