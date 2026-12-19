--@probe
-- question:  in Chromie Time with XP locked, what level bands do zones report, and does
--            the lock hold there? Which dungeons does the finder offer, in and out of
--            Chromie Time, and at what levels? Fly on the human warrior, now and at 30.
-- opened:    2026-12-17
-- expires:   2027-02-28
-- lands-in:  knowledge/systems/zone-scaling.md, knowledge/systems/leveling-notes.md,
--            knowledge/systems/old-dungeons.md
--@endprobe
local _, ns = ...

local scan = ns.Capture.Open("zonescan", { sessions = 4, cap = 30000 })
local COSMIC = 946
local PER_TICK = 40
local LFG_MAX_ID = 4000
local LFG_PER_TICK = 200

local cell = ns.Cell

local continentCache = {}
local function continentOf(mapID)
  if continentCache[mapID] then return continentCache[mapID] end
  local id, hops, name = mapID, 0, "?"
  while id and id ~= 0 and hops < 12 do
    local ok, info = pcall(C_Map.GetMapInfo, id)
    if not ok then name = "err:" .. tostring(info); break end
    if not info then break end
    if info.mapType == Enum.UIMapType.Continent then name = ns.Capture.Safe(info.name); break end
    id, hops = info.parentMapID, hops + 1
  end
  continentCache[mapID] = name
  return name
end

local function chapters(mapID, achID)
  local okN, n = pcall(GetAchievementNumCriteria, achID)
  if not okN then return "err:" .. tostring(n) end
  if type(n) ~= "number" then return cell(n) end
  for i = 1, n do
    local ok, text, ctype, done, qty, req, _, flags, asset =
      pcall(GetAchievementCriteriaInfo, achID, i)
    if ok then
      scan:Row({ kind = "chapter", map = mapID, ach = achID, i = i,
        text = ns.Capture.Safe(text), ctype = cell(ctype), done = cell(done),
        qty = cell(qty), req = cell(req), flags = cell(flags), asset = cell(asset) })
    else
      scan:Row({ kind = "chapter", map = mapID, ach = achID, i = i, err = tostring(text) })
    end
  end
  return n
end

local function zoneRow(info)
  local id = info.mapID
  local row = { kind = "zone", map = id, name = ns.Capture.Safe(info.name),
    parent = cell(info.parentMapID), continent = continentOf(id) }

  local okL, lo, hi = pcall(C_Map.GetMapLevels, id)
  if not okL then row.levels = "err:" .. tostring(lo)
  elseif lo == nil then row.levels = "none"
  else row.min, row.max = cell(lo), cell(hi) end

  local okS, ach, storyMap = pcall(C_QuestLog.GetZoneStoryInfo, id)
  if not okS then row.story = "err:" .. tostring(ach)
  elseif ach == nil then row.story = "none"
  else
    row.ach, row.storyMap = cell(ach), cell(storyMap)
    if type(row.ach) == "number" then
      local okA, _, achName, _, completed = pcall(GetAchievementInfo, row.ach)
      if okA then
        row.achName, row.achDone = ns.Capture.Safe(achName), cell(completed)
      else
        row.achName = "err:" .. tostring(achName)
      end
      row.chapters = chapters(id, row.ach)
    end
  end
  scan:Row(row)
  return row.ach ~= nil
end

local function stampMeta()
  local _, build = GetBuildInfo()
  local _, race = UnitRace("player")
  scan:Meta("build", build)
  scan:Meta("faction", UnitFactionGroup("player"))
  scan:Meta("race", race)
  scan:Meta("level", UnitLevel("player"))
  scan:Meta("chromie", C_PlayerInfo.IsPlayerInChromieTime())
  scan:Meta("xpLocked", IsXPUserDisabled())
  local okE, canEnter = pcall(C_PlayerInfo.CanPlayerEnterChromieTime)
  if okE then scan:Meta("canEnterChromie", cell(canEnter))
  else scan:Meta("canEnterChromie", "err:" .. tostring(canEnter)) end
  scan:Meta("complete", "no")
end

local function timelines()
  local ok, opts = pcall(C_ChromieTime.GetChromieTimeExpansionOptions)
  if not ok then scan:Row({ kind = "timeline", err = tostring(opts) }); return end
  if type(opts) ~= "table" then scan:Row({ kind = "timeline", none = cell(opts) }); return end
  if #opts == 0 then scan:Row({ kind = "timeline", none = "empty" }) end
  for _, o in ipairs(opts) do
    scan:Row({ kind = "timeline", id = cell(o.id), name = ns.Capture.Safe(o.name),
      alreadyOn = cell(o.alreadyOn), completed = cell(o.completed),
      recommended = cell(o.recommended) })
  end
end

