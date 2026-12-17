#!/usr/bin/env python3
"""The gate between making a still or clip and the editor seeing it. Part of /batch-gen.

It keeps checks.json in the batch's folder: what was made, the editor's note it answers, and what the
checker saw. The review page link is printed only when everything new has passed. The same file runs as
the skill's hook (see the top of SKILL.md), which refuses a generation nobody started, and an upload or
a card write for a clip or still that hasn't passed.

  python3 gate.py open    <batch folder> [--board <page id> --url <page link>]
  python3 gate.py sound   <batch folder> --said "the editor's yes"     every recording in times.json is approved; or --none "why"
  python3 gate.py budget  <batch folder> --credits 210 --for "scene 9, 12 clips" --said "the editor's yes"
  python3 gate.py budget  <batch folder> --back 14 --why "the job failed and wasn't billed"
  python3 gate.py look    <batch folder> --say "she never smiles" [--on still|video]     a note that holds for the whole batch
  python3 gate.py match   <batch folder> --name "the AquaOne" --file picture.png --what "shape, parts, colours" [--real]
                          [--said "the editor's words"]   or a clip: --file clip.mp4 [--at 2.5]   or: --none "why"
  python3 gate.py start   <batch folder> --kind ref|still|video --cards 9_1,9_2 --method "Seedance, start and end frame" --credits 28
                          [--n requests] [--scene 9] [--note "9_1=the editor's note, word for word"] [--change "9_1=what is different now"]
  python3 gate.py add     <batch folder> --card 9_1 --file clip.mp4 --job <job id> --line "the script line"
                          [--ask "a yes or no question"] [--sung] [--ref picture.png]
  python3 gate.py work    <batch folder>                 prints the message for each fresh checker
  python3 gate.py link    <batch folder>                 the page link, or what still blocks it
  python3 gate.py hold    <batch folder> --card 9_1 --why "..."
  python3 gate.py accept  <batch folder> --card 9_1 --said "the editor's words"    the editor takes it as it is
  python3 gate.py since   <batch folder>                 what to read from the page on "check"
  python3 gate.py checked <batch folder>                 that read is done
  python3 gate.py scene-yes <batch folder> --said "the editor's words" --credits 210     the yes to the first scene and to the price of the rest
  look and match take --drop <number> when the editor takes one back.

For the checker only:
  python3 gate.py sheets  <batch folder> <item> [--face x,y,w,h] [--box x,y,w,h]
  python3 gate.py verdict <batch folder> <item> pass|fail --story "what happens, in order" --answer "yes: ..." [--answer ...]
                          [--frame "1.4 s"] [--why "..."] [--small "..."]
"""
import argparse
import contextlib
import csv
import datetime
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
CHAT_LIMIT = 400_000
ARMED_FOR = 60          # seconds between the hook seeing a gate.py command and that command reading it
TICKET_FOR = 3 * 3600   # a start covers its generations for three hours
VIDEO = (".mp4", ".mov", ".webm", ".m4v")
PY = "python" if sys.platform.startswith("win") else "python3"


class Stop(Exception):
    """A refusal, in words for the chat."""


def home():
    return Path(os.environ.get("BATCH_GEN_HOME") or Path.home() / ".claude" / "batch-gen")


def now():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.000Z")


def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for part in iter(lambda: f.read(1 << 20), b""):
            h.update(part)
    return h.hexdigest()


def read_json(path, default):
    try:
        return json.loads(Path(path).read_text(encoding="utf-8"))
    except FileNotFoundError:
        return default


def write_json(path, data):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(f"{path.name}.{os.getpid()}.tmp")
    tmp.write_text(json.dumps(data, indent=1, ensure_ascii=False), encoding="utf-8")
    os.replace(tmp, path)


@contextlib.contextmanager
def locked(path):
    """Several checkers write at once, so each change holds a lock file."""
    lock = Path(str(path) + ".lock")
    lock.parent.mkdir(parents=True, exist_ok=True)
    for _ in range(200):
        try:
            os.close(os.open(lock, os.O_CREAT | os.O_EXCL))
            break
        except FileExistsError:
            with contextlib.suppress(FileNotFoundError):
                if time.time() - lock.stat().st_mtime > 30:
                    lock.unlink()
            time.sleep(0.05)
    else:
        raise Stop(f"{lock} is stuck. Delete it and run this again.")
    try:
        yield
    finally:
        with contextlib.suppress(FileNotFoundError):
            lock.unlink()


def ledger_path(batch):
    return Path(batch).expanduser().resolve() / "checks.json"


@contextlib.contextmanager
def ledger(batch):
    p = ledger_path(batch)
    if not p.parent.is_dir():
        raise Stop(f"There is no folder {p.parent}.")
    with locked(p):
        if not p.exists():
            raise Stop(f'This batch has no checks.json yet. Run: {PY} gate.py open "{p.parent}"')
        d = read_json(p, {})
        yield d
        write_json(p, d)


def session():
    return os.environ.get("CLAUDE_CODE_SESSION_ID") or "any"


def newest(d, card, kind):
    """The items of the card's latest round of this kind: one per picture or clip it made."""
    mine = [i for i in d["items"] if i["card"] == card and i["kind"] == kind]
    top = max((i["round"] for i in mine), default=0)
    return [i for i in mine if i["round"] == top]


def result(item):
    return (item.get("verdict") or {}).get("result")


def same(a, b):
    squash = lambda t: re.sub(r"[^a-z0-9]+", "", (t or "").lower())
    return squash(a) == squash(b)


