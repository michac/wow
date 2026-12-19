---
description: List spinoffs, review the ready ones, land them on main when the user says so, and sweep finished ones away
argument-hint: "[land <n> | cleanup <n> | sweep] (optional — default: status and review)"
---

# /spinoffs — the main session's side of a spinoff

Optional action: **$ARGUMENTS**

Spinoffs (`/spinoff`) work in their own worktrees and never touch `main`. **Landing is
this session's job**, because only this session knows the main checkout's state. A
`#<n> ready` message from a spinoff means the same as running this command.

1. **Status.** From `tools/`: `python3 -m wowkb.spinoff status`. It lists every spinoff
   with its state (`starting` / `working` / `question` / `blocked` / `ready <sha>`),
   commits ahead of `main`, session state, and flags (needs rebase, already in main,
   uncommitted changes). Show the user a short version.
2. **Questions and blocks.** For each `question` or `blocked`, show the user the spinoff's
   question. Answer technical ones yourself with SendMessage to `wow-<n>`; anything the
   root `CLAUDE.md` calls ask-first goes to the user.
3. **Review each `ready` one before offering it.** Verify, don't relay:
   - `git log --oneline main..issue-<n>` and `git diff main...issue-<n>`: does the diff do
     what the issue asks, and nothing it doesn't? Read it.
   - Rerun the cheapest check that covers it (the relevant `--check`, `kblint`, a test).
   - Does it touch files this session has uncommitted edits in? Say so.
   - Will it conflict with another ready spinoff? Name the shared files and pick an order.

   Then give the user, per spinoff: the issue and title, a one-line summary **from the
   diff**, what was and wasn't checked (including "needs playing"), and your recommendation.
4. **Land, on the user's say-so** (never without it): `python3 -m wowkb.spinoff land <n>`.
   It checks the status file names the branch head, fast-forwards `main`
   (`merge --ff-only`), closes the issue, stops the session, archives its notes to
   `.coord/spinoffs/<n>/`, and removes the worktree and branch.
   - **Exit 2** means `main` moved since the spinoff rebased. SendMessage `wow-<n>`:
     *"main has moved: rebase onto main, rerun your checks, report ready again."* Wait.
   - **Fast-forward refused** means uncommitted changes in this checkout overlap the
     merge. Tell the user; don't stash or force.
   - Changes wanted instead? Send them to `wow-<n>` and wait for the next ready.
   Landing does **not** push. Pushing stays a separate ask, with the addons as CLAUDE.md
   says.
5. **Sweep.** `python3 -m wowkb.spinoff sweep` cleans up any spinoff whose branch is
   already in `main`. `cleanup <n>` drops one without merging; `--force` discards its
   work, so only on the user's explicit say-so.
