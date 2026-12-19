--@probe
-- question:  what is each race's opening narration, word for word? Records the subtitles
--            of any cinematic. Fly per race: `/run OpeningCinematic()` replays it.
--            Does SHOW_SUBTITLE fire with the subtitle option off? Note the cvar below.
-- opened:    2026-12-17
-- expires:   2027-01-15
-- lands-in:  projects/retail-forever/route/ (lore notes for the starting chapters)
--@endprobe
local _, ns = ...
local cell, read = ns.Cell, ns.Read

local cine = ns.Capture.Open("cinematic", { sessions = 20, cap = 2000 })
local started, lines = nil, 0

local function stamp(kind, row)
  row.kind = kind
  if started then row.t = math.floor((GetTime() - started) * 10 + 0.5) / 10 end
  cine:Row(row)
end

local f = CreateFrame("Frame")
for _, e in ipairs({ "CINEMATIC_START", "CINEMATIC_STOP", "PLAY_MOVIE", "SHOW_SUBTITLE" }) do
  f:RegisterEvent(e)
end
f:SetScript("OnEvent", function(_, event, a1, a2)
  if event == "CINEMATIC_START" then
    started, lines = GetTime(), 0
    local _, race = UnitRace("player")
    stamp("start", { race = cell(race), canCancel = cell(a1),
      summary = read(GetCurrentCinematicSummary),
      subtitleCvar = read(GetCVar, "movieSubtitle") })
  elseif event == "PLAY_MOVIE" then
    stamp("movie", { movie = cell(a1) })
  elseif event == "SHOW_SUBTITLE" then
    lines = lines + 1
    stamp("line", { text = ns.Capture.Safe(a1), sender = ns.Capture.Safe(a2) })
  elseif event == "CINEMATIC_STOP" then
    stamp("stop", { lines = lines })
    started = nil
    ns.Printf("cinematic: %d subtitle lines recorded. |cffffffff/reload|r to save them.", lines)
  end
end)