def history(d, card, kind):
    """What was tried on this card and why each try didn't hold, oldest first."""
    out = []
    for n in sorted({i["round"] for i in d["items"] if i["card"] == card and i["kind"] == kind}):
        items = [i for i in d["items"] if i["card"] == card and i["kind"] == kind and i["round"] == n]
        back = next((i["sent_back"] for i in items if i.get("sent_back")), None)
        why = f'the editor sent it back: "{back}"' if back else items[-1]["verdict"]["why"] if all(result(i) == "fail" for i in items) else None
        if why:
            how = items[0]["method"] + (f', {items[0]["change"]}' if items[0].get("change") else "")
            out.append(f"try {n} ({how}): {why}")
    return out


def logged(batch):
    """Every credit in the batch's log.csv."""
    total = 0.0
    try:
        with open(Path(batch).expanduser() / "log.csv", encoding="utf-8-sig", newline="") as f:
            for row in csv.DictReader(f):
                with contextlib.suppress(ValueError, TypeError):
                    total += float(row.get("credits") or 0)
    except FileNotFoundError:
        pass
    return total


def used(d, batch):
    """Credits used of the yes the editor gave: what the starts said, or what the log says when that is more."""
    b = d["budget"]
    return max(b["started"], logged(batch) - b["log_before"])


def new_budget(d, batch, credits, what, said):
    if credits <= 0:
        raise Stop("--credits is the most the editor said yes to, re-makes included.")
    if d.get("budget"):
        d.setdefault("budgets", []).append({**d["budget"], "used": used(d, batch)})
    d["budget"] = {"credits": credits, "for": what, "said": said, "at": now(), "started": 0.0, "log_before": logged(batch)}


def give_back(d, t, batch):
    """Requests an earlier start covered and nobody made cost nothing."""
    if t and t.get("left") and t.get("credits") and t["batch"] == str(Path(batch).expanduser().resolve()) and d.get("budget") and t.get("budget") == d["budget"]["at"]:
        d["budget"]["started"] = max(0.0, d["budget"]["started"] - t["credits"] * t["left"] / t["n"])


def money(x):
    return f"{x:.2f}".rstrip("0").rstrip(".")


def for_kind(x, kind):
    return x.get("on") in (None, "video" if kind == "video" else "still")


def questions(d, i):
    """Everything the checker answers for this item: its own questions, then the batch's looks and what has to match."""
    thing = "clip" if i["kind"] == "video" else "still"
    q = list(i["own"])
    q += [f'The editor\'s rule for the whole batch: "{r["say"]}". Does this {thing} keep to it? (Also yes when nothing in it has to do with that.)'
          for r in d.get("looks") or [] if for_kind(r, i["kind"])]
    q += [f'"{m["name"]}": when it is in this {thing}, does it look like its match pictures, in {m["what"]}? In your answer give two numbers: its height against its width here, and in the match picture with the nearest angle. (Also yes when it isn\'t in it: say so.' +
          (" Where the editor's note asks for something else, the note wins.)" if i["note"] else ")")
          for m in d.get("match") or []]
    return q


def state_line(batch, line, drop=False):
    """A look lives in state.md too, so a new chat follows it."""
    p = Path(batch).expanduser() / "state.md"
    if not p.exists():
        p.write_text((HERE / "state_template.md").read_text(encoding="utf-8").replace("<batch>", p.resolve().parent.name), encoding="utf-8")
    text = p.read_text(encoding="utf-8")
    if drop:
        text = text.replace(line + "\n", "")
    elif line not in text:
        head = re.search(r"^## Settled looks.*\n", text, re.M)
        text = text[:head.end()] + line + "\n" + text[head.end():] if head else text.rstrip("\n") + "\n\n## Settled looks\n" + line + "\n"
    p.write_text(text, encoding="utf-8")


# ---------- commands for the chat ----------

def cmd_open(a):
    p = ledger_path(a.batch)
    if not p.parent.is_dir():
        raise Stop(f"There is no folder {p.parent}.")
    if a.board and not (a.url or "").startswith("https://"):
        raise Stop("--board needs --url too, the page's link.")
    with locked(p):
        d = read_json(p, {"items": [], "making": {}, "held": {}, "scene": None, "last_check": None})
        if a.board:
            d["board"], d["url"] = a.board, a.url or d.get("url")
        write_json(p, d)
    if a.board:
        b = home() / "boards.json"
        with locked(b):
            boards = read_json(b, {})
            # A page answers to its long id and to the short one at the end of its link.
            for name in {a.board, (a.url or a.board).split("#")[0].split("?")[0].rstrip("/").split("/")[-1]}:
                boards[name] = str(p.parent)
            write_json(b, boards)
    print(f"Open: {p}" + (f", page {a.board}" if a.board else ". No page yet."))


def recordings(batch):
    """The sound the script's lines were timed in: {ad: its file's fingerprint} (lines.py)."""
    return {ad: t["sha"] for ad, t in read_json(Path(batch).expanduser() / "times.json", {}).items()}


def sound_problem(d, batch):
    """Why nothing may be made before the voiceover or song is settled, or None."""
    if "sound" not in d and (d["items"] or d["making"]):
        return None  # this batch was under way before sound came first (2026-12-17)
    yes, now_ = d.get("sound"), recordings(batch)
    if yes and (yes.get("none") or (now_ and all(yes["files"].get(ad) == sha_ for ad, sha_ in now_.items()))):
        return None
    if yes:
        new = ", ".join(ad for ad, sha_ in now_.items() if yes["files"].get(ad) != sha_) or "all of it (times.json is gone)"
        return (f"The sound changed after the editor approved it: {new}. Put it on the Sound page, and after their yes: "
                f'{PY} gate.py sound "<batch folder>" --said "<their words>"')
    return ("The sound comes first: no picture is made before the editor approved the voiceover or song and its lines have their times (plan.md, \"The sound\"). "
            f'After their yes: {PY} gate.py sound "<batch folder>" --said "<their words>". If this ad has no words at all: --none "why".')


