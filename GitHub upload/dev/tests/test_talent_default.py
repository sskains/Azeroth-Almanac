"""Talent Planner: a character's default build (2026-12-04). Picked from the Builds menu; the Planner opens on
it each time the Talents window is opened, unless there's an unsaved plan on it.
Driven through the real tab, toolbar buttons and menu on a stubbed Talents window.
Run: python3 dev/tests/test_talent_default.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from harness import Player, ALL_FILES

FAILS = []
def check(cond, what):
    print(("  ok   " if cond else "  FAIL ") + what)
    if not cond:
        FAILS.append(what)

p = Player("Alice", files=ALL_FILES, cls="MAGE")
p.lua("""
CLASS = "MAGE"
UnitClass = function() return CLASS, CLASS, 8 end
-- every frame's latest SetText, to find the toolbar's buttons and the status line
TEXTS = {}
local make = CreateFrame
CreateFrame = function(...)
  local f = make(...)
  f.SetText = function(self, t) self._label = t TEXTS[t] = self end
  f.Init = function(self, _, t) TEXTS[t] = self end   -- (the tab template's)
  f.SetShown = function(self, v)
    local was = self._shown
    self._shown = v and true or false
    if self._shown and not was and self._scripts.OnShow then self._scripts.OnShow(self) end
  end
  local fs = f.CreateFontString
  f.CreateFontString = function(self, ...)
    local s = fs(self, ...)
    s.SetText = function(me, t) me._label = t if type(t) == "string" and t:find("points") and t:find(" / ") then STATUS = t end end
    return s
  end
  return f
end
-- a context menu that records its entries: MENU[label] = { click, sub = { label = click } }
MenuUtil = { CreateContextMenu = function(_, gen)
  MENU = {}
  local root = { CreateTitle = function() end, CreateDivider = function() end }
  function root:CreateButton(label, fn)
    local e = { click = fn, sub = {} }
    MENU[label] = e
    return { CreateButton = function(_, l, f) e.sub[l] = f end }
  end
  gen(nil, root)
end }
local talents = CreateFrame("Frame")
talents.TabSystem = CreateFrame("Frame")
talents.TabSystem.tabs = {}
talents.ButtonsParent, talents.ClassBackground = CreateFrame("Frame"), CreateFrame("Frame")
PlayerSpellsFrame = CreateFrame("Frame")
PlayerSpellsFrame.TalentsFrame = talents
talents.GetFrameLevel = function() return 1 end
T = talents

AzerothAlmanacDB = false FireEvent("ADDON_LOADED", "AzerothAlmanac")
local TL, TP = A.QoL.TalentPlannerLogic, A.QoL.TalentPlanner
db = AzerothAlmanacDB.qol.talentPlanner
TL.CurrentBuild = function() return nil end
TL.ReadGameTrees = function() return {} end
-- two mage builds, saved as the Planner saves them
local function Saved(name, t, n)
  local b = TL.NewBuild("MAGE")
  while TL.TreePoints(b, t) < n do
    local did
    for i in ipairs(TL.Tree(b, t).talents) do if TL.TreePoints(b, t) < n and TL.Add(b, t, i, 51) then did = true end end
    if not did then break end
  end
  local o = {} for k, s in ipairs(b.order) do o[k] = s[1] .. ":" .. s[2] end
  return { name = name, code = TL.Code(b), order = table.concat(o, ","), data = TL.DATA_BUILD }
end
db.builds.MAGE = { Saved("Fire", 2, 12), Saved("Frost", 3, 9) }
FireEvent("PLAYER_LOGIN") RunTimers(5)
KEY = UnitName("player") .. "-" .. GetRealmName()
function Open() TEXTS.Planner:GetScript("OnClick")(TEXTS.Planner) end   -- the Planner tab (toggles)
function CloseWindow() T:GetScript("OnHide")(T) end
function Menu() TEXTS.Builds:GetScript("OnClick")(TEXTS.Builds) end
function Reset() TEXTS.Reset:GetScript("OnClick")(TEXTS.Reset) end
""")
check(p.eval("TEXTS.Planner ~= nil and TEXTS.Builds ~= nil"), "the Planner tab and its toolbar are built on the Talents window")
shown = lambda: p.eval("STATUS") or ""

p.lua("Open()")
check("0 / 0 / 0" in shown(), "no default: the Planner opens empty, as before (%s)" % shown())

p.lua("Menu() MENU.Fire.sub['Use as default']()")
check(p.eval("db.default[KEY].name") == "Fire" and p.eval("db.default[KEY].class") == "MAGE", "Builds > Fire > Use as default is kept for this character")
check("0 / 0 / 0" in shown(), "...and doesn't change what's on the Planner now")
p.lua("Menu()")
check(p.eval("MENU['Fire |cff40ff40(default)|r'] ~= nil and MENU.Frost ~= nil"), "the menu marks it, and only it")

p.lua("CloseWindow() Open()")
check("0 / 12 / 0" in shown() and "Fire (default)" in shown(), "the window opened again: the Planner is on Fire (%s)" % shown())

p.lua("Menu() MENU.Frost.click()")
check("0 / 0 / 9" in shown(), "another build loads as before")
p.lua("Open() Open()")
check("0 / 0 / 9" in shown(), "over to the real talents and back: still the build you were looking at")
p.lua("CloseWindow() Open()")
check("0 / 12 / 0" in shown(), "the window closed and opened: the default again")

# an unsaved plan
p.lua("""
local TL = A.QoL.TalentPlannerLogic
Reset()
local b = TL.NewBuild("MAGE") TL.Add(b, 1, 1, 51)
StaticPopupDialogs.AZEROTHALMANAC_TALENT_IMPORT.OnAccept({ editBox = { GetText = function() return TL.Link(b) end } })
""")
check("1 / 0 / 0" in shown(), "an imported plan, not saved")
p.lua("CloseWindow() Open()")
check("1 / 0 / 0" in shown(), "...isn't thrown away for the default")
p.lua("Reset() CloseWindow() Open()")
check("0 / 12 / 0" in shown(), "Reset, then opened again: the default")

# a new session, opened before and after the game's trees are read: the default, its order kept
p.lua("""
A.QoL.TalentPlanner:OnLogin()
RunTimers(5)
""")
check("0 / 12 / 0" in shown() and "Fire (default)" in shown(), "the game's trees arriving keep the default loaded")
p.lua("CloseWindow() Open() Menu()")
check("Fire (default)" in shown(), "...and it still counts as saved, not as changed")

# another character of the class has its own; another class isn't offered it
p.lua("db.default['Other-Realm'] = { class = 'MAGE', name = 'Fire' } db.default['Third-Realm'] = { class = 'MAGE', name = 'Frost' }")
p.lua("Menu() MENU['Fire |cff40ff40(default)|r'].sub['Stop using as default']() CloseWindow() Reset() CloseWindow() Open()")
check(p.eval("db.default[KEY] == nil") and "0 / 0 / 0" in shown(), "Stop using as default: the Planner opens empty again")
check(p.eval("db.default['Other-Realm'].name") == "Fire", "...other characters' defaults are theirs")
p.lua("Menu() MENU.Fire.sub['Use as default']() Menu() MENU['Fire |cff40ff40(default)|r'].sub['|cffff6060Delete|r']()")
check(p.eval("db.default[KEY] == nil and db.default['Other-Realm'] == nil and db.default['Third-Realm'].name") == "Frost",
      "a deleted build is nobody's default any more; the others stay")
p.lua("db.default[KEY] = { class = 'MAGE', name = 'Gone' } CloseWindow() OK, ERR = pcall(Open)")
check(p.eval("OK"), "a default that isn't there any more is ignored (%s)" % p.eval("tostring(ERR)"))
p.lua("Menu() CLASS = 'PRIEST' Menu()")
check(p.eval("MENU.Frost ~= nil and MENU.Frost.sub['Use as default'] == nil"), "another class's builds can't be your default")

print()
print("FAILED: %d" % len(FAILS) if FAILS else "all passed")
sys.exit(1 if FAILS else 0)
