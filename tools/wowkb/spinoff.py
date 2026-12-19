"""Spinoffs: one task, its own worktree and background Claude session, landed by the main session.

A spinoff is one GitHub issue worked in its own worktree (`../wow-wt-<n>`, branch
`issue-<n>`, forked from local `main`) by a background session (`claude --bg`, named
`wow-<n>`) you can attach to from `claude agents`. The spinoff never touches the main
checkout. When it is ready it rebases onto `main`, writes `ready <sha>` to
`.coord/status` in its worktree, messages the session that launched it, and waits.
The **main session** checks the branch, and on the user's OK runs `land`, which
fast-forwards `main` and cleans up. This is the root CLAUDE.md's "no branch without
a way back to main".

The status file is the durable signal: if the main session is gone, the next one
finds ready spinoffs with `status`. Worktree paths and branch names follow the
gh-coordinate skill's conventions, so the two can share a repo; `status` only lists
worktrees this tool made (they carry `.coord/spinoff`).

Usage (stdlib only; run from tools/ with `python3 -m wowkb.spinoff`, or via uv):
    start --title T [--body B]       file a GitHub issue, then spin it off
    start --issue N                  spin off an existing open issue
          [--addons bb,cap|all] [--report-to NAME] [--no-launch]
    status [--json]                  every spinoff: state, commits ahead, session
    land N                           fast-forward main onto issue-<n>, close the issue, clean up
    cleanup N [--force]              stop, archive notes, remove worktree + branch (no merge)
    sweep                            clean up every spinoff whose branch is already in main
"""

from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

MAIN = Path(__file__).resolve().parents[2]  # the main checkout (wow/)
BASE = "main"
BRIEF = ".claude/spinoff-brief.md"
ARCHIVE = MAIN / ".coord" / "spinoffs"
EXCLUDES = ("/.coord/", "/.claude/settings.local.json")
# Rules written into each spinoff worktree's .claude/settings.local.json. The brief
# says the same in words; these make the important ones hold even if it is ignored.
DENY = [
    "Bash(git push:*)", "Bash(git checkout -b:*)", "Bash(git switch -c:*)",
    "Bash(git branch:*)", "Bash(git worktree:*)", "Bash(gh release:*)",
    "Bash(gh pr create:*)", "Bash(gh issue close:*)",
]


def run(cmd, cwd=None, check=True):
    cp = subprocess.run(cmd, cwd=cwd, text=True, capture_output=True)
    if check and cp.returncode != 0:
        sys.exit(f"error: {' '.join(map(str, cmd))} failed:\n{(cp.stderr or cp.stdout).strip()}")
    return cp


def git(*args, cwd=MAIN, check=True):
    return run(["git", *args], cwd=cwd, check=check)


def wt_path(n: int) -> Path:
    return MAIN.parent / f"{MAIN.name}-wt-{n}"


def branch(n: int) -> str:
    return f"issue-{n}"


def session_name(n: int) -> str:
    return f"{MAIN.name}-{n}"


# ----------------------------------------------------------------------------- state

def read_kv(path: Path) -> dict:
    out = {}
    if path.exists():
        for line in path.read_text().splitlines():
            k, sep, v = line.partition("=")
            if sep:
                out[k.strip()] = v.strip()
    return out


def read_status(wt: Path) -> tuple[str, str, str]:
    """(state, detail, summary) from `.coord/status`. First line: `<state> [detail]`."""
    p = wt / ".coord" / "status"
    if not p.exists():
        return "starting", "", ""
    lines = p.read_text().splitlines()
    head = lines[0].split(None, 1) if lines else []
    state = head[0] if head else "starting"
    detail = head[1] if len(head) > 1 else ""
    return state, detail, "\n".join(lines[1:]).strip()


def agents() -> list[dict]:
    cp = run(["claude", "agents", "--json", "--all"], check=False)
    try:
        return json.loads(cp.stdout or "[]")
    except json.JSONDecodeError:
        return []


def session_for(wt: Path, sessions: list[dict]) -> dict | None:
    live = [s for s in sessions if Path(s.get("cwd", "")) == wt]
    return live[-1] if live else None


def spinoffs() -> list[int]:
    """Issue numbers of every worktree this tool made."""
    out = []
    for line in git("worktree", "list", "--porcelain").stdout.splitlines():
        if line.startswith("worktree "):
            wt = Path(line[len("worktree "):])
            m = re.fullmatch(rf"{re.escape(MAIN.name)}-wt-(\d+)", wt.name)
            if m and (wt / ".coord" / "spinoff").exists():
                out.append(int(m.group(1)))
    return sorted(out)


