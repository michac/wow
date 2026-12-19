-- Slash commands, from one schema table: /rf [<verb>]. Help is generated from the table.
local _, ns = ...

local commands
local function help()
  ns.Print("commands:")
  for _, c in ipairs(commands) do
    local name = "/rf"
    if c.name ~= "" then name = "/rf " .. c.name end
    ns.Printf("  %s  %s", name, c.desc)
  end
end

commands = {
  { name = "", desc = "show or hide the Guide's panel", handler = function() ns.PanelToggle() end },
  { name = "show", desc = "show the panel", handler = function() ns.PanelShow() end },
  { name = "hide", desc = "hide the panel", handler = function() ns.PanelHide() end },
  { name = "greet", desc = "hear the Guide's greeting again", handler = function() ns.PanelShow(true) end },
  { name = "help", desc = "this list", handler = help },
}

local byName = {}
for _, c in ipairs(commands) do byName[c.name] = c end

SLASH_RETAILFOREVER1 = "/rf"
SLASH_RETAILFOREVER2 = "/retailforever"
SlashCmdList.RETAILFOREVER = function(msg)
  local verb = strtrim(msg or ""):lower()
  local c = byName[verb]
  if not c then
    ns.Printf("no command '%s'.", verb)
    help()
    return
  end
  c.handler()
end
