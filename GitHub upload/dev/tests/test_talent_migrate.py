"""Talent Planner: saved builds carried over when WoW Forever's trees change (2026-11-05, DESIGN 132).
Builds are made on the trees before the last data update (TalentData.lua at commit df2d494, the
1.60.1.70755 data), saved, and loaded with the current data: every point should follow its talent by
name (or by its new name, for a talent Blizzard renamed), a talent that's gone or ranks over the new cap
are left out and counted, the original is kept, it only happens once, a build none of whose talents
moved is only re-stamped (2026-12-10, DESIGN 149), and the trees kept from the game are dropped when
the data changes.
(Until 2026-12-10 this tested the 1.60.1.70425 -> 1.60.1.70755 update, from commit cb313b6.)
Run: python3 dev/tests/test_talent_migrate.py (needs git: the old data comes from commit df2d494)"""
import os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from harness import Player, ALL_FILES

FAILS = []
def check(cond, what):
    print(("  ok   " if cond else "  FAIL ") + what)
    if not cond:
        FAILS.append(what)

HERE = os.path.dirname(os.path.abspath(__file__))
OLD_BUILD = "1.60.1.70755"
OLD = subprocess.run(["git", "show", "df2d494:GitHub upload/AzerothAlmanac/QoL/TalentData.lua"], cwd=HERE,
                     capture_output=True, text=True, encoding="utf-8").stdout
if 'build = "%s"' % OLD_BUILD not in OLD:
    print("can't read the %s data from git: skipped" % OLD_BUILD)
    sys.exit(0)
RENAMED = {"DRUID": {"Improved Wrath": "Starlight Wrath", "Improved Moonfire": "Moon and Stars"}}

LOGIN = 'AzerothAlmanacDB = false FireEvent("ADDON_LOADED", "AzerothAlmanac") FireEvent("PLAYER_LOGIN") RunTimers(5)'

# Fill a class's trees greedily on the old data, a tree at a time, the way someone plans:
# rows in order, each talent to its cap. Returns the build's code, order and the names with ranks.
BUILD = """
local TL = A.QoL.TalentPlannerLogic
function MakeOld(classFile, split)
  local b = TL.NewBuild(classFile)
  for t, want in ipairs(split) do
    local tree = TL.Tree(b, t)
    local placed = true
    while TL.TreePoints(b, t) < want and placed do
      placed = false
      for row = 0, 6 do
        for i, talent in ipairs(tree.talents) do
          if talent[1] == row and TL.TreePoints(b, t) < want and TL.Add(b, t, i, 51) then placed = true end
        end
      end
    end
  end
  local order = {}
  for k, s in ipairs(b.order) do order[k] = s[1] .. ":" .. s[2] end
  local names = {}
  for t = 1, 3 do for i, r in ipairs(b.ranks[t]) do if r > 0 then names[#names + 1] = TL.Tree(b, t).talents[i][7] .. "=" .. r end end end
  return TL.Code(b), table.concat(order, ","), table.concat(names, ";"), TL.Total(b)
end
"""
old = Player("Oldie", files=ALL_FILES, patch=lambda f, src: OLD if f == "QoL/TalentData.lua" else src)
old.lua(LOGIN + BUILD)
check(old.eval("A.QoL.TalentPlannerLogic.DATA_BUILD") == OLD_BUILD, "the old data is stamped " + OLD_BUILD)

# Druid's Balance tree changed (renames, Moonfury gone, Improved Starfire 5 -> 2 ranks); the others didn't move
CASES = {"DRUID": (31, 20, 0), "PALADIN": (31, 0, 20), "ROGUE": (0, 31, 20), "WARLOCK": (31, 20, 0)}
made = {}
for cls, split in CASES.items():
    code, order, names, total = old.eval('function() return MakeOld("%s", { %d, %d, %d }) end' % ((cls,) + split))()
    made[cls] = dict(code=code, order=order, names=dict(n.split("=") for n in names.split(";")), total=total)
    check(total == sum(split), "%s: a %d-point build on the old trees (%s)" % (cls, total, code))

new = Player("Newbie", files=ALL_FILES)
new.lua(LOGIN)
NEW_BUILD = new.eval("A.QoL.TalentPlannerLogic.DATA_BUILD")
check(NEW_BUILD == OLD_BUILD + "+2026-12-08", "the new data is stamped with its date too (%s): the client build didn't change" % NEW_BUILD)
check(new.eval("A.QoL.TalentPlannerLogic.NeedsMigrate('%s')" % OLD_BUILD) is True, "a build saved on the old data needs carrying over")
check(new.eval("A.QoL.TalentPlannerLogic.NeedsMigrate(A.QoL.TalentPlannerLogic.DATA_BUILD)") is False, "...one saved on these trees doesn't")

