-- Journal rules that need no game client: when a polled value counts as changed, how
-- travel is classified, and how a quest's tags are written. Tested under busted.
local _, ns = ...
local L = {}
ns.JournalLogic = L

-- A latch reports a value once it differs from the last one written and has held
-- for `hold` seconds. `written` seeds it, so a reload does not re-report.
function L.NewLatch(hold, written)
  return { hold = hold, written = written }
end

function L.Feed(latch, value, now)
  if value == latch.written then
    latch.cand, latch.since = nil, nil
    return nil
  end
  if value ~= latch.cand then latch.cand, latch.since = value, now end
  if now - latch.since < latch.hold then return nil end
  latch.written, latch.cand, latch.since = value, nil, nil
  return value
end

function L.Mode(onTaxi, flying)
  if onTaxi then return "taxi" end
  if flying then return "fly" end
  return "ground"
end

local TAG_ORDER = { "world", "task", "campaign", "daily", "weekly", "scheduled", "repeatable", "account" }
local FREQUENCY = { [1] = "daily", [2] = "weekly", [3] = "scheduled" }

-- `facts` holds booleans plus `frequency` (Enum.QuestFrequency). Returns "a,b" or nil.
function L.Tags(facts)
  local set = {}
  for k, v in pairs(facts) do
    if v == true then set[k] = true end
  end
  local f = FREQUENCY[facts.frequency]
  if f then set[f] = true end
  local out = {}
  for _, k in ipairs(TAG_ORDER) do
    if set[k] then out[#out + 1] = k end
  end
  if #out == 0 then return nil end
  return table.concat(out, ",")
end

-- The same quest turned in twice within `window` seconds is one turn-in reported late.
function L.IsLateDuplicate(lastAt, now, window)
  return lastAt ~= nil and now - lastAt <= window
end
