---
description: Spin one task off into its own worktree and background Claude session, which works it until the main session lands it on main
argument-hint: "<task description> | #<issue>"
---

# /spinoff — one task, off the main line, back onto it when done

Task: **$ARGUMENTS**

A spinoff is one GitHub issue worked by a background session (`claude --bg`, named
`wow-<n>`) in its own worktree (`../wow-wt-<n>`, branch `issue-<n>` from local `main`).
The user can attach to it from `claude agents`. It never touches the main checkout: when
it is ready it rebases onto `main`, writes `ready <sha>` to its `.coord/status`, messages
this session, and waits. **This session lands it** (`/spinoffs`). The spinoff's rules are
`.claude/spinoff-brief.md`; the tool is `tools/wowkb/spinoff.py`.

1. **Make sure it's issue-sized.** One area, a checkable result, no product decision
   pending. If it isn't, say so and suggest a split; don't spin it off. `/update` is never
   a spinoff (it is its own fan-out and touches all of `knowledge/`). Addon *code* lives in
   the addon's own repo, which landing this branch does not carry: say so if the task is
   mostly addon code.
2. **Commit first if it matters.** The spinoff forks from `main`'s last commit and never
   sees uncommitted work. If the task depends on uncommitted changes, tell the user and
   ask whether to commit them first.
3. **The issue.** Given `#<n>`, use it. Given a task, write the issue: a title, a short
   summary, what "done" means as a checklist, and anything you already know (files,
   prior findings). `michac/wow` is **public**: no character names, realms or other
   personal detail beyond what the task needs. Show the user the title and body and get a
   yes before filing.
4. **Launch.** From `tools/`:
   ```bash
   python3 -m wowkb.spinoff start --title "<title>" --body "<body>" [--addons bb,cap]
   python3 -m wowkb.spinoff start --issue <n> [--addons …]
   ```
   `--addons` clones addon sub-repos into the worktree; leave it off unless the task needs
   one. The tool reports to this session by name (override with `--report-to`).
5. **Tell the user** the issue number, the session name, and that they can watch or talk
   to it from `claude agents`. Then go back to what you were doing; don't poll it.