def cmd_sound(a):
    files = recordings(a.batch)
    if not a.none and not files:
        raise Stop(f'The lines have no times yet. Run {PY} lines.py time "<batch folder>" --ad <name> --sound <file> for each recording first.')
    if not a.none and not a.said:
        raise Stop("--said is the editor's own yes to the sound.")
    with ledger(a.batch) as d:
        d["sound"] = {"none": a.none, "at": now()} if a.none else {"said": a.said, "files": files, "at": now()}
    print("No sound in this ad." if a.none else f"The sound is approved: {', '.join(files)}. Pictures can be made now.")


def cmd_start(a):
    cards = [c.strip() for c in a.cards.split(",") if c.strip()]
    notes = {}
    for n in a.note or []:
        card, eq, text = n.partition("=")
        if not eq or card.strip() not in cards or not text.strip():
            raise Stop(f'--note wants "card=the editor\'s note", with a card from --cards. Got: {n}')
        notes[card.strip()] = text.strip()
    if not (Path(a.batch).expanduser() / "reuse.json").exists():
        raise Stop("Nothing is made before the past is read: reuse.json is missing from the batch's folder. "
                   "Run line_match.py on the script first (plan.md, \"The past\").")
    changes = {}
    for c in a.change or []:
        card, eq, text = c.partition("=")
        if not eq or card.strip() not in cards or not text.strip():
            raise Stop(f'--change wants "card=what is different this time", with a card from --cards. Got: {c}')
        changes[card.strip()] = text.strip()
    t = home() / "tickets.json"
    with ledger(a.batch) as d, locked(t):
        tickets = read_json(t, {})
        silent = sound_problem(d, a.batch)
        if silent:
            raise Stop(silent)
        if a.kind != "ref" and not d.get("match") and not d.get("match_none"):
            raise Stop("Nothing says yet what has to look right. Add the real picture of every product this batch shows, and anything else the editor "
                       f'named: {PY} gate.py match "<batch folder>" --name "..." --file <picture> --what "shape, parts, colours" --real. '
                       'If the batch shows no product at all: --none "why".')
        if a.kind == "video":
            if not a.scene:
                raise Stop("A video start needs --scene: the block of the script these clips belong to.")
            first = d.get("scene")
            if first and not first.get("yes") and not same(first["name"], a.scene):
                raise Stop(f"Scene {first['name']} is the first one, and the editor hasn't said yes to it. No other scene's "
                           f'clips are made before that. When they say yes: {PY} gate.py scene-yes "<batch folder>" --said "<their words>" --credits <what they said yes to>')
        again = [c for c in cards if c not in notes and c not in changes and newest(d, c, a.kind) and all(result(i) == "fail" for i in newest(d, c, a.kind))]
        if again:
            raise Stop("These failed. Read why, decide what to do about it, and say what is different this time with --change \"card=...\":\n" +
                       "\n".join(f"  {c}: " + "; ".join(history(d, c, a.kind)) for c in again))
        if not d.get("budget"):
            raise Stop("The editor hasn't said yes to any credits yet. Tell them what this round makes, about what it costs and the most it may cost with "
                       f're-makes, and after their yes: {PY} gate.py budget "<batch folder>" --credits <the most> --for "<what>" --said "<their words>"')
        give_back(d, tickets.pop(session(), None), a.batch)
        so_far = used(d, a.batch)
        if so_far + a.credits > d["budget"]["credits"] + 1e-6:
            raise Stop(f'The editor said yes to {money(d["budget"]["credits"])} credits for {d["budget"]["for"]}. {money(so_far)} are used and this needs '
                       f"{money(a.credits)}. Stop here: gate.py hold what isn't right yet, show the editor the best try in chat with what is wrong, and ask "
                       "whether to take it as it is (gate.py accept) or how many more credits it may use (gate.py budget).")
        d["budget"]["started"] += a.credits
        if a.kind == "video" and not d.get("scene"):
            d["scene"] = {"name": a.scene, "yes": None}
        for c in cards:
            if c in notes:
                for i in newest(d, c, a.kind):
                    if result(i) == "pass":
                        i["sent_back"] = notes[c]
            d["making"][c] = {"kind": a.kind, "method": a.method, "note": notes.get(c), "change": changes.get(c), "scene": a.scene,
                              "round": max([i["round"] for i in d["items"] if i["card"] == c and i["kind"] == a.kind], default=0) + 1}
            d["held"].pop(c, None)
        scene = d.get("scene")
        n = a.n or len(cards)
        tickets[session()] = {"left": n, "n": n, "credits": a.credits, "budget": d["budget"]["at"], "kind": a.kind,
                              "batch": str(Path(a.batch).expanduser().resolve()), "at": time.time()}
        write_json(t, tickets)
        left, looks, match = d["budget"]["credits"] - used(d, a.batch), d.get("looks") or [], d.get("match") or []
    print(f"Go: {n} {a.kind} request{'s' if n != 1 else ''} for {', '.join(cards)}, made with {a.method}. {money(left)} credits are left after this.")
    rules = [r["say"] for r in looks if for_kind(r, a.kind)]
    if rules:
        print("The editor's rules for the whole batch go into every prompt: " + "; ".join(f'"{r}"' for r in rules))
    for m in match:
        print(f'When "{m["name"]}" is in the shot, work from: ' + ", ".join(p["file"] for p in m["pictures"]))
    if a.kind == "video" and scene and not scene.get("yes"):
        print(f"This is the first scene ({scene['name']}). Stop after it and ask the editor for one yes: to its look, and to the price of the rest.")


