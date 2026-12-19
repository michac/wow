---
description: Check every addon's capture streams for new data, import any screenshots, and read back what the tape can answer without asking the user anything
argument-hint: "[addon ...] (optional — limits to these short names; default: all six)"
---

# /captures — drain what the addons recorded while you played

The addons record continuously; nothing tells you when they have something.
This is the pull side of that loop, run **on demand**. It answers one question:
*since the last time anyone looked, what did the client tell us?*

Optional filter (may be empty): **$1** — limit to these addon short names;
otherwise check all of them.

⚠ **The point is to ANSWER open questions from the tape, not to print the
tape.** A dump of 2000 capture lines into the transcript is a failure of this
command, not its output. Read them, then say what they settled.

## Step 0 — Freshness, before anything else

SavedVariables flush **only on `/reload` or logout**. If the file predates the
last thing we deployed, there is nothing new and the honest answer is "nothing
yet — you haven't reloaded since."

```bash
ls -l --time-style=+"%Y-%m-%d %H:%M" \
  "/mnt/c/Program Files (x86)/World of Warcraft/_retail_/WTF/Account/"*/SavedVariables/*.lua
```

Compare against the last release/deploy time (`wowkb.addon list`, `git log`).
State the comparison in one line. **Do not proceed to interpret a stale file as
a result** — an absence of new data is a finding, and it is not a bug.

## Step 1 — What streams exist, and how fresh

From `tools/`, per addon (`bb` · `cap` · `cdmp` · `clab` · `ps` · `sg`):

```bash
uv run python -m wowkb.capture <addon> --list
```

It prints each stream's session count, entry count and newest timestamp.
Report it as a small table. An addon with no SavedVariables file yet is
"never run", which is different from "ran and recorded nothing" — say which.

## Step 2 — Import the screenshots

Smart Glo's `probes/Shot.lua` photographs a UI state the first time you open it
under a given build. The JPEGs land in `_retail_/Screenshots/`; the labels that
say *which state* live in the capture ring.

```bash
uv run python -m wowkb.shot --list    # report the pairing, copy nothing
uv run python -m wowkb.shot           # copy matches to raw/shots/<label>.jpg
```

Then **open the files with the Read tool and look at them.** That is the whole
reason this exists — a rendering question ("does the candidate panel clear the
inset", "do ten rows fit") gets answered by looking, not by asking the user.

⚠ The ring holds **6 sessions**. Past six logins the oldest *labels* drop off
while the JPEGs remain, leaving anonymous screenshots. If `--list` reports marks
with no file, or files with no mark, say so — never guess at a pairing.

## Step 3 — Read the behavioural tape against the open questions

For each stream with new entries, flatten and read it:

```bash
uv run python -m wowkb.capture <addon> <stream>     # → raw/<addon>-<stream>.log
```

Then go to the questions it might settle, rather than reading aimlessly:

- **`projects/smart-glo/flight-plan.md`** — the coverage matrix. Per character,
  what the tape gathers by itself. Work down whichever character actually
  played; ignore the rest.
- **`projects/*/backlog.md` → `## Unproven`** — lines claiming something has
  never been seen to work in the client. The tape is exactly what retires one.
- **`knowledge/addon-dev/observations.md`** — where a measured fact goes if the
  tape produced one. It needs a `Drains to: <file> §<section>`.

## Step 4 — Route what you found

A fact the tape measured is **an answer, not an unknown**. Per the
`wow-developer` skill:

- A value we READ → the claim gets rewritten in place, tagged `[client <date>]`.
- A value we LOOKED FOR and did not find → `[searched <date>: <instruments>]`,
  phrased as a miss, listing the instruments by name. Never `[client]`.
- A ClientLab test that answered → `wowkb.lab drain <id>`, then delete the test.
- Something un-routed → `knowledge/_meta/kb-inbox.md`, not a half-fix.

Run `uv run python -m wowkb.kblint` after any `knowledge/addon-dev/` edit.

## Step 5 — Report

Say, in a few lines:

1. Whether there was new data at all, and if not, what has to happen first
   (almost always: play, then `/reload`).
2. What it **settled** — the open item, the character, the claim now provable.
3. What it did **not** settle, and whether that is because the path never ran
   (play a different character) or because the instrument could not see it
   (a better probe is needed — that is a real finding, write it down).

Then ask whether to commit. Do not offer to commit unprompted anywhere else.
