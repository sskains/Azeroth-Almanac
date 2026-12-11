"""Gathering: the skill every herb and ore needs is Classic's (= WoW Forever's) (2026-12-10, DESIGN 148).
The lock levels came from the 3.3.5 Lock.dbc, which has Wrath's lowered levels for the top ores: Truesilver
showed 205 instead of 230, Thorium 230 / 255 instead of 245 / 275.
Run: python3 dev/tests/test_ore_levels.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from harness import Player, ALL_FILES

FAILS = []
def check(cond, what):
    print(("  ok   " if cond else "  FAIL ") + what)
    if not cond:
        FAILS.append(what)

CLASSIC = {
    3: {"Copper Vein": 1, "Tin Vein": 65, "Incendicite Mineral Vein": 65, "Silver Vein": 75, "Ooze Covered Silver Vein": 75,
        "Lesser Bloodstone Deposit": 75, "Iron Deposit": 125, "Indurium Mineral Vein": 150, "Gold Vein": 155,
        "Ooze Covered Gold Vein": 155, "Mithril Deposit": 175, "Ooze Covered Mithril Deposit": 175,
        "Truesilver Deposit": 230, "Ooze Covered Truesilver Deposit": 230, "Dark Iron Deposit": 230,
        "Small Thorium Vein": 245, "Ooze Covered Thorium Vein": 245, "Rich Thorium Vein": 275,
        "Ooze Covered Rich Thorium Vein": 275, "Hakkari Thorium Vein": 275, "Small Obsidian Chunk": 305,
        "Large Obsidian Chunk": 305},
    2: {"Peacebloom": 1, "Silverleaf": 1, "Earthroot": 15, "Mageroyal": 50, "Briarthorn": 70, "Stranglekelp": 85,
        "Bruiseweed": 100, "Wild Steelbloom": 115, "Grave Moss": 120, "Kingsblood": 125, "Liferoot": 150,
        "Fadeleaf": 160, "Goldthorn": 170, "Khadgar's Whisker": 185, "Wintersbite": 195, "Firebloom": 205,
        "Purple Lotus": 210, "Arthas' Tears": 220, "Sungrass": 230, "Blindweed": 235, "Ghost Mushroom": 245,
        "Gromsblood": 250, "Golden Sansam": 260, "Dreamfoil": 270, "Mountain Silversage": 280, "Plaguebloom": 285,
        "Icecap": 290, "Black Lotus": 300},
}

p = Player("Alice", files=ALL_FILES)
p.lua('AzerothAlmanacDB = false FireEvent("ADDON_LOADED", "AzerothAlmanac") FireEvent("PLAYER_LOGIN") RunTimers(5)')
p.lua("""
function Need(name)
  local s, lo, hi = A.Gathering:Needs({ name = name })
  return tostring(s) .. ":" .. tostring(lo) .. ":" .. tostring(hi)
end
function NeedById(id) local s, lo = A.Gathering:Needs({ ids = { [id] = true } }) return tostring(s) .. ":" .. tostring(lo) end
""")
for skill, table in CLASSIC.items():
    wrong = []
    for name, level in table.items():
        got = p.eval("Need")(name)
        want = "%d:%d:%d" % (skill, level, level)
        # (one Tin Vein object, 103709, has a lock that needs no skill; left as the lock table has it)
        if name == "Tin Vein": want = "3:1:65"
        if got != want:
            wrong.append("%s %s (want %d)" % (name, got, level))
    check(not wrong, "%s: every node at its Classic level, the same for every spawn of it %s" % ("Mining" if skill == 3 else "Herbalism", wrong))

check(p.eval("NeedById")(2047) == "3:230", "Truesilver Deposit by object ID: Mining 230 (was 205)")
check(p.eval("NeedById")(180215) == "3:275", "Hakkari Thorium Vein by object ID: 275")
p.lua('REC = { name = "Truesilver Deposit", need = { 3, 250 } }')
check(p.eval("tostring(select(2, A.Gathering:Needs(REC)))") == "250", "a level the game's tooltip showed still wins over the database")

print()
print("FAILED: %d" % len(FAILS) if FAILS else "all passed")
sys.exit(1 if FAILS else 0)
