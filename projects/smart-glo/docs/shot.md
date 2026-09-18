# The screenshot probe — why it rides instead of driving

`SmartGlo/probes/Shot.lua` exists so that a rendering question gets *answered* instead of
*asked*.

## The problem it removes

The agent that writes this addon cannot see it run. Every question about pixels — does the
candidate panel clear the dialog's inset, do ten rows fit on screen, does `MinimalScrollBar`
appear on a long report — used to be written into `flight-plan.md` and left for the person at
the keyboard to log in, look at, and describe in prose.

That queue grows every time the agent builds something and drains only as fast as one human
plays. It converts the agent's speed into a tax on the one resource that does not scale. At the
point this probe was written the flight plan held four sessions and **none had ever been flown**.

`Screenshot()` collapses it: the file lands in `_retail_/Screenshots/` and an agent opens it.

## Two design decisions

**It is not a tour.** The first design drove the dialog through a scripted sequence of states
and shot each one. That is the same mistake in better clothes — it seizes the screen, opens
windows nobody asked for, and has to put everything back. Instead `Shot.Once` is called from the
show paths that already exist. The person opens what they feel like opening; a state they never
visit is never photographed, which is the right outcome, because it was never in their way.

**Dedup is the design, not an optimisation.** A label is shot **once per build**. Without that
it fires on every dialog open forever — a screen flash and a megabyte of JPEG every time someone
edits a rule, an addon that punishes you for using it. The ledger is keyed on `version..label`
and lives in SavedVariables, so a fresh build re-arms every state and a build already
photographed is silent. `Shot.Rearm()` covers a look that changed without a version bump.

Net cost to the player: at most a handful of shots per build, each a side effect of something
they chose to open, and zero on every later login.

## Reading them back

`wowkb.shot` matches each capture line's stamp against
`Screenshots/WoWScrnShot_MMDDYY_HHMMSS.jpg` and copies the hits to `raw/shots/<label>.jpg`.
One-second slack is enough because nothing else fires in the same second.

⚠ **Two latencies are real and neither is a bug.** A state is only photographed if the player
happens to open it, and nothing reaches disk until `/reload` or logout. So a build can sit partly
unphotographed for a while. That is the trade this makes deliberately: it replaces a blocking
question with a wait, and the wait costs the player nothing.

## The client facts

`Screenshot()` is a plain unprotected global and needs no guard — see
`knowledge/addon-dev/api-events-and-discovery.md`, which owns that claim. The in-combat guard in
`Allowed()` is ours, not the API's: a shot mid-pull is a stutter and a picture of a health bar,
and every state this photographs is one you reach standing still.
