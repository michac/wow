-- The Guide's panel: the current chapter's intro or History, its parts and progress, and
-- the status line. Text comes from Route.lua; progress is read live from quest completion.
local _, ns = ...
local J = ns.JourneyLogic
local read = ns.Read

local WIDTH, PAD, TEXT_W = 380, 16, 348
local GREY, GREEN = "|cff9d9d9d", "|cff40c040"
local panel, mode

local function isDone(questID)
  local v = read(C_QuestLog.IsQuestFlaggedCompleted, questID)
  if v == true or v == false then return v end
  return nil
end

local function domain(url)
  return url:match("^https://([^/]+)") or url
end

local function historyText(chapter)
  local lines = {}
  for _, h in ipairs(chapter.history) do
    lines[#lines + 1] = h.text .. "  " .. GREY .. "(" .. domain(h.source) .. ")|r"
  end
  if #lines == 0 then return GREY .. "No history written for this zone yet.|r" end
  return table.concat(lines, "\n\n")
end

local function partsText(chapter)
  local lines = {}
  for _, p in ipairs(J.Parts(chapter, isDone)) do
    local count = string.format("%d of %d quests", p.have, p.total)
    if p.unknown > 0 then count = count .. string.format(", %d unanswered", p.unknown) end
    if p.done == true then
      lines[#lines + 1] = GREEN .. "Done|r  " .. p.name .. "  " .. GREY .. count .. "|r"
    elseif p.done == false then
      lines[#lines + 1] = p.name .. "  " .. GREY .. count .. "|r"
    else
      lines[#lines + 1] = p.name .. "  " .. GREY .. "the game would not say|r"
    end
  end
  return table.concat(lines, "\n")
end

local WHERE = { here = "You are here.", next = "Next on the road.",
                ["end"] = "The road is written this far, and no further yet." }

local function nextText(chapter, why)
  if why ~= "here" or J.ChapterDone(chapter, isDone) ~= true then return nil end
  local nxt
  if chapter.next then nxt = ns.Route.chapters[chapter.next] end
  if nxt then return GREEN .. "Chapter done.|r Next: " .. nxt.name .. "." end
  return GREEN .. "Chapter done.|r The road beyond here isn't written yet."
end

local function status(chapter)
  local stop = ns.Route.expansions[chapter.expansion].stop
  return J.StatusLine({ level = read(UnitLevel, "player"), stop = stop,
                        locked = read(IsXPUserDisabled),
                        chromie = read(C_PlayerInfo.IsPlayerInChromieTime) })
end

local function fill(heading, where, body, parts, foot, button)
  panel.heading:SetText(heading)
  panel.where:SetText(where or "")
  panel.body:SetText(body or "")
  panel.parts:SetText(parts or "")
  panel.foot:SetText(foot or "")
  panel.button:SetText(button)
  local h = 34
  for _, fs in ipairs({ panel.heading, panel.where, panel.body, panel.parts, panel.foot }) do
    h = h + fs:GetStringHeight() + 8
  end
  panel:SetHeight(h + panel.button:GetHeight() + PAD + 8)
end

function ns.PanelRefresh()
  if not panel or not panel:IsShown() then return end
  local faction = read(UnitFactionGroup, "player")
  if faction ~= ns.Route.faction then
    fill("The Guide", nil, "This road is written for the " .. ns.Route.faction ..
      ". Yours (" .. tostring(faction) .. ") isn't written yet.", nil, nil, "Close")
    return
  end
  if mode == "greet" then
    fill("The Guide", nil, ns.Route.guide.greeting, nil, nil, "Very well")
    return
  end
  local chapter, why = J.Pick(ns.Route, ns.Place(), isDone)
  local body = chapter.intro
  local button = "History"
  if mode == "history" then
    body, button = historyText(chapter), "The Guide"
  end
  local foot = status(chapter)
  local after = nextText(chapter, why)
  if after then foot = after .. "\n" .. foot end
  fill(chapter.name, WHERE[why], body, partsText(chapter), foot, button)
end

local function onButton()
  if mode == "greet" then
    ns.char.met = true
    mode = "intro"
  elseif mode == "history" then
    mode = "intro"
  elseif read(UnitFactionGroup, "player") ~= ns.Route.faction then
    panel:Hide()
    return
  else
    mode = "history"
  end
  ns.PanelRefresh()
end

local function text(font, anchor, gap)
  local fs = panel:CreateFontString(nil, "OVERLAY", font)
  fs:SetWidth(TEXT_W)
  fs:SetJustifyH("LEFT")
  fs:SetPoint("TOPLEFT", anchor, "BOTTOMLEFT", 0, -gap)
  return fs
end

local function savePosition()
  local point, _, relPoint, x, y = panel:GetPoint(1)
  ns.db.panel = { point = point, relPoint = relPoint, x = x, y = y }
end

local function build()
  panel = CreateFrame("Frame", "RetailForeverPanel", UIParent, "BasicFrameTemplateWithInset")
  panel:SetSize(WIDTH, 200)
  panel:SetClampedToScreen(true)
  panel:SetMovable(true)
  panel:EnableMouse(true)
  panel:RegisterForDrag("LeftButton")
  panel:SetScript("OnDragStart", function(self) self:StartMoving() end)
  panel:SetScript("OnDragStop", function(self)
    self:StopMovingOrSizing()
    savePosition()
  end)
  local pos = ns.db.panel
  if pos then
    panel:SetPoint(pos.point, UIParent, pos.relPoint, pos.x, pos.y)
  else
    panel:SetPoint("TOPLEFT", UIParent, "TOPLEFT", 40, -160)
  end
  panel.TitleText:SetText("Retail Forever")

  panel.heading = panel:CreateFontString(nil, "OVERLAY", "GameFontNormalLarge")
  panel.heading:SetWidth(TEXT_W)
  panel.heading:SetJustifyH("LEFT")
  panel.heading:SetPoint("TOPLEFT", panel, "TOPLEFT", PAD, -34)
  panel.where = text("GameFontDisableSmall", panel.heading, 4)
  panel.body = text("GameFontHighlight", panel.where, 8)
  panel.parts = text("GameFontHighlightSmall", panel.body, 12)
  panel.foot = text("GameFontDisableSmall", panel.parts, 12)

  panel.button = CreateFrame("Button", nil, panel, "UIPanelButtonTemplate")
  panel.button:SetSize(110, 22)
  panel.button:SetPoint("BOTTOMRIGHT", panel, "BOTTOMRIGHT", -PAD, PAD)
  panel.button:SetScript("OnClick", onButton)

  panel:SetScript("OnShow", function(self)
    ns.PanelRefresh()
    self.ticker = C_Timer.NewTicker(2, ns.PanelRefresh)
  end)
  panel:SetScript("OnHide", function(self)
    if self.ticker then self.ticker:Cancel() end
    self.ticker = nil
  end)
  tinsert(UISpecialFrames, panel:GetName())
  panel:Hide()
end

function ns.PanelShow(greet)
  if not panel then build() end
  if greet or not ns.char.met then
    mode = "greet"
  elseif mode ~= "history" then
    mode = "intro"
  end
  panel:Show()
  ns.PanelRefresh()
end

function ns.PanelHide()
  if panel then panel:Hide() end
end

function ns.PanelToggle()
  if panel and panel:IsShown() then
    panel:Hide()
  else
    ns.PanelShow()
  end
end

local events = CreateFrame("Frame")
for _, e in ipairs({ "QUEST_TURNED_IN", "ZONE_CHANGED_NEW_AREA", "PLAYER_LEVEL_UP", "PLAYER_LOGOUT" }) do
  events:RegisterEvent(e)
end
events:SetScript("OnEvent", function(_, event)
  if event == "PLAYER_LOGOUT" then
    if panel then ns.char.panelOpen = panel:IsShown() end
    return
  end
  ns.PanelRefresh()
end)

ns.OnWorld(function()
  if ns.char.panelOpen ~= false then ns.PanelShow() end
end)