local LFG = { "name", "typeID", "subtypeID", "minLevel", "maxLevel", "recLevel", "minRecLevel",
  "maxRecLevel", "expansionLevel", "groupID", "texture", "difficulty", "maxPlayers",
  "description", "isHoliday", "bonusRepAmount", "minPlayers", "isTimewalker", "mapName",
  "minGear", "isScalingDungeon" }
local KEEP = { name = true, typeID = true, subtypeID = true, minLevel = true, maxLevel = true,
  minRecLevel = true, maxRecLevel = true, expansionLevel = true, difficulty = true,
  isTimewalker = true, isScalingDungeon = true }

local function lockList()
  local ok, states = pcall(C_LFGInfo.GetLFDLockStates)
  if not ok then scan:Meta("lockList", "err:" .. tostring(states)); return {} end
  if type(states) ~= "table" then scan:Meta("lockList", cell(states)); return {} end
  local list = {}
  for _, lock in ipairs(states) do list[lock.lfgID] = lock end
  scan:Meta("lockList", #states)
  return list
end

local function offeredSet()
  local ok, order = pcall(GetLFDChoiceOrder)
  if not ok then scan:Meta("choiceOrder", "err:" .. tostring(order)); return {} end
  if type(order) ~= "table" then scan:Meta("choiceOrder", cell(order)); return {} end
  local set = {}
  for pos, id in ipairs(order) do set[id] = pos end
  scan:Meta("choiceOrder", #order)
  return set
end

local function dungeonRow(id, offered, locks)
  local r = { pcall(GetLFGDungeonInfo, id) }
  if not r[1] then scan:Row({ kind = "lfg", id = id, err = tostring(r[2]) }); return end
  if r[2] == nil or r[14] ~= 5 then return end
  local row = { kind = "lfg", id = id, offered = offered[id] or false }
  for i, key in ipairs(LFG) do
    if key == "name" then row.name = ns.Capture.Safe(r[i + 1])
    elseif KEEP[key] then row[key] = cell(r[i + 1]) end
  end
  local okJ, all, forPlayer, hide = pcall(IsLFGDungeonJoinable, id)
  if okJ then row.joinAll, row.joinMe, row.hideIfNot = cell(all), cell(forPlayer), cell(hide)
  else row.joinErr = tostring(all) end
  local okF, follower = pcall(C_LFGInfo.IsLFGFollowerDungeon, id)
  if okF then row.follower = cell(follower) else row.followerErr = tostring(follower) end
  local lock = locks[id]
  if type(lock) == "table" then row.lock, row.lockHide = cell(lock.reason), cell(lock.hideEntry) end
  scan:Row(row)
end

local function dungeons(done)
  local offered, locks = offeredSet(), lockList()
  local id = 0
  local function step()
    if InCombatLockdown() then return C_Timer.After(2, step) end
    for _ = 1, LFG_PER_TICK do
      id = id + 1
      if id > LFG_MAX_ID then scan:Meta("lfgScanned", LFG_MAX_ID); return done() end
      dungeonRow(id, offered, locks)
    end
    C_Timer.After(0, step)
  end
  step()
end

local function afterLocks(fn)
  local waiter, fired = CreateFrame("Frame"), false
  local function go(why)
    if fired then return end
    fired = true
    waiter:UnregisterAllEvents()
    scan:Meta("lockWait", why)
    fn()
  end
  waiter:RegisterEvent("LFG_LOCK_INFO_RECEIVED")
  waiter:SetScript("OnEvent", function() go("event") end)
  local ok, err = pcall(RequestLFDPlayerLockInfo)
  if not ok then scan:Meta("lockRequest", "err:" .. tostring(err)) end
  C_Timer.After(10, function() go("timeout") end)
end

local function run()
  local ok, zones = pcall(C_Map.GetMapChildrenInfo, COSMIC, Enum.UIMapType.Zone, true)
  if not ok or type(zones) ~= "table" then
    scan:Meta("complete", "failed: " .. (ok and "no zone list" or tostring(zones)))
    ns.Print("zone scan failed — nothing to save.")
    return
  end
  stampMeta()
  timelines()

  local seen, list = {}, {}
  for _, info in ipairs(zones) do
    if not seen[info.mapID] then seen[info.mapID] = true; list[#list + 1] = info end
  end

  local i, stories = 0, 0
  local function step()
    if InCombatLockdown() then return C_Timer.After(2, step) end
    for _ = 1, PER_TICK do
      i = i + 1
      local info = list[i]
      if not info then
        scan:Meta("zones", #list)
        scan:Meta("stories", stories)
        return afterLocks(function()
          dungeons(function()
            scan:Meta("complete", "yes")
            ns.Printf("zone scan: %d zones, %d with a storyline, dungeons read. |cffffffff/reload|r to save it.",
              #list, stories)
          end)
        end)
      end
      if zoneRow(info) then stories = stories + 1 end
    end
    C_Timer.After(0, step)
  end
  step()
end

ns.OnWorld(function() C_Timer.After(3, run) end)