def cmd_add(a):
    f = Path(a.file).expanduser().resolve()
    if not f.is_file():
        raise Stop(f"There is no file {f}.")
    refs = [str(Path(r).expanduser().resolve()) for r in a.ref or []]
    gone = [r for r in refs if not Path(r).is_file()]
    if gone:
        raise Stop("There is no reference picture at " + ", ".join(gone))
    with ledger(a.batch) as d:
        m = d["making"].get(a.card)
        if not m:
            raise Stop(f"Card {a.card} was never started. Run gate.py start for it first.")
        if (m["kind"] == "video") != (f.suffix.lower() in VIDEO):
            raise Stop(f"Card {a.card} was started as a {m['kind']}, and {f.name} isn't one.")
        asks = []
        if m["note"]:
            asks.append(f'The editor\'s note was: "{m["note"]}". Is that fixed, or done, in this {"clip, from its first frame to its last" if m["kind"] == "video" else "still"}?')
        asks.append(f'The script line is: "{a.line}". Does the picture fit it: it shows what the line says, or it shows someone saying or singing it, in the right mood?')
        if a.sung:
            asks.append("Is every word you can hear said by a mouth that is moving at that moment?")
        asks += a.ask or []
        again = next((i for i in d["items"] if i["card"] == a.card and i["job"] == a.job and i["round"] == m["round"]), None)
        item = {"id": again["id"] if again else f"{a.card}.{m['kind']}.{sum(i['card'] == a.card and i['kind'] == m['kind'] for i in d['items']) + 1}",
                "card": a.card, "kind": m["kind"], "round": m["round"], "method": m["method"], "note": m["note"], "change": m.get("change"), "scene": m["scene"],
                "file": str(f), "sha": sha(f), "job": a.job, "line": a.line, "own": asks, "sung": bool(a.sung), "refs": refs,
                "added": now(), "sheets": None, "verdict": None}
        item["asks"] = questions(d, item)
        if again:
            d["items"][d["items"].index(again)] = item
        else:
            d["items"].append(item)
    print(f"Waiting for the checker: {item['id']}")


def waiting(d):
    cards = {(i["card"], i["kind"]) for i in d["items"]}
    return [i for c, k in sorted(cards) if c not in d["held"] for i in newest(d, c, k) if not i["verdict"]]


def cmd_work(a):
    with ledger(a.batch) as d:
        todo = waiting(d)
    if not todo:
        print("Nothing is waiting for a checker.")
        return
    groups = []
    for is_video, size in ((True, 3), (False, 10)):
        items = [i for i in todo if (i["kind"] == "video") == is_video]
        groups += [items[k:k + size] for k in range(0, len(items), size)]
    batch = Path(a.batch).expanduser().resolve()
    print(f"{len(todo)} to check. Start {len(groups)} fresh general-purpose helper{'s' if len(groups) != 1 else ''} at once, one per message below. "
          "Send each message exactly as it is and add nothing: no prompt, no history, no opinion of the result.")
    for n, g in enumerate(groups, 1):
        print(f"\n--- message {n} ---")
        print(f'Read "{HERE / "checker.md"}" and do what it says for these items, one at a time.\n'
              f'Batch folder: "{batch}"\nGate script: {PY} "{HERE / "gate.py"}"\nItems: {", ".join(i["id"] for i in g)}')


