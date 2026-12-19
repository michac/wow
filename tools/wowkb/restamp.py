"""Re-date knowledge files a sweep read and found still true: `patch:` and `reviewed:`.

The full `/update` path used to spend two agents on every file still on the old
patch, most of which had nothing to change. Now a cheap skim agent reads a folder's
files and reports stale claims; the files it clears are re-dated here, by script.
`fetched:` is left alone — it marks when the content was sourced, not when it was
checked. A file with no front matter, or no `patch:` line, is refused by name.

Usage:
    uv run python -m wowkb.restamp --patch 12.1.7 --date 2026-12-19 FILE...
    uv run python -m wowkb.restamp --patch 12.1.7 --date 2026-12-19 --from list.txt
    uv run python -m wowkb.restamp ... --dry-run        # say what would change
"""

import argparse
import datetime
import pathlib
import re
import sys

REPO = pathlib.Path(__file__).resolve().parents[2]


def restamp(text, patch, date):
    """Return the new text, or raise ValueError naming what is missing."""
    if not text.startswith("---\n"):
        raise ValueError("no front matter")
    end = text.find("\n---\n", 4)
    if end < 0:
        raise ValueError("front matter never closes")
    head, body = text[4:end], text[end:]
    if not re.search(r"^patch:", head, re.M):
        raise ValueError("no patch: line")
    head = re.sub(r"^patch:.*$", f"patch: {patch}", head, count=1, flags=re.M)
    if re.search(r"^reviewed:", head, re.M):
        head = re.sub(r"^reviewed:.*$", f"reviewed: {date}", head, count=1, flags=re.M)
    elif re.search(r"^fetched:", head, re.M):
        head = re.sub(r"^(fetched:.*)$", rf"\1\nreviewed: {date}", head, count=1, flags=re.M)
    else:
        head = re.sub(r"^(patch:.*)$", rf"\1\nreviewed: {date}", head, count=1, flags=re.M)
    return "---\n" + head + body


def main(argv=None):
    p = argparse.ArgumentParser(prog="wowkb.restamp", description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--patch", required=True)
    p.add_argument("--date", required=True, help="ISO date for reviewed:")
    p.add_argument("--from", dest="listfile", help="file with one path per line")
    p.add_argument("--dry-run", action="store_true")
    p.add_argument("files", nargs="*")
    a = p.parse_args(argv)
    datetime.date.fromisoformat(a.date)

    paths = list(a.files)
    if a.listfile:
        paths += [l.strip() for l in open(a.listfile) if l.strip() and not l.startswith("#")]
    if not paths:
        p.error("no files given")

    bad, changed = [], 0
    for raw in paths:
        f = pathlib.Path(raw)
        if not f.is_absolute():
            f = REPO / f
        try:
            old = f.read_text()
            new = restamp(old, a.patch, a.date)
        except (OSError, ValueError) as e:
            bad.append(f"{raw}: {e}")
            continue
        if new != old:
            changed += 1
            if not a.dry_run:
                f.write_text(new)
    verb = "would re-date" if a.dry_run else "re-dated"
    print(f"{verb} {changed} of {len(paths)} files to patch {a.patch}, reviewed {a.date}")
    for b in bad:
        print(f"  refused {b}", file=sys.stderr)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
