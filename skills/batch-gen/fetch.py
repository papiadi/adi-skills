"""Download finished files into a folder and show it, on Mac or Windows. Part of /batch-gen.

Usage:
  python fetch.py downloads-dir <batch>             prints the batch's folder: <home>/Downloads/<batch>-new-clips
  python fetch.py get <folder> <name>=<url> [...]   downloads each url to <folder>/<name> (https only; replaces an older file of that name)
  python fetch.py reveal <file or folder>           opens Finder / File Explorer at it
  python fetch.py put <file> "<upload_url>" [content type]   uploads a file to a presigned upload link (PUT); prints the HTTP status
Exit code 1 on a bad argument or a failed download.
"""
import pathlib, subprocess, sys, urllib.request

# Some upload hosts block Python's default client name (Cloudflare error 1010), so name the client.
UA = "batch-gen/1.0 (+Claude Code)"


def downloads_dir(batch):
    return pathlib.Path.home() / "Downloads" / f"{batch}-new-clips"


def get(folder, pairs):
    folder = pathlib.Path(folder); folder.mkdir(parents=True, exist_ok=True)
    done = []
    for pair in pairs:
        name, _, url = pair.partition("=")
        if not name or "/" in name or "\\" in name or not url.startswith(("https://", "file://")):
            raise ValueError(f"bad pair: {pair!r} (want name=https://...)")
        tmp = folder / (name + ".part")
        with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=120) as r, open(tmp, "wb") as f:
            f.write(r.read())
        if tmp.stat().st_size == 0:
            tmp.unlink(); raise ValueError(f"empty download: {name}")
        tmp.replace(folder / name); done.append(folder / name)
    return done


def put(path, url, ctype=None):
    import mimetypes
    p = pathlib.Path(path)
    ctype = ctype or mimetypes.guess_type(p.name)[0] or "application/octet-stream"
    req = urllib.request.Request(url, data=p.read_bytes(), method="PUT", headers={"Content-Type": ctype, "If-None-Match": "*", "User-Agent": UA})
    with urllib.request.urlopen(req, timeout=300) as r:
        return r.status


def reveal(path):
    p = pathlib.Path(path)
    if sys.platform == "darwin":
        subprocess.run(["open", "-R", str(p)] if p.is_file() else ["open", str(p)])
    elif sys.platform.startswith("win"):
        subprocess.run(["explorer", f"/select,{p}"] if p.is_file() else ["explorer", str(p)])
    else:
        subprocess.run(["xdg-open", str(p if p.is_dir() else p.parent)])


def main(a):
    try:
        if a[:1] == ["downloads-dir"] and len(a) == 2:
            print(downloads_dir(a[1])); return 0
        if a[:1] == ["get"] and len(a) >= 3:
            for f in get(a[1], a[2:]): print(f"saved {f}")
            return 0
        if a[:1] == ["put"] and len(a) in (3, 4):
            st = put(a[1], a[2], a[3] if len(a) == 4 else None); print(st); return 0 if st in (200, 201) else 1
        if a[:1] == ["reveal"] and len(a) == 2:
            reveal(a[1]); return 0
    except Exception as e:
        print(f"FAIL: {e}"); return 1
    print(__doc__); return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
