"""Build the "Prompts overview, before generation" page for a round of prompts. Part of /batch-gen.

Usage:
  python overview.py <plan.json> <out folder>      writes <out folder>/index.html, with every picture copied or
                                                   downloaded into <out folder>/img/ so the page shows them offline

plan.json:
  {"title": "B419 · Prompts overview, before generation",
   "lede": "One prompt per block ...",                      (optional)
   "cost": "GPT Image 2.6 · 1K · medium · 2 takes each ≈ 42 credits",   (optional)
   "items": [
     {"id": "H1A", "type": "Hook · Failed solution", "tag": "Control room",   (tag optional)
      "script": "the script line", "summary": "what the frame shows, one or two sentences",
      "camera": "the framing", "edit": ["added in the edit", ...], "ask": "a question for the editor",  (optional)
      "ref_img": "path or https url of the imitated ad's frame",   (optional)
      "under": "H1A",              (optional: indents this item under another, e.g. a talking line under its block)
      "elements": [{"name": "B419 · E4 NOSE (cat)", "id": "<element id>", "role": "NOSE, in her pose 1", "thumb": "path or https url, such as the first medias[].url of elements_get"}],
      "prompt": "the exact prompt text, Elements tagged as <<<element id>>>",
      "green": {"from": "where it was made before", "idea": "the old idea, word for word",   (optional: an idea that
                "settled": {"pump": "the settled look in words"}}}]}                            already exists, shown in green)
Nothing is generated and nothing is spent: it only lays out prompts that already exist.
"""
import html, json, pathlib, shutil, sys, urllib.request

UA = "batch-gen/1.0 (+Claude Code)"


def pull(src, folder, name):
    """Copy a local picture or download an https one into folder; returns its path relative to the page, or ''."""
    if not src:
        return ""
    folder.mkdir(parents=True, exist_ok=True)
    ext = pathlib.Path(src.split("?")[0]).suffix.lower() or ".jpg"
    dst = folder / (name + ext)
    try:
        if src.startswith("https://"):
            with urllib.request.urlopen(urllib.request.Request(src, headers={"User-Agent": UA}), timeout=60) as r:
                dst.write_bytes(r.read())
        else:
            shutil.copyfile(src, dst)
    except Exception as e:
        print(f"could not get {src}: {e}", file=sys.stderr)
        return ""
    return f"img/{dst.name}"


def safe(s):
    return "".join(c if c.isalnum() or c in "-_" else "_" for c in s)