def cmd_link(a):
    with ledger(a.batch) as d:
        seen = read_json(home() / "armed.json", {})
        mine = seen.get(session()) if session() != "any" else max(seen.values(), key=lambda s: s["at"], default=None)
        if not mine or time.time() - mine["at"] > ARMED_FOR:
            raise Stop("NO LINK. The guard that keeps unchecked clips off the page is off in this chat. It goes off when a chat is "
                       "closed and opened again. Load the batch-gen skill again (Skill tool, or type /batch-gen), then run this again.")
        if not d.get("url"):
            raise Stop(f'NO LINK. The page was never registered. Run: {PY} gate.py open "<batch folder>" --board <page id> --url <page link>')
        blocked = []
        for c, k in sorted({(i["card"], i["kind"]) for i in d["items"]}):
            if c in d["held"]:
                continue
            last = newest(d, c, k)
            if any(not i["verdict"] for i in last):
                blocked.append(f"  {c} ({k}): not checked yet. Run gate.py work.")
            elif not any(result(i) == "pass" for i in last):
                v, past = last[-1]["verdict"], history(d, c, k)
                blocked.append(f"  {c} ({k}): failed at {v['frame']}: {v['why']} " + "".join(f"Also seen: {s} " for s in v.get("small") or []) +
                               ("Before that: " + "; ".join(past[:-1]) + ". " if len(past) > 1 else "") + "Make it again your own way, inside the credits.")
        for c, m in d["making"].items():
            if c not in d["held"] and not any(i["round"] == m["round"] for i in d["items"] if i["card"] == c and i["kind"] == m["kind"]):
                blocked.append(f"  {c} ({m['kind']}): started, but nothing was added for checking. Add it, or hold the card.")
        if blocked:
            raise Stop("NO LINK. These would reach the editor unchecked or broken:\n" + "\n".join(blocked))
        print("Everything new has passed. Review page: " + d["url"])
        for i in (i for c, k in sorted({(i["card"], i["kind"]) for i in d["items"]}) if c not in d["held"] for i in newest(d, c, k)):
            for s in (i["verdict"].get("small") or [])[:1]:  # the biggest one; the rest stay in checks.json
                print(f"Small thing the checker saw, tell the editor and let them decide: {i['card']}: {s}")
        for c, why in d["held"].items():
            print(f"Left off the page, tell the editor: {c}: {why}")
        scene = d.get("scene")
        if scene and not scene.get("yes"):
            print(f"If other scenes still need clips (skip this on a repair), ask the editor one question: scene {scene['name']} is done, is this how the whole ad should look and move, and may the rest be made "
                  "for about <its price>, <the most> with re-makes? No other scene's clips are made before they say yes.")
        if d.get("budget"):
            print(f"{money(used(d, a.batch))} of the {money(d['budget']['credits'])} credits they said yes to are used.")
        state, last = Path(a.batch).expanduser() / "state.md", max((i["added"] for i in d["items"]), default="")
        if not state.exists() or datetime.datetime.fromtimestamp(state.stat().st_mtime, datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S") < last[:19]:
            print("state.md is older than this round. Update it now, so a new chat can carry on.")
        if mine.get("tokens", 0) >= CHAT_LIMIT or mine.get("compacted"):
            why = f"it has already summarised itself {mine['compacted']} time{'s' if mine['compacted'] != 1 else ''}" if mine.get("compacted") else f"it is at {mine['tokens'] // 1000}k tokens"
            print(f'This chat is full ({why}). Update state.md and give the editor this line for a new chat: /batch-gen {Path(a.batch).expanduser().resolve()}')


def cmd_budget(a):
    with ledger(a.batch) as d:
        if a.back is not None:
            if not d.get("budget") or not a.why:
                raise Stop("--back needs --why, and a budget to give it back to.")
            d["budget"]["started"] = max(0.0, d["budget"]["started"] - a.back)
        else:
            if not (a.credits and a.what and a.said):
                raise Stop("A budget needs --credits, --for and --said, the editor's own yes.")
            new_budget(d, a.batch, a.credits, a.what, a.said)
        b, u = d["budget"], used(d, a.batch)
    print(f"{money(b['credits'] - u)} of {money(b['credits'])} credits left for {b['for']}.")


def cmd_look(a):
    with ledger(a.batch) as d:
        looks = d.setdefault("looks", [])
        if a.drop is not None:
            gone = next((r for r in looks if r["n"] == a.drop), None)
            if not gone:
                raise Stop(f"There is no look {a.drop}.")
            looks.remove(gone)
            state_line(a.batch, gone["line"], drop=True)
        elif a.say:
            if not any(same(r["say"], a.say) and r.get("on") == a.on for r in looks):
                line = f'- "{a.say}"' + (f" ({a.on}s only)" if a.on else "") + f" ({now()[:10]})"
                looks.append({"n": max([r["n"] for r in looks], default=0) + 1, "say": a.say, "on": a.on, "line": line})
                state_line(a.batch, line)
        for r in looks:
            print(f'{r["n"]}. "{r["say"]}"' + (f' ({r["on"]}s only)' if r.get("on") else ""))
    print("These go into every prompt from now on, and the checker asks about each one." if looks else "No looks are set.")


def cmd_match(a):
    with ledger(a.batch) as d:
        match = d.setdefault("match", [])
        if a.none:
            if match:
                raise Stop("There already are things that have to match, so --none is wrong.")
            d["match_none"] = a.none
        elif a.drop is not None:
            if not any(m["n"] == a.drop for m in match):
                raise Stop(f"There is no match {a.drop}.")
            d["match"] = match = [m for m in match if m["n"] != a.drop]
        elif a.name or a.file:
            if not (a.name and a.file):
                raise Stop("A match needs --name and --file.")
            src = Path(a.file).expanduser().resolve()
            if not src.is_file():
                raise Stop(f"There is no file {src}.")
            m = next((m for m in match if same(m["name"], a.name)), None)
            if not m and not a.what:
                raise Stop('Say what counts with --what, such as "shape, parts, colours" or "the worried look on her face".')
            if not m:
                m = {"n": max([x["n"] for x in match], default=0) + 1, "name": a.name, "what": a.what, "pictures": []}
                match.append(m)
            m["what"] = a.what or m["what"]
            kept = Path(a.batch).expanduser().resolve() / "references" / "match"
            kept.mkdir(parents=True, exist_ok=True)
            name = re.sub(r"[^a-z0-9]+", "-", a.name.lower()).strip("-") or "match"
            out = kept / f"{name}-{sha(src)[:6]}{'' if a.at is None else f'-{a.at:g}s'}{'.png' if src.suffix.lower() in VIDEO else src.suffix.lower()}"
            if src.suffix.lower() in VIDEO:
                sys.path.insert(0, str(HERE))
                import recheck
                # One moment, or six spread over the clip.
                pick = ["-ss", str(a.at), "-i", str(src)] if a.at is not None else ["-i", str(src), "-vf", f"fps=6/{max(recheck.duration(src), 0.5):.3f},scale=480:-2,tile=3x2"]
                r = subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *pick, "-frames:v", "1", str(out)], capture_output=True, text=True)
                if not out.is_file():
                    raise Stop(f"No frame came out of {src.name}. {r.stderr.strip()[-200:]}")
            elif src != out:
                shutil.copyfile(src, out)
            if not any(p["file"] == str(out) for p in m["pictures"]):
                m["pictures"].append({"file": str(out), "real": bool(a.real), "said": a.said})
        for m in match:
            print(f'{m["n"]}. {m["name"]}, checked for {m["what"]}: ' + ", ".join(("real: " if p["real"] else "approved: ") + p["file"] for p in m["pictures"]))
    print("The checker compares every still and clip that shows one of these." if match else "Nothing has to match a picture in this batch.")


def cmd_hold(a):
    with ledger(a.batch) as d:
        d["held"][a.card] = a.why
    print(f"{a.card} stays off the page until it is started again. Tell the editor: {a.why}")


def cmd_accept(a):
    with ledger(a.batch) as d:
        kinds = [k for k in ("video", "still", "ref") if newest(d, a.card, k)]
        if not kinds:
            raise Stop(f"Nothing was added for {a.card} yet.")
        for i in newest(d, a.card, kinds[0]):
            i["checker"], i["verdict"] = i["verdict"], {"result": "pass", "by": "editor", "said": a.said, "at": now()}
        d["held"].pop(a.card, None)
    print(f"{a.card} is accepted by the editor: \"{a.said}\"")


