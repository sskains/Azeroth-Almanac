"""Map & Quest Log: the Almanac's book on the quest shown on the right, next to Back; a click opens that
quest on the Quests page and closes the map (2026-12-11, Shannon, DESIGN 150).
Run: python3 dev/tests/test_quest_map_book.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from harness import Player, ALL_FILES

FAILS = []
def check(cond, what):
    print(("  ok   " if cond else "  FAIL ") + what)
    if not cond:
        FAILS.append(what)

p = Player("Alice", files=ALL_FILES)
p.lua("""
-- a quest the Almanac knows, and one it doesn't
QID = nil
for id in pairs(A.DB.quest or {}) do QID = id break end
MISSING = 987654
-- the map, loaded on demand: its details pane with a Back button
HOOKS = {}
hooksecurefunc = function(name, fn) HOOKS[name] = fn end
WorldMapFrame = CreateFrame("Frame") WorldMapFrame:Show()
HIDDEN = nil
HideUIPanel = function(f) HIDDEN = f f:Hide() end
QuestMapFrame = CreateFrame("Frame")
local d = CreateFrame("Frame", nil, QuestMapFrame)
d.ONSHOW = {}
d.HookScript = function(self, what, fn) if what == "OnShow" then table.insert(self.ONSHOW, fn) end end
d.BackFrame = { BackButton = CreateFrame("Button", nil, d) }
QuestMapFrame.DetailsFrame = d
QuestMapFrame_ShowQuestDetails = function() end
AzerothAlmanacDB = false FireEvent("ADDON_LOADED", "AzerothAlmanac") FireEvent("PLAYER_LOGIN") RunTimers(5)
PAGE = A.UI:GetPage("quests")
A.db.found.quest = A.db.found.quest or {}
A.db.found.quest[QID] = { name = "Ken'zigla's Draught" }   -- the Almanac has seen this one
function Book() return PAGE.mapBook end
function ShowDetails(q)
  d.questID = q
  for _, fn in ipairs(d.ONSHOW) do fn(d) end
  if HOOKS.QuestMapFrame_ShowQuestDetails then HOOKS.QuestMapFrame_ShowQuestDetails(q) end
end
""")
check(p.eval("QID ~= nil"), "a quest the Almanac knows (%s)" % p.eval("QID"))
check(p.eval("HOOKS.QuestMapFrame_ShowQuestDetails ~= nil"), "hooks the map's quest details at login")
check(p.eval("Book() ~= nil"), "a button on the details pane")
p.lua("B = Book()")
check(p.eval("PAGE.mapBook ~= nil"), "...kept on the page")
p.lua("ShowDetails(QID)")
check(p.eval("B:IsShown()"), "shown for a quest the Almanac knows")
p.lua("ShowDetails(MISSING)")
check(not p.eval("B:IsShown()"), "hidden for a quest it doesn't")
p.lua("ShowDetails(QID) B:GetScript('OnClick')(B) RunTimers(1)")
check(p.eval("A.UI:IsShown() and A.UI:Current() == 'quests'"), "a click opens the Almanac on the Quests page")
check(p.eval("HIDDEN == WorldMapFrame"), "...and closes the map")
p.lua("WorldMapFrame:Show() HIDDEN = nil InCombatLockdown = function() return true end B:GetScript('OnClick')(B)")
check(p.eval("HIDDEN == nil"), "in combat the map is left alone")
p.lua("PAGE.SetupMapBook()")
check(p.eval("PAGE.mapBook == B and #QuestMapFrame.DetailsFrame.ONSHOW == 1"), "set up once, however often it's asked")

print()
print("FAILED: %d" % len(FAILS) if FAILS else "all passed")
sys.exit(1 if FAILS else 0)
