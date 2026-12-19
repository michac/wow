-- busted tests/   (from projects/retail-forever)
local ns = {}
assert(loadfile("RetailForever/JournalLogic.lua"))("RetailForever", ns)
local L = ns.JournalLogic

describe("latch", function()
  it("reports nothing while the value matches what was written", function()
    local l = L.NewLatch(3, "ground")
    assert.is_nil(L.Feed(l, "ground", 100))
  end)

  it("reports a change only after it has held", function()
    local l = L.NewLatch(3, "ground")
    assert.is_nil(L.Feed(l, "fly", 100))
    assert.is_nil(L.Feed(l, "fly", 102))
    assert.equal("fly", L.Feed(l, "fly", 103))
    assert.is_nil(L.Feed(l, "fly", 104))
  end)

  it("forgets a change that flips back before it holds", function()
    local l = L.NewLatch(3, "ground")
    L.Feed(l, "fly", 100)
    assert.is_nil(L.Feed(l, "ground", 101))
    assert.is_nil(L.Feed(l, "fly", 102))
    assert.is_nil(L.Feed(l, "fly", 104))
    assert.equal("fly", L.Feed(l, "fly", 105))
  end)

  it("restarts the clock when a different new value appears", function()
    local l = L.NewLatch(3, 52)
    L.Feed(l, 49, 100)
    L.Feed(l, 47, 102)
    assert.is_nil(L.Feed(l, 47, 104))
    assert.equal(47, L.Feed(l, 47, 105))
  end)

  it("with no hold reports at once, including false", function()
    local l = L.NewLatch(0, true)
    assert.equal(false, L.Feed(l, false, 100))
  end)

  it("with nothing written yet reports the first value", function()
    local l = L.NewLatch(0, nil)
    assert.equal(false, L.Feed(l, false, 100))
  end)
end)

describe("mode", function()
  it("ranks taxi over flying over ground", function()
    assert.equal("taxi", L.Mode(true, true))
    assert.equal("fly", L.Mode(false, true))
    assert.equal("ground", L.Mode(false, false))
  end)
end)

describe("tags", function()
  it("is nil for an ordinary quest", function()
    assert.is_nil(L.Tags({ world = false, task = false, frequency = 0 }))
  end)

  it("lists set flags in a fixed order, frequency by name", function()
    assert.equal("world,task,daily",
      L.Tags({ task = true, world = true, frequency = 1, campaign = false }))
    assert.equal("campaign,weekly,account",
      L.Tags({ account = true, campaign = true, frequency = 2 }))
  end)

  it("ignores values that are not true", function()
    assert.is_nil(L.Tags({ world = "<secret>", task = 1 }))
  end)
end)

describe("late duplicate", function()
  it("treats a repeat within the window as the same turn-in", function()
    assert.is_true(L.IsLateDuplicate(100, 105, 10))
    assert.is_false(L.IsLateDuplicate(100, 111, 10))
    assert.is_false(L.IsLateDuplicate(nil, 100, 10))
  end)
end)