def cmd_since(a):
    with ledger(a.batch) as d:
        d["reading"] = now()
        last = d.get("last_check")
    if not last:
        print("This page has never been read on a check. Read every card and every line once (db_list on cards and on lines), then run gate.py checked.")
        return
    touched = json.dumps([{"field": "touched_at", "op": ">", "value": last}])
    print("Read only these (db_query, one call each; page on with the cursor until it is empty):")
    print("1. cards: everything the editor touched since the last check, whatever its status:")
    print("   " + touched)
    print("2. cards: approved stills that still have no clip:")
    print("   " + json.dumps([{"field": "status", "op": "==", "value": "approved"}, {"field": "needs_clip", "op": "==", "value": True}]))
    print("3. lines: every line the editor asked another clip for, or took one back (want):")
    print("   " + touched)


def cmd_checked(a):
    with ledger(a.batch) as d:
        if not d.get("reading"):
            raise Stop("Run gate.py since first, then read the cards, then this.")
        # Two minutes of overlap: the page stamps with the browser's clock, this with the computer's.
        t = datetime.datetime.strptime(d.pop("reading"), "%Y-%m-%dT%H:%M:%S.000Z") - datetime.timedelta(minutes=2)
        d["last_check"] = t.strftime("%Y-%m-%dT%H:%M:%S.000Z")
    print(f"Next check reads what changes after {d['last_check']}.")


def cmd_scene_yes(a):
    with ledger(a.batch) as d:
        if not d.get("scene"):
            raise Stop("No scene has been made yet.")
        d["scene"]["yes"] = a.said
        name = d["scene"]["name"]
        new_budget(d, a.batch, a.credits, "the rest of the clips", a.said)
    print(f"Scene {name} is approved. The other scenes can be made, for up to {money(a.credits)} credits.")


# ---------- commands for the checker ----------

def find(d, item):
    i = next((i for i in d["items"] if i["id"] == item), None)
    if not i:
        raise Stop(f"There is no item {item}. The items are: " + ", ".join(i["id"] for i in d["items"]))
    if not Path(i["file"]).is_file() or sha(i["file"]) != i["sha"]:
        raise Stop(f"The file of {item} changed or is gone since it was added. The chat that made it has to add it again.")
    return i


def cmd_sheets(a):
    sys.path.insert(0, str(HERE))
    import recheck
    with ledger(a.batch) as d:
        find(d, a.item)["asks"] = questions(d, find(d, a.item))  # a look or a match added since then counts too
        i, match = dict(find(d, a.item)), d.get("match") or []
    out = Path(a.batch).expanduser().resolve() / "checks" / re.sub(r"[^\w.-]", "_", i["id"])
    print(f"{i['id']}\nFile: {i['file']}")
    made = {"sha": i["sha"], "mouth": None}
    if i["kind"] == "video":
        close = bool(i["note"]) or bool(a.box)
        rep = recheck.video(i["file"], out / ("zoom" if a.box else "whole"), 8.0 if close else 4.0, box=a.box,
                            **(dict(cols=4, per_sheet=12, width=360) if close else {}))
        for s in rep["sheets"]:
            print(f"Sheet to read: {s['sheet']}  ({s['grid']}, left to right then down, {s['from_s']} to {s['to_s']} s, {1 / rep['fps_sampled']:.3f} s apart)")
        print("Jumps: " + (", ".join(f"{j['t']} s" for j in rep["jumps"]) or "none") + ". Freezes: " +
              (", ".join(f"{f['from']}-{f['to']} s" for f in rep["freezes"]) or "none") + ".")
        if rep["audio"] and not rep["quiet_at_end"]:
            print("Sound runs into the last frame: a spoken or sung line may be cut off.")
        if i["sung"]:
            if a.face:
                m = recheck.mouth(i["file"], out, a.face, line=i.get("line") or "")
                recheck.print_mouth(m)
                made["mouth"] = {"ran": m["ran"], "words": m["heard"]}
            else:
                print("This clip is sung or spoken on camera. Find the face of the person singing, then run this again with "
                      "--face x,y,w,h (fractions of the frame, such as 0.2,0.25,0.4,0.25, a little wider than the face) for the mouth sheet.")
        checklist = recheck.CHECKLIST_VIDEO
    else:
        print("Picture to read: " + i["file"])
        if a.box:
            out.mkdir(parents=True, exist_ok=True)
            x, y, w, h = a.box
            zoom = out / f"zoom-{x:g}-{y:g}-{w:g}-{h:g}.png"
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", i["file"], "-vf", recheck.crop_filter(a.box) + "scale=1200:1200:force_original_aspect_ratio=decrease", "-frames:v", "1", str(zoom)], check=True)
            print(f"That part, enlarged: {zoom}")
        checklist = recheck.CHECKLIST_STILL
    for r in i["refs"]:
        print("Compare with this approved reference: " + r)
    for m in match:
        print(f'Match pictures of "{m["name"]}", to open when it is in this {"clip" if i["kind"] == "video" else "still"}: ' +
              ", ".join(("the real thing " if p["real"] else "approved by the editor ") + p["file"] for p in m["pictures"]))
    print("\nAnswer each of these, in this order:")
    for n, q in enumerate(i["asks"], 1):
        print(f"  {n}. {q}")
    print("\nThen look for each of these faults. checker.md, step 7, says which ones fail the clip and which are small:")
    for c in checklist:
        print("  - " + c)
    with ledger(a.batch) as d:
        live = find(d, a.item)
        old = live.get("sheets") or {}
        live["sheets"] = {**made, "mouth": made["mouth"] or (old.get("mouth") if old.get("sha") == made["sha"] else None)}


