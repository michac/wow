-- busted tests/   (from projects/retail-forever)
local ns = {}
assert(loadfile("RetailForever/JourneyLogic.lua"))("RetailForever", ns)
local L = ns.JourneyLogic

local function doneSet(ids)
  local set = {}
  for _, id in ipairs(ids) do set[id] = true end
  return function(q) return set[q] == true end
end

local westfall = { map = 52, quests = { 1, 2, 3, 4, 5, 6 },
                   parts = { { name = "A", last = 2 }, { name = "B", last = 5 }, { name = "C", last = 6 } } }
local elwynn = { map = 37, quests = { 10, 11, 12 }, parts = { { name = "Elwynn", last = 3 } } }
local route = { order = { "elwynn", "westfall" }, chapters = { elwynn = elwynn, westfall = westfall } }

describe("parts", function()
  it("splits the quest line at each part's last quest", function()
    local p = L.Parts(westfall, doneSet({ 1, 2, 3 }))
    assert.same({ name = "A", done = true, have = 2, total = 2, unknown = 0 }, p[1])
    assert.same({ name = "B", done = false, have = 1, total = 3, unknown = 0 }, p[2])
    assert.same({ name = "C", done = false, have = 0, total = 1, unknown = 0 }, p[3])
  end)

  it("counts a part done by its last quest even when side quests were skipped", function()
    local p = L.Parts(westfall, doneSet({ 2 }))
    assert.is_true(p[1].done)
    assert.equal(1, p[1].have)
  end)

  it("keeps an unanswered quest apart from an undone one", function()
    local p = L.Parts(elwynn, function(q) if q == 11 then return nil end return false end)
    assert.equal(1, p[1].unknown)
    assert.equal(0, p[1].have)
  end)
end)

describe("chapter done", function()
  it("needs every part's last quest", function()
    assert.is_true(L.ChapterDone(westfall, doneSet({ 2, 5, 6 })))
    assert.is_false(L.ChapterDone(westfall, doneSet({ 2, 6 })))
  end)

  it("is nil when the game would not answer and nothing is known undone", function()
    assert.is_nil(L.ChapterDone(elwynn, function() return nil end))
  end)
end)

describe("pick", function()
  it("shows the chapter you are standing in", function()
    local c, why = L.Pick(route, 52, doneSet({}))
    assert.equal(westfall, c)
    assert.equal("here", why)
  end)

  it("off the route, shows the first chapter not done", function()
    local c, why = L.Pick(route, 84, doneSet({ 12 }))
    assert.equal(westfall, c)
    assert.equal("next", why)
  end)

  it("treats an unanswered chapter as not done", function()
    local c = L.Pick(route, 84, function() return nil end)
    assert.equal(elwynn, c)
  end)

  it("when everything is done, shows the last chapter", function()
    local c, why = L.Pick(route, 84, doneSet({ 12, 2, 5, 6 }))
    assert.equal(westfall, c)
    assert.equal("end", why)
  end)
end)

describe("status line", function()
  it("reads level, stop, lock and timeline", function()
    assert.equal("Level 10 of 30, XP on, not in Chromie Time",
      L.StatusLine({ level = 10, stop = 30, locked = false, chromie = false }))
    assert.equal("Level 30 of 30, XP locked, in Chromie Time",
      L.StatusLine({ level = 30, stop = 30, locked = true, chromie = true }))
  end)

  it("shows ? for a value the game would not give", function()
    assert.equal("Level ? of 30, ?, ?",
      L.StatusLine({ level = "<secret>", stop = 30, locked = "err:x", chromie = nil }))
  end)
end)