def is_ancestor(a: str, b: str) -> bool:
    return git("merge-base", "--is-ancestor", a, b, check=False).returncode == 0


def fork_point(n: int) -> str:
    return read_kv(wt_path(n) / ".coord" / "spinoff").get("FORK", "")


def landed(n: int) -> bool:
    """True once the spinoff has commits of its own and all of them are in main.

    A branch with no commits yet is also "an ancestor of main", which must not count:
    `sweep` would delete a spinoff that has only just started.
    """
    head = git("rev-parse", branch(n), check=False).stdout.strip()
    return bool(head) and head != fork_point(n) and is_ancestor(branch(n), BASE)


def ahead(n: int) -> int:
    cp = git("rev-list", "--count", f"{BASE}..{branch(n)}", check=False)
    return int(cp.stdout.strip() or 0) if cp.returncode == 0 else -1


# ----------------------------------------------------------------------------- start

def my_session_name() -> str | None:
    sid = os.environ.get("CLAUDE_CODE_SESSION_ID")
    for s in agents():
        if sid and s.get("sessionId") == sid:
            return s.get("name")
    return None


def file_issue(title: str, body: str) -> int:
    cp = run(["gh", "issue", "create", "--assignee", "@me", "--title", title, "--body", body], cwd=MAIN)
    m = re.search(r"/issues/(\d+)\s*$", cp.stdout.strip())
    if not m:
        sys.exit(f"error: could not read the issue number from: {cp.stdout.strip()}")
    return int(m.group(1))


def ensure_excludes():
    exclude = Path(git("rev-parse", "--path-format=absolute", "--git-common-dir").stdout.strip()) / "info" / "exclude"
    exclude.parent.mkdir(parents=True, exist_ok=True)
    have = exclude.read_text().splitlines() if exclude.exists() else []
    with exclude.open("a") as f:
        for pat in EXCLUDES:
            if pat not in have:
                f.write(pat + "\n")


def link_shared(wt: Path):
    """Share the main checkout's gitignored inputs: `.env`, and each entry of `raw/`.

    `raw/` itself is tracked (raw/.gitkeep), so its entries are linked one by one rather
    than replacing the folder. New top-level files a spinoff fetches stay in its own
    raw/ and go away with the worktree; files fetched into a linked folder (raw/wago/)
    land in the main checkout's copy.
    """
    env = MAIN / ".env"
    if env.exists() and not (wt / ".env").exists():
        (wt / ".env").symlink_to(env)
    raw = MAIN / "raw"
    if raw.is_dir():
        (wt / "raw").mkdir(exist_ok=True)
        for child in raw.iterdir():
            dest = wt / "raw" / child.name
            if child.name != ".gitkeep" and not dest.exists():
                dest.symlink_to(child)


def write_settings(wt: Path):
    p = wt / ".claude" / "settings.local.json"
    p.parent.mkdir(exist_ok=True)
    d = json.loads(p.read_text()) if p.exists() else {}
    d.setdefault("worktree", {})["bgIsolation"] = "none"
    deny = d.setdefault("permissions", {}).setdefault("deny", [])
    deny += [r for r in DENY if r not in deny]
    p.write_text(json.dumps(d, indent=2) + "\n")


def pull_addons(wt: Path, addons: str):
    names = [] if addons == "all" else [a for a in addons.split(",") if a]
    cmd = [sys.executable, "-m", "wowkb.addon", "pull", *(["--all"] if addons == "all" else names)]
    cp = run(cmd, cwd=wt / "tools", check=False)
    print(cp.stdout.strip())
    if cp.returncode != 0:
        print(f"⚠ addon pull failed in {wt}:\n{cp.stderr.strip()}", file=sys.stderr)


def launch_prompt(n: int, report_to: str | None) -> str:
    to = (f"Report to the session named {report_to} with SendMessage."
          if report_to else "No main session was named: report through .coord/status only.")
    return (f"You are the spinoff for GitHub issue #{n} in this repo. Read {BRIEF} in full, "
            f"then .coord/spinoff, then start. {to}")