def cmd_verdict(a):
    with ledger(a.batch) as d:
        i = find(d, a.item)
        if (i.get("sheets") or {}).get("sha") != i["sha"]:
            raise Stop(f"Run gate.py sheets for {a.item} and read every sheet first.")
        if len(a.story.split()) < 12:
            raise Stop("--story says what happens from the first frame to the last, in order, in at least a sentence or two.")
        answers = a.answer or []
        if len(answers) != len(i["asks"]):
            raise Stop(f"{a.item} has {len(i['asks'])} questions, so it needs {len(i['asks'])} --answer, in order. Got {len(answers)}.")
        for n, t in enumerate(answers, 1):
            if not re.match(r"\s*(yes|no)\b", t, re.I):
                raise Stop(f'Answer {n} starts with yes or no, then what you saw and when. "Not sure" is a no.')
        if a.result == "pass":
            no = [n for n, t in enumerate(answers, 1) if re.match(r"\s*no\b", t, re.I)]
            if no:
                raise Stop(f"Answer {no[0]} is a no, so this is a fail.")
            if i["sung"] and not ((i["sheets"].get("mouth") or {}).get("ran")):
                raise Stop("This clip is sung and its mouth sheet was never made, so it can't pass. Run gate.py sheets with --face. "
                           "If this computer has no speech-to-text, say so in your report: SETUP.md, step 2.")
        elif not (a.frame and a.why):
            raise Stop("A fail needs --frame (the moment that proves it) and --why (what is wrong there, in one sentence).")
        i["verdict"] = {"result": a.result, "story": a.story, "answers": answers, "frame": a.frame, "why": a.why, "small": a.small or [], "at": now()}
    print(f"Saved: {a.item} {a.result}.")


# ---------- the hook ----------

def chat_size(transcript):
    """(tokens in the chat now, times it summarised itself), from the chat's own log."""
    tokens = compacted = 0
    try:
        with open(transcript, "rb") as f:
            for line in f:
                if b'"compact_boundary"' in line and b'"subtype"' in line:
                    compacted += 1
                elif b'"usage"' in line and b'"assistant"' in line:
                    with contextlib.suppress(ValueError, AttributeError, TypeError):
                        u = json.loads(line).get("message", {}).get("usage") or {}
                        tokens = sum(u.get(k) or 0 for k in ("input_tokens", "cache_read_input_tokens", "cache_creation_input_tokens")) or tokens
    except (OSError, TypeError):
        pass
    return tokens, compacted


def walk(x):
    yield x
    if isinstance(x, dict):
        for v in x.values():
            yield from walk(v)
    elif isinstance(x, list):
        for v in x:
            yield from walk(v)


def passed(d, card, job):
    hits = [i for i in d["items"] if i["card"] == card and i["job"] == job]
    return bool(hits) and result(hits[-1]) == "pass" and not (Path(hits[-1]["file"]).is_file() and sha(hits[-1]["file"]) != hits[-1]["sha"])


def card_problem(d, path, data):
    """Why this card write would show the editor something unchecked, or None."""
    card = path.split("/")[1]
    if data.get("info") or re.search(r"-prev\d*$", card):  # -prev cards: only on boards from before 2026-12-16
        return None
    for o in data.get("old_videos") or []:  # an earlier clip was checked when it was new; a second new take must pass too
        hits = [i for i in d["items"] if i["card"] == card and i["job"] == o.get("job")]
        if hits and not any(result(i) == "pass" for i in hits):
            return f"{card}: job {str(o.get('job'))[:8]} in old_videos has no pass from the checker."
    for v in (data.get("versions") or [])[:-1]:  # an earlier version too, so a second model's still can't slip in beside the first
        for t in v.get("takes") or [v]:
            hits = [i for i in d["items"] if i["card"] == card and i["job"] == t.get("job")]
            if hits and not any(result(i) == "pass" for i in hits):
                return f"{card}: job {str(t.get('job'))[:8]} in versions has no pass from the checker."
    jobs = []
    video = data.get("video")
    if isinstance(video, dict) and video.get("url"):
        jobs.append(video.get("job"))
    if data.get("status") == "review" and data.get("versions"):
        last = data["versions"][-1]
        jobs += [t.get("job") for t in last.get("takes") or [last] if not (t.get("sound") and not t.get("img"))]  # a song is judged by the editor's ear
    for j in jobs:
        if not j:
            return f"{card}: a picture or clip with no job id. Give it the job id it was added to the gate with."
        if not passed(d, card, j):
            return f"{card}: job {str(j)[:8]} has no pass from the checker."
    if data.get("status") in ("review", "video_ready") and not jobs:
        kind = "video" if data["status"] == "video_ready" else "still"
        if any(result(i) != "pass" for i in newest(d, card, kind)) and not any(result(i) == "pass" for i in newest(d, card, kind)):
            return f"{card}: its newest {kind} has no pass from the checker."
    return None