# save the old builds as 1.5.2 did (stamped), keep a stale game-tree cache, then log in again
lua_builds = ",\n".join('%s = { { name = "Old %s", code = %r, order = %r, data = %r } }' % (c, c.lower(), m["code"], m["order"], OLD_BUILD) for c, m in made.items())
new.lua("""
local db = AzerothAlmanacDB.qol.talentPlanner
db.builds = { %s }
db.trees = { MAGE = { "stale" } } db.treesData = "%s"
CHAT = {}
pcall(A.QoL.TalentPlanner.OnLogin, A.QoL.TalentPlanner) RunTimers(1)
""" % (lua_builds, OLD_BUILD))
chat = "\n".join(str(v) for v in new.L.globals().CHAT.values())
check("talent trees changed (talent data %s): 1 saved talent build moved" % NEW_BUILD in chat,
      "one line says the one build that changed (Druid) was moved; the re-stamped ones aren't counted (%r)" % chat[-300:])
check("Old druid (" in chat and "Old paladin" not in chat, "...and the Druid build is named as short of points")
check(new.eval("AzerothAlmanacDB.qol.talentPlanner.treesData") == NEW_BUILD, "the game-tree cache is stamped with the new data")
check(new.eval("AzerothAlmanacDB.qol.talentPlanner.trees.MAGE == nil"), "...and the stale cached trees are gone")

TL_NAMES = """
function NewNames(classFile, e)
  local TL = A.QoL.TalentPlannerLogic
  local b = TL.FromLink(e.code, classFile)
  if not b then return nil end
  local names = {}
  for t = 1, 3 do for i, r in ipairs(b.ranks[t]) do if r > 0 then names[#names + 1] = TL.Tree(b, t).talents[i][7] .. "=" .. r end end end
  return table.concat(names, ";"), TL.Total(b)
end
function NewMax(classFile)
  local TL = A.QoL.TalentPlannerLogic
  local b, out = TL.NewBuild(classFile), {}
  for t = 1, 3 do for _, talent in ipairs(TL.Tree(b, t).talents) do out[#out + 1] = talent[7] .. "=" .. TL.MaxRank(talent) end end
  return table.concat(out, ";")
end
"""
new.lua(TL_NAMES)
for cls, m in made.items():
    e = 'AzerothAlmanacDB.qol.talentPlanner.builds.%s[1]' % cls
    check(new.eval(e + ".data") == NEW_BUILD, "%s: stamped with the new data" % cls)
    check(new.eval(e + ".old.code") == m["code"] and new.eval(e + ".old.data") == OLD_BUILD, "%s: the original is kept in .old" % cls)
    if cls != "DRUID":
        check(new.eval(e + ".code") == m["code"] and new.eval(e + ".order") == m["order"], "%s: its talents didn't move: the same code and order" % cls)
    got = new.eval("function() return NewNames('%s', %s) end" % (cls, e))()
    check(got is not None, "%s: the moved build is a valid build on the new trees" % cls)
    if got is None:
        continue
    names, total = got
    now = dict(n.split("=") for n in names.split(";")) if names else {}
    caps = dict(n.split("=") for n in new.eval("NewMax")(cls).split(";"))
    ren = RENAMED.get(cls, {})
    was = {ren.get(n, n): r for n, r in m["names"].items()}
    strays = [n for n in now if n not in was or int(now[n]) > int(was[n])]
    check(not strays, "%s: every point sits on a talent of the same name, never more ranks than before (%s)" % (cls, strays))
    lost = new.eval(e + ".lost") or 0
    check(total + lost == m["total"], "%s: %d kept + %d left out = the %d saved" % (cls, total, lost, m["total"]))
    gone = [n for n in was if n not in caps]
    capped = [n for n in was if n in caps and int(was[n]) > int(caps[n])]
    if cls == "DRUID":
        check(was.get("Starlight Wrath") and now.get("Starlight Wrath") == was["Starlight Wrath"],
              "DRUID: Improved Wrath's points followed it to Starlight Wrath (%s)" % now.get("Starlight Wrath"))
        check("Moonfury" in gone and caps.get("Improved Starfire") == "2" and int(now.get("Improved Starfire", 0)) <= 2,
              "DRUID: Moonfury is gone and Improved Starfire has at most its new 2 ranks (%s, %s)" % (gone, now.get("Improved Starfire")))
    if gone or capped:
        check(lost > 0, "%s: what's gone (%s) or over the new cap (%s) is counted as left out" % (cls, gone, capped))

# a second login moves nothing again
new.lua("CHAT = {} pcall(A.QoL.TalentPlanner.OnLogin, A.QoL.TalentPlanner) RunTimers(1)")
chat = "\n".join(str(v) for v in new.L.globals().CHAT.values())
check("talent trees changed" not in chat, "logging in again: nothing to move, nothing said")

print()
print("FAILED: %d" % len(FAILS) if FAILS else "all passed")
sys.exit(1 if FAILS else 0)