def cmd_start(a) -> int:
    if git("rev-parse", "--abbrev-ref", "HEAD").stdout.strip() != BASE:
        sys.exit(f"error: the main checkout is not on {BASE}")
    if a.issue:
        n = a.issue
        state = run(["gh", "issue", "view", str(n), "--json", "state", "-q", ".state"], cwd=MAIN).stdout.strip()
        if state != "OPEN":
            sys.exit(f"error: issue #{n} is {state or 'missing'}")
    else:
        if not a.title:
            sys.exit("error: give --issue N, or --title (and --body) to file one")
        n = file_issue(a.title, a.body or "")
        print(f"filed issue #{n}")

    wt, br = wt_path(n), branch(n)
    if wt.exists():
        sys.exit(f"error: {wt} already exists")
    if git("show-ref", "--verify", "--quiet", f"refs/heads/{br}", check=False).returncode == 0:
        sys.exit(f"error: branch {br} already exists")
    if git("status", "--porcelain", "--untracked-files=no").stdout.strip():
        print(f"⚠ the main checkout has uncommitted changes; the spinoff starts from {BASE}'s last "
              "commit and will not see them", file=sys.stderr)

    ensure_excludes()
    fork = git("rev-parse", BASE).stdout.strip()
    git("worktree", "add", "--quiet", "-b", br, str(wt), fork)
    link_shared(wt)
    write_settings(wt)
    if a.addons:
        pull_addons(wt, a.addons)

    report_to = a.report_to or my_session_name()
    coord = wt / ".coord"
    coord.mkdir(exist_ok=True)
    (coord / "spinoff").write_text(
        f"N={n}\nBRANCH={br}\nBASE={BASE}\nFORK={fork}\nMAIN={MAIN}\nSESSION={session_name(n)}\n"
        f"REPORT_TO={report_to or ''}\n")
    (coord / "status").write_text("starting\n")

    if a.no_launch:
        print(f"made {wt} on {br}; not launched (--no-launch)")
        return 0
    cp = run(["claude", "--bg", "--name", session_name(n), "--permission-mode", "auto",
              launch_prompt(n, report_to)], cwd=wt, check=False)
    out = (cp.stdout + cp.stderr).strip()
    if cp.returncode != 0:
        sys.exit(f"error: claude --bg failed:\n{out}\n(the worktree is made; retry, or `cleanup {n} --force`)")
    with (coord / "spinoff").open("a") as f:
        f.write(f"LAUNCH={out.splitlines()[-1] if out else ''}\n")
    print(out)
    print(f"spun off #{n} as {session_name(n)} in {wt} (branch {br} from {BASE}); "
          f"reports to {report_to or '(status file only)'}")
    return 0


# ----------------------------------------------------------------------------- status

def describe(n: int, sessions: list[dict]) -> dict:
    wt = wt_path(n)
    state, detail, summary = read_status(wt)
    s = session_for(wt, sessions)
    head = git("rev-parse", "--short", branch(n), check=False).stdout.strip()
    dirty = run(["git", "status", "--porcelain"], cwd=wt, check=False).stdout.strip()
    return {
        "issue": n, "worktree": str(wt), "branch": branch(n), "head": head,
        "state": state, "detail": detail, "summary": summary,
        "ahead": ahead(n), "fast_forward": is_ancestor(BASE, branch(n)),
        "merged": landed(n), "dirty": bool(dirty),
        "session": s and {k: s.get(k) for k in ("id", "name", "sessionId", "status", "state", "kind")},
    }


def cmd_status(a) -> int:
    sessions = agents()
    rows = [describe(n, sessions) for n in spinoffs()]
    if a.json:
        print(json.dumps(rows, indent=2))
        return 0
    if not rows:
        print("no spinoffs")
        return 0
    for r in rows:
        sess = r["session"]["status"] if r["session"] else "no session"
        flags = []
        if r["merged"]:
            flags.append("already in main — sweep")
        elif not r["fast_forward"]:
            flags.append("main moved — needs rebase")
        if r["dirty"]:
            flags.append("uncommitted changes")
        print(f"#{r['issue']}  {r['state']}{' ' + r['detail'] if r['detail'] else ''}  "
              f"{r['ahead']} ahead  session: {sess}" + (f"  [{'; '.join(flags)}]" if flags else ""))
        if r["summary"]:
            for line in r["summary"].splitlines()[:6]:
                print(f"    {line}")
    return 0


# ----------------------------------------------------------------------------- land / cleanup

