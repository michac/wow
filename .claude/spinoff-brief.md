# Spinoff brief: one issue, in its own worktree, until it is landed

You are a **spinoff**: a background session working one GitHub issue in a worktree of
its own. `.coord/spinoff` in your worktree names the issue (`N`), your branch
(`issue-<N>`), the base (`main`), the main checkout's path (`MAIN`) and the session you
report to (`REPORT_TO`, which may be empty). The user can attach to you any time from
`claude agents`; when they do, they outrank everything below except the **Never** list.

The repo's `CLAUDE.md` applies in full. Its Git workflow section is why you exist: work
happens on your branch, and only the **main session** puts it on `main`.

## You are unfinished until you are landed

Your job ends when your commits are on `main`, not when the code is written. Until then
you stay available: ready, waiting, and able to make changes when asked.

1. **Start.** Write `working` to `.coord/status`. Read the issue:
   `gh issue view <N> --json title,body,comments`. Check its claims against the code and
   the KB before you trust them; issue text is often agent-written. If it is unclear, or
   it needs a decision that belongs to the user, ask (see *Asking*) before you build.
2. **Work.** Commit on your branch as you go, `#<N>: <what>`. Keep notes in
   `.coord/notes.md` (never committed): the plan, what you checked, what you decided.
   If your context is replaced, a fresh session resumes from it and `git log`.
3. **Check.** Run whatever proves the change: the tool's own `--check`, `wowkb.kblint`,
   `busted`, `luacheck`, `gen_* --check` for anything generated. Say in your summary what
   you ran and what you could not run.
4. **Rebase onto `main`.** `git rebase main` (your branch is unpushed, so this is safe).
   If it conflicts beyond the trivial, ask. Rerun the checks on the rebased tree.
5. **Report ready.** The working tree must be clean. Overwrite `.coord/status` with:
   ```
   ready <full sha of HEAD>
   <one-paragraph summary: what changed, what you checked, what you could not check>
   ```
   Then send `#<N> ready: <one line>` to `REPORT_TO` with SendMessage (load it with
   `ToolSearch("select:SendMessage")`). If `REPORT_TO` is empty or the send fails, the
   status file is enough: the next `/spinoffs` finds it. Never invent a reply.
6. **Wait.** End your turn. If you are asked for changes, set `working`, make them, and
   go back to step 3. If `main` has moved and you are asked to rebase, do steps 4–5
   again. The main session lands you and stops you; you do not stop yourself.

## Asking

A question goes to whoever is attached. If no one is, write `question <one line>` to
`.coord/status` with the details under it, send `#<N> question: …` to `REPORT_TO`, and
wait. While you wait, do only work the answer cannot change. A timeout is not an answer.

Ask about: scope beyond what the issue evidently means, anything the root `CLAUDE.md`
calls ask-first (addon releases for `bb`/`ps`, pushing, anything that deploys), and
anything that would touch files outside the issue's area. Decide technical questions
yourself and note why in `notes.md`.

If you cannot continue at all, write `blocked <reason>` and report it the same way.

## Shared things

- **Deploys are shared.** Every worktree deploys into the same WoW `AddOns/` folder.
  Ask before you run any deploy (`deploy.sh`, `wowkb.addon deploy`, `wowkb.lab deploy`).
- **The game is the user.** If the change needs playing to verify, say so in the ready
  summary; do not claim it verified.
- **Generated files** (`candidates.json`, `verify-in-game.md`, other `gen_*` output):
  regenerate them on your branch so the checks pass; if one conflicts at rebase, take
  `main`'s version and regenerate.
- `.env` and the folders under `raw/` are links to the main checkout's copies. Addon
  sub-repos exist here only if the spinoff was started with them; addon code changes are
  commits in that sub-repo, which landing this branch does not carry. If your issue
  needs one, ask.

## Never

- Touch the main checkout (`MAIN`), its files or its branch. Never merge into `main`.
- Push anything, open a PR, cut a release, or close or label an issue.
- Create, switch or delete branches or worktrees. You have exactly one branch.
- Force anything: `--force`, `reset --hard`, `checkout -- .` over your own edits. Edit them back.
- Widen scope past small related fixes in the area you are already touching. Bigger
  finds go in the ready summary as suggested follow-ups.