CSS = """
:root{--bg:#f1eff5;--sheet:#fcfbfe;--ink:#1f1b29;--muted:#665f75;--line:#dcd7e4;--plum:#7a2e74;--sage:#5d7a52;--mark:#f3dcef;--ask:#9a5b0e;
  --sans:"IBM Plex Sans",system-ui,-apple-system,"Segoe UI",sans-serif;--mono:"IBM Plex Mono",ui-monospace,Menlo,monospace}
@media (prefers-color-scheme: dark){:root:not([data-theme="light"]){--bg:#15121b;--sheet:#1e1a26;--ink:#ece8f3;--muted:#a69fb4;--line:#363044;--plum:#e48fd9;--sage:#9cc08e;--mark:#4a2846;--ask:#e8b366;color-scheme:dark}}
:root[data-theme="dark"]{--bg:#15121b;--sheet:#1e1a26;--ink:#ece8f3;--muted:#a69fb4;--line:#363044;--plum:#e48fd9;--sage:#9cc08e;--mark:#4a2846;--ask:#e8b366;color-scheme:dark}
body{background:var(--bg);color:var(--ink);font:15px/1.5 var(--sans)}
.wrap{max-width:1100px;margin:0 auto;padding-block:24px 56px;padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px))}
h1{font-family:var(--mono);font-size:1.4rem;margin:0;text-wrap:balance}
.lede{color:var(--muted);max-width:68ch;margin:6px 0 18px}
.stats{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 18px;padding:0;list-style:none}
.stats li{font-family:var(--mono);font-size:.8rem;border:1px solid var(--line);border-radius:999px;padding:3px 10px;font-variant-numeric:tabular-nums}
h2{font-family:var(--mono);font-size:.78rem;letter-spacing:.08em;text-transform:uppercase;color:var(--muted);margin:26px 0 10px}
.toc{display:flex;flex-wrap:wrap;gap:6px;margin:0;padding:0;list-style:none}
.toc a{font-family:var(--mono);font-size:.8rem;text-decoration:none;color:var(--ink);border:1px solid var(--line);border-radius:4px;padding:2px 8px}
.toc a.q{border-color:var(--ask);color:var(--ask)}
.list{display:flex;flex-direction:column;gap:16px}
.card{background:var(--sheet);border:1px solid var(--line);border-radius:6px;padding:14px;scroll-margin-top:12px}
.card.under{margin-left:28px;border-left:3px solid var(--plum)}
.card header{display:flex;gap:10px;align-items:baseline;margin-bottom:10px}
.blk{font:600 1.1rem var(--mono)} .type{color:var(--muted);font-size:.88rem}
.tag{margin-left:auto;font:500 .72rem var(--mono);text-transform:uppercase;letter-spacing:.06em;padding:2px 8px;border-radius:3px;border:1.5px solid;color:var(--plum)}
.row{display:grid;grid-template-columns:120px minmax(0,1fr);gap:16px}
.row.noref{grid-template-columns:minmax(0,1fr)}
.ref{margin:0} .ref img{width:120px;aspect-ratio:9/16;object-fit:cover;border-radius:4px;display:block;max-width:100%}
.ref figcaption{font:.7rem var(--mono);color:var(--muted);margin-top:4px}
.body{display:flex;flex-direction:column;gap:8px;min-width:0}
.script{margin:0;font-style:italic} .sum{margin:0;font-weight:500}
.cam,.ask{margin:0;font-size:.9rem} .cam b,.ask b,.editrow b{display:block;font:500 .7rem var(--mono);text-transform:uppercase;letter-spacing:.06em;color:var(--muted)}
.ask{border-left:3px solid var(--ask);padding:4px 10px} .ask b{color:var(--ask)}
.green{margin:0;font-size:.9rem;border-left:3px solid #2e7d32;background:#e8f5e9;color:#1b4d1e;padding:6px 10px;border-radius:4px} .green b{display:block;font:500 .7rem var(--mono);text-transform:uppercase;letter-spacing:.06em;color:#2e7d32} .green ul{margin:4px 0 0;padding-left:18px}
@media (prefers-color-scheme: dark){.green{background:#16301a;color:#bfe5c2}}
.chips{display:flex;flex-wrap:wrap;gap:8px;margin:0;padding:0;list-style:none}
.chip{display:flex;gap:8px;align-items:center;border:1px solid var(--line);border-radius:6px;padding:4px 8px 4px 4px;max-width:100%;min-width:0}
.chip img,.chip .noimg{width:44px;height:44px;object-fit:cover;border-radius:4px;flex:none;background:var(--line)}
.chip span{display:flex;flex-direction:column;min-width:0} .chip b{font-size:.82rem} .chip small{color:var(--muted);font-size:.76rem}
.none{color:var(--muted);font-size:.88rem}
.editrow ul{margin:2px 0 0;padding-left:18px;font-size:.88rem}
details{margin-top:10px;border-top:1px solid var(--line);padding-top:8px}
summary{cursor:pointer;font:500 .8rem var(--mono)} summary span{color:var(--muted);font-weight:400;margin-left:6px}
.full{font:.8rem/1.55 var(--mono);white-space:pre-wrap;overflow-wrap:anywhere;margin:8px 0 0;color:var(--muted)}
mark{background:var(--mark);color:var(--ink);border-radius:3px;padding:0 3px}
summary:focus-visible,a:focus-visible{outline:2px solid var(--plum);outline-offset:2px}
@media (max-width:560px){.row{grid-template-columns:1fr} .ref img{width:96px}}
"""