def cleanup(n: int, force: bool) -> int:
    wt, br = wt_path(n), branch(n)
    s = session_for(wt, agents())
    if s and s.get("kind") != "interactive":
        run(["claude", "stop", s.get("id") or s.get("sessionId", "")], check=False)
    elif s:
        print(f"⚠ an interactive session is open in {wt}; close it yourself", file=sys.stderr)
    if wt.exists():
        dest = ARCHIVE / str(n)
        dest.mkdir(parents=True, exist_ok=True)
        for f in ("notes.md", "status", "spinoff"):
            if (wt / ".coord" / f).exists():
                shutil.copy2(wt / ".coord" / f, dest / f)
        dirty = run(["git", "status", "--porcelain"], cwd=wt, check=False).stdout.strip()
        if dirty and not force:
            print(f"error: {wt} has uncommitted changes:\n{dirty}\n(cleanup {n} --force discards them)",
                  file=sys.stderr)
            return 1
        git("worktree", "remove", *(["--force"] if force else []), str(wt))
    git("worktree", "prune")
    if git("show-ref", "--verify", "--quiet", f"refs/heads/{br}", check=False).returncode == 0:
        flag = "-D" if force else "-d"
        cp = git("branch", flag, br, check=False)
        if cp.returncode != 0:
            print(f"error: kept branch {br}: {cp.stderr.strip()}", file=sys.stderr)
            return 1
    print(f"cleaned up #{n} (notes archived to {(ARCHIVE / str(n)).relative_to(MAIN)})")
    return 0


def cmd_land(a) -> int:
    n, br = a.n, branch(a.n)
    wt = wt_path(n)
    if n not in spinoffs():
        sys.exit(f"error: #{n} is not a spinoff")
    if git("rev-parse", "--abbrev-ref", "HEAD").stdout.strip() != BASE:
        sys.exit(f"error: the main checkout is not on {BASE}")
    state, detail, _ = read_status(wt)
    head = git("rev-parse", br).stdout.strip()
    if state != "ready" or not detail or not head.startswith(detail.split()[0]):
        sys.exit(f"error: #{n} is not ready at its branch head (status: {state} {detail}; head {head[:10]})")
    if run(["git", "status", "--porcelain"], cwd=wt, check=False).stdout.strip():
        sys.exit(f"error: {wt} has uncommitted changes; the spinoff is not done")
    if not is_ancestor(BASE, br):
        print(f"#{n}: {BASE} has moved since the spinoff rebased. Tell it to rebase onto {BASE}, "
              "rerun its checks and report ready again.", file=sys.stderr)
        return 2
    cp = git("merge", "--ff-only", br, check=False)
    if cp.returncode != 0:
        sys.exit(f"error: fast-forward refused (uncommitted changes in the main checkout that the "
                 f"merge would touch?):\n{cp.stderr.strip()}")
    short = git("rev-parse", "--short", "HEAD").stdout.strip()
    print(f"landed #{n}: {BASE} is now {short}")
    run(["gh", "issue", "close", str(n), "--reason", "completed", "--comment",
         f"Landed on `{BASE}` in {head} (not yet pushed when closed)."], cwd=MAIN, check=False)
    return cleanup(n, force=False)


def cmd_cleanup(a) -> int:
    return cleanup(a.n, a.force)


def cmd_sweep(a) -> int:
    rc = 0
    done = [n for n in spinoffs() if landed(n)]
    for n in done:
        rc |= cleanup(n, force=False)
    if not done:
        print("nothing to sweep")
    return rc


def main(argv=None) -> int:
    p = argparse.ArgumentParser(prog="wowkb.spinoff", description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("start", help="spin off an issue (filing it first if needed)")
    s.add_argument("--issue", type=int)
    s.add_argument("--title")
    s.add_argument("--body")
    s.add_argument("--addons", help="comma-separated addon short names to clone, or 'all'")
    s.add_argument("--report-to", help="session name to report to (default: the calling session)")
    s.add_argument("--no-launch", action="store_true", help="make the worktree but start no session")
    st = sub.add_parser("status", help="list spinoffs")
    st.add_argument("--json", action="store_true")
    ld = sub.add_parser("land", help="fast-forward main onto a ready spinoff, then clean up")
    ld.add_argument("n", type=int)
    c = sub.add_parser("cleanup", help="stop + remove a spinoff without merging")
    c.add_argument("n", type=int)
    c.add_argument("--force", action="store_true", help="discard uncommitted or unmerged work")
    sub.add_parser("sweep", help="clean up every spinoff already in main")
    a = p.parse_args(argv)
    return {"start": cmd_start, "status": cmd_status, "land": cmd_land,
            "cleanup": cmd_cleanup, "sweep": cmd_sweep}[a.cmd](a)


if __name__ == "__main__":
    sys.exit(main())
