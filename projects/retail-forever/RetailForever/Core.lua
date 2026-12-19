-- Retail Forever — a storyline-level journey guide through the old world, in
-- expansion order. Design: projects/retail-forever/README.md.
local ADDON, ns = ...

ns.name = ADDON
ns.version = (C_AddOns and C_AddOns.GetAddOnMetadata
  and C_AddOns.GetAddOnMetadata(ADDON, "Version")) or "?"

local PREFIX = "|cffd9b36cRetail Forever|r "

local function secret(v)
  if type(issecretvalue) ~= "function" then return false end
  local ok, s = pcall(issecretvalue, v)
  return ok and s
end

function ns.Print(msg)
  DEFAULT_CHAT_FRAME:AddMessage(PREFIX .. (secret(msg) and "<secret>" or tostring(msg)))
end
function ns.Printf(fmt, ...) ns.Print(string.format(fmt, ...)) end

-- A capture cell: a readable number or boolean stays typed; anything else is its Safe() text.
function ns.Cell(v)
  local s = ns.Capture.Safe(v)
  if s == "<secret>" or s == "<secrettable>" then return s end
  local t = type(v)
  if t == "number" or t == "boolean" then return v end
  return s
end

-- One call, one pcall: the result as a cell, or "err:<message>".
function ns.Read(fn, ...)
  local ok, v = pcall(fn, ...)
  if not ok then return "err:" .. tostring(v) end
  return ns.Cell(v)
end

-- The player's map, lifted out of micro-maps (caves, buildings) to the place around them.
function ns.Place()
  local ok, id = pcall(C_Map.GetBestMapForUnit, "player")
  if not ok or type(ns.Cell(id)) ~= "number" then return nil end
  for _ = 1, 4 do
    local okI, info = pcall(C_Map.GetMapInfo, id)
    if not okI or not info then return id end
    if info.mapType ~= Enum.UIMapType.Micro or not info.parentMapID then return id end
    id = info.parentMapID
  end
  return id
end

-- Hooks other files register to run once the DB exists and the world is loaded.
ns.onWorld = {}
function ns.OnWorld(fn) ns.onWorld[#ns.onWorld + 1] = fn end

local boot = CreateFrame("Frame")
boot:RegisterEvent("ADDON_LOADED")
boot:RegisterEvent("PLAYER_ENTERING_WORLD")
boot:SetScript("OnEvent", function(self, event, arg1)
  if event == "ADDON_LOADED" and arg1 == ADDON then
    RetailForeverDB = RetailForeverDB or {}
    ns.db = RetailForeverDB
    RetailForeverCharDB = RetailForeverCharDB or {}
    ns.char = RetailForeverCharDB
  elseif event == "PLAYER_ENTERING_WORLD" then
    self:UnregisterEvent("PLAYER_ENTERING_WORLD")
    for _, fn in ipairs(ns.onWorld) do
      local ok, err = pcall(fn)
      if not ok then ns.Printf("|cffff4040startup error:|r %s", tostring(err)) end
    end
  end
end)
