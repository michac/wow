-- Journey rules that need no game client: which chapter the panel shows, how far through
-- it the character is, and the status line. `isDone(questID)` answers true, false, or nil
-- when the game would not say. Tested under busted.
local _, ns = ...
local L = {}
ns.JourneyLogic = L

-- Each part covers the quests after the previous part's last one, up to its own `last`.
-- A part is done when its last quest is; `have` counts the quests done along the way.
function L.Parts(chapter, isDone)
  local out, first = {}, 1
  for _, part in ipairs(chapter.parts) do
    local have, unknown = 0, 0
    for i = first, part.last do
      local d = isDone(chapter.quests[i])
      if d == true then
        have = have + 1
      elseif d == nil then
        unknown = unknown + 1
      end
    end
    out[#out + 1] = { name = part.name, done = isDone(chapter.quests[part.last]),
                      have = have, total = part.last - first + 1, unknown = unknown }
    first = part.last + 1
  end
  return out
end

-- true when every part is done; nil when the game would not say for one of them.
function L.ChapterDone(chapter, isDone)
  local result = true
  for _, part in ipairs(chapter.parts) do
    local d = isDone(chapter.quests[part.last])
    if d == false then return false end
    if d == nil then result = nil end
  end
  return result
end

-- The chapter to show and why: "here" (you are in it), "next" (the first one not done),
-- or "end" (every chapter written so far is done).
function L.Pick(route, mapID, isDone)
  for _, id in ipairs(route.order) do
    if route.chapters[id].map == mapID then return route.chapters[id], "here" end
  end
  for _, id in ipairs(route.order) do
    if L.ChapterDone(route.chapters[id], isDone) ~= true then return route.chapters[id], "next" end
  end
  return route.chapters[route.order[#route.order]], "end"
end

local function word(v, yes, no)
  if v == true then return yes end
  if v == false then return no end
  return "?"
end

-- s = { level, stop, locked, chromie }; a value the game would not give is shown as "?".
function L.StatusLine(s)
  local level = "?"
  if type(s.level) == "number" then level = tostring(s.level) end
  local parts = { "Level " .. level .. " of " .. tostring(s.stop),
                  word(s.locked, "XP locked", "XP on"),
                  word(s.chromie, "in Chromie Time", "not in Chromie Time") }
  return table.concat(parts, ", ")
end
