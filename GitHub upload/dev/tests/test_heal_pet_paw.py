"""Healer Assist, a pet's line under its owner's icons (2026-11-15): it carries the pet's paw print in front,
so it isn't read as an extra line of buttons. Hovering the paw names the pet.
Run: python3 dev/tests/test_heal_pet_paw.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from harness import Player, ALL_FILES

FAILS = []
def check(cond, what):
    print(("  ok   " if cond else "  FAIL ") + what)
    if not cond:
        FAILS.append(what)

p = Player("Alice", files=ALL_FILES, cls="DRUID")
p.lua("""
UnitClass = function() return "Druid", "DRUID", 11 end
AzerothAlmanacDB = false FireEvent("ADDON_LOADED", "AzerothAlmanac") FireEvent("PLAYER_LOGIN") RunTimers(5)
HA = A.QoL.HealAssist
db = A.QoL.db.healAssist
local function Btn() local b = CreateFrame("Button") b.m = { spell = { kind = "heal" } } return b end
PET = { token = "partypet3", pet = true, buttons = { A = Btn(), B = Btn() }, order = { "A", "B" } }
OWNER = CreateFrame("Frame")
""")
check(p.eval("type(HA.PlacePetPaw)") == "function", "the pet's paw can be placed on its own")
p.lua("OK, ERR = pcall(HA.PlacePetPaw, PET, OWNER)")
check(p.eval("OK"), "placing it doesn't error (%s)" % p.eval("tostring(ERR)"))
check(p.eval("PET.paw ~= nil"), "a pet gets a paw print")
check(p.eval("PET.underOwner") is True, "...marked as a line under its owner, so the paw shows")
check(not p.eval("PET.placed"), "...but not as a placed frame: the aggro glow and badge stay off (they'd have nowhere to sit)")

p.lua("""
PET.paw.SetPoint = function(_, a, rel, b, x, y) PT = { a = a, rel = rel, b = b, x = x, y = y } end
HA.PlacePetPaw(PET, OWNER)
""")
check(p.eval("PT.a") == "RIGHT" and p.eval("PT.b") == "LEFT" and p.eval("PT.rel == PET.buttons.A"),
      "the paw sits just in front of the line's first button")

p.lua("""
TIP = nil
GameTooltip.SetUnit = function(_, u) TIP = u end
local s = PET.paw:GetScript("OnEnter") if s then s(PET.paw) end
""")
check(p.eval("TIP") == "partypet3", "hovering the paw shows the pet's tooltip")

p.lua("NOBTN = { token = 'partypet2', pet = true, buttons = {}, order = {} } HA.PlacePetPaw(NOBTN, OWNER)")
check(not p.eval("NOBTN.underOwner"), "a pet with no buttons gets no paw")

src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "AzerothAlmanac", "QoL", "HealAssist.lua"), encoding="utf-8").read()
check("PlacePetPaw(e, owner.f)" in src, "the under-owner line places it")
check("(e.placed or e.underOwner)" in src, "...and the paw's show rule counts those lines")

print("fail=%d" % len(FAILS))
sys.exit(1 if FAILS else 0)