def hook(event):
    """None to let the tool call through, or the reason to refuse it."""
    tool, given = event.get("tool_name", ""), event.get("tool_input") or {}
    sid = event.get("session_id") or "any"
    if tool in ("Bash", "PowerShell"):
        command = str(given.get("command", ""))
        if "gate.py" not in command:
            return None
        if re.search(r"(gate\.py|\$\{?\w+\}?)[\"']?\s+verdict\b", command) and not event.get("agent_id"):
            return ("Only a checker can save a verdict, never the chat that made the clip. Run gate.py work and send its messages to fresh helpers.")
        tokens, compacted = chat_size(event.get("transcript_path"))
        p = home() / "armed.json"
        with locked(p):
            seen = {k: v for k, v in read_json(p, {}).items() if time.time() - v["at"] < 7 * 86400}
            seen[sid] = {"at": time.time(), "tokens": tokens, "compacted": compacted}
            write_json(p, seen)
        return None
    if re.search(r"__generate_(image|video)(_batch)?$", tool):
        calls = given["requests"] if isinstance(given.get("requests"), list) else [given]
        n = 0
        for c in calls:
            settings = c.get("params") if isinstance(c, dict) and isinstance(c.get("params"), dict) else c if isinstance(c, dict) else {}
            count = settings.get("count", 1)
            n += count if isinstance(count, int) and count > 0 else 1
        p = home() / "tickets.json"
        with locked(p):
            tickets = read_json(p, {})
            key = sid if sid in tickets else "any"
            t = tickets.get(key)
            if not t or time.time() - t["at"] > TICKET_FOR or t["left"] < n:
                left = t["left"] if t and time.time() - t["at"] <= TICKET_FOR else 0
                return (f"This makes {n}, and gate.py start has {left} left. Run gate.py start for these cards first: it checks that the past was "
                        "read, that the first scene has its yes, and that the credits the editor said yes to cover it. Nothing was spent.")
            if "video" in tool.rsplit("__", 1)[1] and t["kind"] != "video":
                return f"gate.py start was run for a {t['kind']}, not for a video. Run it again with --kind video. Nothing was spent."
            t["left"] -= n
            write_json(p, tickets)
        return None
    raw = json.dumps(given, ensure_ascii=False)
    boards = read_json(home() / "boards.json", {})
    board = next((b for b in boards if b in raw), None)
    writes = [x for x in walk(given) if isinstance(x, dict) and str(x.get("path", "")).startswith("cards/")]
    if not board:
        shown = [w["path"] for w in writes for data in [w.get("data") or w.get("value") or {}] if isinstance(data, dict) and data.get("status") in ("review", "video_ready")]
        if shown:
            return f'This page isn\'t registered, so nothing on it can be checked. Run: {PY} gate.py open "<batch folder>" --board <page id> --url <page link>'
        return None
    d = read_json(Path(boards[board]) / "checks.json", None)
    if d is None:
        return f"checks.json is gone from {boards[board]}. Run gate.py open on the batch's folder again."
    good = {i["sha"] for i in d["items"] if result(i) == "pass"}
    for v in walk(given):
        if isinstance(v, str) and v.lower().endswith(VIDEO) and os.path.isabs(v) and Path(v).is_file() and sha(v) not in good:
            return f"{Path(v).name} has no pass from the checker, so it can't go on the page. Add it, check it, then upload that same file."
    problems = [p for w in writes for data in [w.get("data") or w.get("value")] if isinstance(data, dict) for p in [card_problem(d, w["path"], data)] if p]
    if problems:
        return "Not written: the editor would see something unchecked.\n" + "\n".join(problems) + "\nRun gate.py work, send its messages to fresh helpers, and write the card after the pass."
    return None


def cmd_hook(_):
    reason = hook(json.load(sys.stdin))
    if reason:
        raise Stop(reason)


def main(argv=None):
    recheck_box = lambda t: __import__("recheck").parse_box(t)
    sys.path.insert(0, str(HERE))
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)

    def add(name, fn, batch=True):
        p = sub.add_parser(name)
        p.set_defaults(fn=fn)
        if batch:
            p.add_argument("batch")
        return p
    p = add("open", cmd_open); p.add_argument("--board"); p.add_argument("--url")
    p = add("sound", cmd_sound); p.add_argument("--said"); p.add_argument("--none")
    p = add("start", cmd_start)
    p.add_argument("--kind", choices=["ref", "still", "video"], required=True); p.add_argument("--cards", required=True)
    p.add_argument("--method", required=True); p.add_argument("--n", type=int); p.add_argument("--scene")
    p.add_argument("--note", action="append"); p.add_argument("--change", action="append")
    p.add_argument("--credits", type=float, required=True)
    p = add("budget", cmd_budget); p.add_argument("--credits", type=float); p.add_argument("--for", dest="what"); p.add_argument("--said")
    p.add_argument("--back", type=float); p.add_argument("--why")
    p = add("look", cmd_look); p.add_argument("--say"); p.add_argument("--on", choices=["still", "video"]); p.add_argument("--drop", type=int)
    p = add("match", cmd_match)
    for k in ("--name", "--file", "--what", "--said", "--none"):
        p.add_argument(k)
    p.add_argument("--at", type=float); p.add_argument("--real", action="store_true"); p.add_argument("--drop", type=int)
    p = add("add", cmd_add)
    for k in ("--card", "--file", "--job", "--line"):
        p.add_argument(k, required=True)
    p.add_argument("--ask", action="append"); p.add_argument("--sung", action="store_true"); p.add_argument("--ref", action="append")
    add("work", cmd_work); add("link", cmd_link); add("since", cmd_since); add("checked", cmd_checked)
    p = add("hold", cmd_hold); p.add_argument("--card", required=True); p.add_argument("--why", required=True)
    p = add("accept", cmd_accept); p.add_argument("--card", required=True); p.add_argument("--said", required=True)
    p = add("scene-yes", cmd_scene_yes); p.add_argument("--said", required=True); p.add_argument("--credits", type=float, required=True)
    p = add("sheets", cmd_sheets); p.add_argument("item"); p.add_argument("--face", type=recheck_box); p.add_argument("--box", type=recheck_box)
    p = add("verdict", cmd_verdict); p.add_argument("item"); p.add_argument("result", choices=["pass", "fail"])
    p.add_argument("--story", required=True); p.add_argument("--answer", action="append"); p.add_argument("--frame"); p.add_argument("--why"); p.add_argument("--small", action="append")
    add("hook", cmd_hook, batch=False)
    a = ap.parse_args(argv)
    try:
        a.fn(a)
    except Stop as e:
        print(e, file=sys.stderr)
        return 2 if a.cmd == "hook" else 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
