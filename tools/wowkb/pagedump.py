"""Read the pages the user relayed with the "Page Dump for Claude" Edge extension.

Some sites block automated fetches (Wowhead, Icy Veins, some Blizzard pages). Rather
than fall back to a lower-tier source, the session lists the URLs it needs, the user
opens each one and clicks the extension, and this reader picks the dumps up. One
click writes `claude-dump-<host>-<slug>-<time>.json` (`url`, `title`, `savedAt`,
`text`, `html`) to the Windows Downloads folder.

The folder is `PAGE_DUMP_DIR` (environment, or the repo-root `.env`), for example
`/mnt/c/Users/<you>/Downloads`.

    python3 -m wowkb.pagedump                       # newest dump, as text
    python3 -m wowkb.pagedump --list                # every dump, newest first
    python3 -m wowkb.pagedump <file-or-substring>   # one dump by name
    python3 -m wowkb.pagedump --url <url> [--url <url> ...]
                                                    # newest dump of each URL; exit 1
                                                    # naming any URL not dumped yet
    python3 -m wowkb.pagedump --html ...            # stripped markup instead of text

A dump is scratch, like `raw/`: distil what it says into `knowledge/`, cite the
page's URL, never the dump file. Stdlib only, so `python3 -m` from `tools/` works
without the uv env.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PATTERN = "claude-dump-*.json"


def dump_dir() -> Path:
    """PAGE_DUMP_DIR from the environment, else from the repo-root .env."""
    value = os.environ.get("PAGE_DUMP_DIR")
    env_file = ROOT / ".env"
    if not value and env_file.exists():
        for line in env_file.read_text(encoding="utf-8").splitlines():
            m = re.match(r"\s*PAGE_DUMP_DIR\s*=\s*(.*?)\s*$", line)
            if m:
                value = m.group(1).strip("'\"")
    if not value:
        sys.exit("error: PAGE_DUMP_DIR is not set. Add it to .env "
                 "(e.g. PAGE_DUMP_DIR=/mnt/c/Users/<you>/Downloads); see .env.example")
    path = Path(value).expanduser()
    if not path.is_dir():
        sys.exit(f"error: PAGE_DUMP_DIR={value} is not a directory")
    return path


def dumps(folder: Path) -> list[Path]:
    """Every dump in the folder, newest first (by modification time)."""
    return sorted(folder.glob(PATTERN), key=lambda p: p.stat().st_mtime, reverse=True)


def load(path: Path) -> dict:
    data = json.loads(path.read_text(encoding="utf-8"))
    data["_file"] = path.name
    return data


def norm_url(url: str) -> str:
    """Compare URLs without scheme, `www.`, fragment or trailing slash."""
    url = url.strip().split("#", 1)[0]
    url = re.sub(r"^[a-z]+://", "", url, flags=re.I)
    url = re.sub(r"^www\.", "", url, flags=re.I)
    return url.rstrip("/").lower()


def find_url(paths: list[Path], url: str) -> dict | None:
    """The newest dump whose `url` is this URL."""
    want = norm_url(url)
    for p in paths:
        try:
            d = load(p)
        except (OSError, json.JSONDecodeError):
            continue
        if norm_url(d.get("url", "")) == want:
            return d
    return None


def find_name(paths: list[Path], name: str) -> dict | None:
    """The newest dump whose file name is, or contains, `name`."""
    for p in paths:
        if p.name == name:
            return load(p)
    for p in paths:
        if name in p.name:
            return load(p)
    return None


# Elements whose content is never page text, and the attributes worth keeping.
_DROP = {"script", "style", "noscript", "svg", "head", "iframe", "template", "canvas"}
_KEEP_ATTRS = {"href", "src", "alt", "title", "colspan", "rowspan", "datetime"}
_VOID = {"br", "hr", "img", "input", "meta", "link", "source", "wbr", "col", "area"}


class _Stripper(HTMLParser):
    """Rebuild the markup without scripts, styles, comments or presentational attributes."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.out: list[str] = []
        self.skip = 0

    def handle_starttag(self, tag, attrs):
        if tag in _DROP:
            if tag not in _VOID:
                self.skip += 1
            return
        if self.skip:
            return
        kept = "".join(f' {k}="{v}"' for k, v in attrs if k in _KEEP_ATTRS and v)
        self.out.append(f"<{tag}{kept}>")

    def handle_endtag(self, tag):
        if tag in _DROP:
            self.skip = max(0, self.skip - 1)
            return
        if not self.skip and tag not in _VOID:
            self.out.append(f"</{tag}>")

    def handle_data(self, data):
        if not self.skip:
            self.out.append(data)


def strip_html(html: str) -> str:
    p = _Stripper()
    p.feed(html)
    p.close()
    text = "".join(p.out)
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n ", "\n", text)
    return re.sub(r"\n\s*\n+", "\n\n", text).strip()


def render(d: dict, html: bool) -> str:
    head = (f"# {d.get('title', '').strip()}\n"
            f"url: {d.get('url', '')}\nsaved: {d.get('savedAt', '')}  ({d['_file']})\n")
    body = strip_html(d.get("html", "")) if html else (d.get("text") or "").strip()
    return head + "\n" + body + "\n"


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(prog="python3 -m wowkb.pagedump",
                                 description="Read Page Dump for Claude files.")
    ap.add_argument("name", nargs="?", help="a dump's file name, or part of it")
    ap.add_argument("--list", action="store_true", help="list dumps, newest first")
    ap.add_argument("--url", action="append", default=[],
                    help="print the newest dump of this URL (repeatable)")
    ap.add_argument("--html", action="store_true", help="stripped markup instead of text")
    args = ap.parse_args(argv)

    paths = dumps(dump_dir())

    if args.list:
        for p in paths:
            try:
                d = load(p)
            except (OSError, json.JSONDecodeError):
                print(f"?  {p.name}  (unreadable)")
                continue
            print(f"{d.get('savedAt', '?')[:19]}  {d.get('url', '?')}\n    {p.name}")
        return 0

    if args.url:
        missing = []
        for url in args.url:
            d = find_url(paths, url)
            if d is None:
                missing.append(url)
            else:
                print(render(d, args.html))
        for url in missing:
            print(f"not dumped yet: {url}", file=sys.stderr)
        return 1 if missing else 0

    if not paths:
        print(f"no {PATTERN} in {dump_dir()}", file=sys.stderr)
        return 1
    d = find_name(paths, args.name) if args.name else load(paths[0])
    if d is None:
        print(f"no dump matching {args.name!r}", file=sys.stderr)
        return 1
    print(render(d, args.html))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
