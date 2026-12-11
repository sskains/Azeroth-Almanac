"""Quests page: the quest on the right keeps its scroll when the page redraws (2026-12-10, Shannon: "the right
pane is auto scrolling back to the top"). The game sends QUEST_LOG_UPDATE all the time while you play, and
each one redrew the quest from the top. Opening a different quest still starts at the top.
Run: python3 dev/tests/test_quest_detail_scroll.py"""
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
AzerothAlmanacDB = false FireEvent("ADDON_LOADED", "AzerothAlmanac") FireEvent("PLAYER_LOGIN") RunTimers(5)
for _, id in ipairs({ 90001, 90002 }) do A.Store:Discover("quest", id, { name = "Quest " .. id }, nil, A.Where(), true) end
A.UI:Toggle() RunTimers(1) A.UI:Open("quests") RunTimers(1)
PAGE = A.UI:GetPage("quests")
-- the right pane: the parchment detail, with a scroll frame that remembers where it is
for _, f in ipairs(FRAMES) do if f.SetBlocks and f.scroll and f.SetPainting then DETAIL = f end end
local s = DETAIL.scroll
s.GetVerticalScroll = function(self) return self._y or 0 end
s.SetVerticalScroll = function(self, y) self._y = y end
s.GetHeight = function() return 10 end   -- (a short pane: the quest is taller than it)
A.UI.Current = function() return "quests" end
A.UI.IsShown = function() return true end
function Scroll() return DETAIL.scroll._y or 0 end
""")
check(p.eval("DETAIL ~= nil"), "found the quest pane")
p.lua("PAGE:ShowQuest(90001) DETAIL.scroll._y = 40")

p.lua("FireEvent('QUEST_LOG_UPDATE') RunTimers(1)")
check(p.eval("Scroll()") == 40, "a quest log update while reading: the pane stays where it was (%s)" % p.eval("Scroll()"))
p.lua("for _, ev in ipairs({ 'QUEST_WATCH_UPDATE', 'UNIT_QUEST_LOG_CHANGED', 'QUEST_ACCEPTED' }) do FireEvent(ev) end RunTimers(1)")
check(p.eval("Scroll()") == 40, "...and after the other quest events (%s)" % p.eval("Scroll()"))
p.lua("PAGE:Refresh()")
check(p.eval("Scroll()") == 40, "...and when the list itself redraws")

p.lua("PAGE:ShowQuest(90002)")
check(p.eval("Scroll()") == 0, "opening another quest: from the top")
p.lua("DETAIL.scroll._y = 25 PAGE:ShowQuest(90001)")
check(p.eval("Scroll()") == 0, "...and back to the first one: from the top too")

print()
print("FAILED: %d" % len(FAILS) if FAILS else "all passed")
sys.exit(1 if FAILS else 0)