def build(plan, out):
    out = pathlib.Path(out); out.mkdir(parents=True, exist_ok=True); img = out / "img"
    items = plan["items"]; e = html.escape
    thumbs, cards, used = {}, [], set()
    for it in items:
        for el in it.get("elements", []):
            used.add(el.get("id") or el["name"])
            key = el.get("id") or el["name"]
            if key not in thumbs:
                thumbs[key] = pull(el.get("thumb", ""), img, "el_" + safe(key)[:40])
    for n, it in enumerate(items):
        ref = pull(it.get("ref_img", ""), img, f"ref_{n}_{safe(it['id'])}")
        chips = "".join(
            f'<li class="chip">' + (f'<img src="{e(thumbs[k])}" alt="" loading="lazy">' if thumbs[k] else '<i class="noimg"></i>') +
            f'<span><b>{e(el["name"])}</b><small>{e(el.get("role", ""))}</small></span></li>'
            for el in it.get("elements", []) for k in [el.get("id") or el["name"]]) or '<li class="none">No Elements tagged.</li>'
        full = e(it.get("prompt", ""))
        for el in it.get("elements", []):
            if el.get("id"):
                full = full.replace(e(f"<<<{el['id']}>>>"), f'<mark>@{e(el["name"])}</mark>')
        ed = it.get("edit", [])
        edit = "".join(f"<li>{e(x)}</li>" for x in ([ed] if isinstance(ed, str) else ed) if x)
        g = it.get("green") or {}
        green = (f'<div class="green"><b>Already made before · {e(g.get("from", ""))}</b>{e(g.get("idea", ""))}' +
                 (f'<ul>{"".join(f"<li><i>{e(k)}</i>: {e(v)}</li>" for k, v in g.get("settled", {}).items())}</ul>' if g.get("settled") else "") +
                 '</div>') if g else ""
        cards.append(f'''<article class="card{' under' if it.get('under') else ''}" id="i{n}">
  <header><span class="blk">{e(it['id'])}</span><span class="type">{e(it.get('type', ''))}</span>{f'<span class="tag">{e(it["tag"])}</span>' if it.get('tag') else ''}</header>
  <div class="row{'' if ref else ' noref'}">
    {f'<figure class="ref"><img src="{e(ref)}" alt="Imitated ad frame for {e(it["id"])}"><figcaption>Same shot as this</figcaption></figure>' if ref else ''}
    <div class="body">
      {f'<p class="script">{e(it["script"])}</p>' if it.get('script') else ''}
      {green}
      {f'<p class="sum">{e(it["summary"])}</p>' if it.get('summary') else ''}
      {f'<p class="cam"><b>Camera</b>{e(it["camera"])}</p>' if it.get('camera') else ''}
      <ul class="chips">{chips}</ul>
      {f'<div class="editrow"><b>Added in the edit</b><ul>{edit}</ul></div>' if edit else ''}
      {f'<p class="ask"><b>Question for you</b>{e(it["ask"])}</p>' if it.get('ask') else ''}
    </div>
  </div>
  <details><summary>Full prompt <span>{len(it.get('prompt', ''))} characters</span></summary><p class="full">{full}</p></details>
</article>''')
    nask = sum(1 for it in items if it.get("ask"))
    stats = [f"{len(items)} prompts", f"{len(used)} Elements used", f"{nask} question{'s' if nask != 1 else ''} for you"] + ([plan["cost"]] if plan.get("cost") else [])
    toc = "".join(f'<li><a href="#i{n}"' + (' class="q"' if it.get("ask") else "") + f'>{e(it["id"])}</a></li>' for n, it in enumerate(items))
    lede = plan.get("lede") or ("One strip per prompt, before anything is generated: the imitated ad's frame it copies, what the frame "
                                "shows, the Elements it tags and what gets added in the edit. Open \"Full prompt\" for the exact text, "
                                "each tagged Element highlighted. Nothing is spent until you say go.")
    page = f'''<title>{e(plan.get("title", "Prompts overview"))}</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500;600&family=IBM+Plex+Sans:wght@400;500;600&display=swap">
<style>{CSS}</style>
<div class="wrap">
  <h1>{e(plan.get("title", "Prompts overview, before generation"))}</h1>
  <p class="lede">{e(lede)}</p>
  <ul class="stats">{"".join(f"<li>{e(s)}</li>" for s in stats)}</ul>
  <h2>Prompts</h2>
  <ul class="toc">{toc}</ul>
  <div class="list" style="margin-top:16px">{"".join(cards)}</div>
</div>'''
    (out / "index.html").write_text(page, encoding="utf-8")
    return out / "index.html"


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print(__doc__); sys.exit(1)
    print(build(json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8")), sys.argv[2]))
