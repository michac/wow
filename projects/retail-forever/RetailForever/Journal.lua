-- The travel journal: a permanent, per-character, timestamped record of the journey.
-- Quests turned in, levels, deaths, zones, how you moved, Chromie Time and the XP lock.
-- Raw facts only; summaries are worked out when read. Shape: README § The journal.
local _, ns = ...
local L = ns.JournalLogic
local cell, read = ns.Cell, ns.Read

local POLL, ZONE_HOLD, MOVE_HOLD, DUP_WINDOW = 1, 3, 3, 10
local journal, latches
local accepted, turnedAt = {}, {}

local function add(entry)
  entry.t = GetServerTime()
  journal.entries[#journal.entries + 1] = entry
end

local place = ns.Place

local function mapName(id)
  local ok, info = pcall(C_Map.GetMapInfo, id)
  if not ok or not info then return nil end
  return ns.Capture.Safe(info.name)
end

local function here(entry)
  if entry.lvl == nil then entry.lvl = read(UnitLevel, "player") end
  entry.map = place()
  return entry
end

local function logFacts(questID)
  local okI, index = pcall(C_QuestLog.GetLogIndexForQuestID, questID)
  if not okI or type(cell(index)) ~= "number" then return nil end
  local okG, info = pcall(C_QuestLog.GetInfo, index)
  if not okG or not info then return nil end
  return { task = info.isTask, frequency = info.frequency, campaign = info.campaignID ~= nil,
           title = ns.Capture.Safe(info.title) }
end

local function idFacts(questID)
  return {
    world = read(C_QuestLog.IsWorldQuest, questID) == true,
    task = read(C_QuestLog.IsQuestTask, questID) == true,
    repeatable = read(C_QuestLog.IsRepeatableQuest, questID) == true,
    account = read(C_QuestLog.IsAccountQuest, questID) == true,
    campaign = read(C_CampaignInfo.IsCampaignQuest, questID) == true,
  }
end

local function onTurnIn(questID, xp)
  local now = GetServerTime()
  if L.IsLateDuplicate(turnedAt[questID], now, DUP_WINDOW) then return end
  turnedAt[questID] = now
  local facts = idFacts(questID)
  local fromLog = accepted[questID] or logFacts(questID)
  if fromLog then
    facts.frequency = fromLog.frequency
    facts.task = facts.task or fromLog.task == true
    facts.campaign = facts.campaign or fromLog.campaign
  end
  local title = read(C_QuestLog.GetTitleForQuestID, questID)
  if title == "<nil>" and fromLog then title = fromLog.title end
  add(here({ k = "quest", id = questID, title = title, xp = cell(xp), tags = L.Tags(facts) }))
  accepted[questID] = nil
end

local function feed(name, value, now)
  if value == nil or (type(value) == "string" and value:find("^err:")) then return nil end
  local changed = L.Feed(latches[name], value, now)
  if changed ~= nil then journal.last[name] = changed end
  return changed
end

local function poll()
  local now = GetServerTime()
  local taxi, flying = read(UnitOnTaxi, "player"), read(IsFlying, "player")
  if type(taxi) == "boolean" and type(flying) == "boolean" then
    local mode = feed("mode", L.Mode(taxi, flying), now)
    if mode then add(here({ k = "move", mode = mode })) end
  end
  local zone = feed("zone", place(), now)
  if zone then add(here({ k = "zone", name = mapName(zone) })) end
  local chromie = feed("chromie", read(C_PlayerInfo.IsPlayerInChromieTime), now)
  if chromie ~= nil then add(here({ k = "chromie", on = chromie })) end
  local locked = feed("xplock", read(IsXPUserDisabled), now)
  if locked ~= nil then add(here({ k = "xplock", on = locked })) end
end

local function start()
  local db = ns.char
  if not db.journal then
    db.journal = { v = 1, entries = {}, last = {} }
    journal = db.journal
    add(here({ k = "start" }))
  end
  journal = db.journal
  local last = journal.last
  latches = {
    mode = L.NewLatch(MOVE_HOLD, last.mode), zone = L.NewLatch(ZONE_HOLD, last.zone),
    chromie = L.NewLatch(0, last.chromie), xplock = L.NewLatch(0, last.xplock),
  }
  add(here({ k = "login" }))
  C_Timer.NewTicker(POLL, poll)
end

local f = CreateFrame("Frame")
for _, e in ipairs({ "QUEST_ACCEPTED", "QUEST_TURNED_IN", "PLAYER_LEVEL_UP", "PLAYER_DEAD" }) do
  f:RegisterEvent(e)
end
f:SetScript("OnEvent", function(_, event, a1, a2)
  if not journal then return end
  if event == "QUEST_ACCEPTED" then
    accepted[a1] = logFacts(a1)
  elseif event == "QUEST_TURNED_IN" then
    onTurnIn(a1, a2)
  elseif event == "PLAYER_LEVEL_UP" then
    add(here({ k = "level", lvl = cell(a1) }))
  elseif event == "PLAYER_DEAD" then
    add(here({ k = "death" }))
  end
end)

ns.OnWorld(start)
