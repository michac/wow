"""Match Smart Glo's `shots` capture lines to the JPEGs the client wrote, and copy them out.

The point is that an agent cannot see the game. Every question about how the addon RENDERS --
does the candidate panel clear the dialog inset, do ten rows fit, does the scrollbar appear --
used to be written into a flight plan and left for the person at the keyboard to answer in
prose. `probes/Shot.lua` calls `Screenshot()` instead; this finds the file it produced.

The join is a timestamp. The addon writes `shot <label> at <YYYY-MM-DD HH:MM:SS>` when it fires,
and the client names the file `WoWScrnShot_MMDDYY_HHMMSS.jpg`. Nothing else in the addon shoots
in the same second, so nearest-within-tolerance is unambiguous.

    uv run python -m wowkb.shot                 # copy every matched shot to raw/shots/
    uv run python -m wowkb.shot --list          # just report the pairing

⚠ SavedVariables flush on `/reload` or logout, so a shot taken this session is invisible here
until then -- the JPEG exists on disk immediately, but the line naming it does not.
"""

from __future__ import annotations

import argparse
import datetime as dt
import glob
import re
import shutil
import sys
from pathlib import Path

from .capture import load
from .charstate import DEFAULT_WOW

REPO = Path(__file__).resolve().parents[2]
OUT = REPO / "raw" / "shots"

# `shot <label> at <YYYY-MM-DD HH:MM:SS> -- build <version>`
LINE = re.compile(r"shot\s+(\S+)\s+at\s+(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2})\s+--\s+build\s+(\S+)")
# `WoWScrnShot_MMDDYY_HHMMSS.jpg`
FILE = re.compile(r"WoWScrnShot_(\d{2})(\d{2})(\d{2})_(\d{2})(\d{2})(\d{2})\.jpg$")

TOLERANCE = 3  # seconds


def shot_files(wow_path: str) -> list[tuple[dt.datetime, Path]]:
    out = []
    for p in glob.glob(str(Path(wow_path) / "Screenshots" / "WoWScrnShot_*.jpg")):
        m = FILE.search(p)
        if m is None:
            continue
        mm, dd, yy, hh, mi, ss = (int(g) for g in m.groups())
        out.append((dt.datetime(2000 + yy, mm, dd, hh, mi, ss), Path(p)))
    out.sort()
    return out


def marks(wow_path: str) -> list[tuple[str, dt.datetime, str]]:
    """Every `shot` line across the stream's ring, oldest first."""
    cap = load("sg", wow_path=wow_path)
    if cap is None:
        return []
    out = []
    for session in cap.sessions("shots"):
        for line in session.lines:
            m = LINE.search(line)
            if m is None:
                continue
            stamp = dt.datetime.strptime(m.group(2), "%Y-%m-%d %H:%M:%S")
            out.append((m.group(1), stamp, m.group(3)))
    out.sort(key=lambda r: r[1])
    return out


def pair(wow_path: str):
    files = shot_files(wow_path)
    rows = []
    for label, stamp, build in marks(wow_path):
        # Nearest file within tolerance. A miss is reported, never guessed around: the two
        # clocks are the same machine's, so a gap means the shot did not land.
        best, best_gap = None, None
        for when, path in files:
            gap = abs((when - stamp).total_seconds())
            if best_gap is None or gap < best_gap:
                best, best_gap = path, gap
        if best is None or best_gap > TOLERANCE:
            rows.append((label, stamp, build, None, best_gap))
        else:
            rows.append((label, stamp, build, best, best_gap))
    return rows


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--wow-path", default=DEFAULT_WOW)
    ap.add_argument("--list", action="store_true", help="report the pairing, copy nothing")
    args = ap.parse_args(argv)

    rows = pair(args.wow_path)
    if not rows:
        print("no `shot` lines in SmartGloDB.captures.shots.\n"
              "  - the probe only fires once per build per label, and\n"
              "  - SavedVariables flush on /reload or logout.", file=sys.stderr)
        return 1

    if not args.list:
        OUT.mkdir(parents=True, exist_ok=True)
    missed = 0
    for label, stamp, build, path, gap in rows:
        if path is None:
            near = "no file" if gap is None else f"nearest {gap:.0f}s away"
            print(f"  {label:<18} {stamp}  build {build}  -- MISSING ({near})")
            missed += 1
            continue
        if args.list:
            print(f"  {label:<18} {stamp}  build {build}  -> {path.name}")
            continue
        dest = OUT / f"{label}.jpg"
        shutil.copy2(path, dest)
        print(f"  {label:<18} {stamp}  build {build}  -> {dest.relative_to(REPO)}")

    if missed:
        print(f"\n{missed} shot(s) had no file within {TOLERANCE}s. A line is written BEFORE "
              f"the call, so this means the client refused it.", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
