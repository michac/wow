-- Static-analysis config for Retail Forever. Curate this list; do not inline-suppress.
--     luacheck RetailForever/
std = "lua51+wow"

stds.wow = {
  globals = { "RetailForeverDB", "RetailForeverCharDB", "SLASH_RETAILFOREVER1",
              "SLASH_RETAILFOREVER2", "SlashCmdList", "UISpecialFrames" },
  read_globals = {
    "CreateFrame", "DEFAULT_CHAT_FRAME", "InCombatLockdown", "date",
    "GetLFDChoiceOrder", "GetLFGDungeonInfo", "IsLFGDungeonJoinable",
    "RequestLFDPlayerLockInfo", "C_LFGInfo",
    "issecretvalue", "issecrettable",
    "GetBuildInfo", "UnitFactionGroup", "UnitRace", "UnitLevel", "IsXPUserDisabled",
    "GetAchievementInfo", "GetAchievementNumCriteria", "GetAchievementCriteriaInfo",
    "UnitXP", "UnitXPMax", "UnitClass", "GetSubZoneText",
    "GetTime", "GetCVar", "GetCurrentCinematicSummary",
    "GetServerTime", "UnitOnTaxi", "IsFlying", "C_CampaignInfo",
    "C_AddOns", "C_Map", "C_QuestLog", "C_PlayerInfo", "C_ChromieTime", "C_Timer", "Enum",
    "C_ClassTalents", "C_Traits", "C_SpecializationInfo",
    "UIParent", "tinsert", "strtrim",
  },
}

-- Generated prose runs long by design; the generator checks its length.
files["RetailForever/Route.lua"] = { max_line_length = false }
