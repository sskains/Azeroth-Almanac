# Offline tests

Lua tests that run outside the game: Python 3 with [lupa](https://pypi.org/project/lupa/) (Lua 5.1, as WoW uses).

```
pip install lupa
python3 "dev/tests/test_wg_pvp.py"
python3 "dev/tests/test_wg_cards.py"
python3 "dev/tests/test_auction_post.py"
python3 "dev/tests/test_wg_resume.py"
python3 "dev/tests/test_items_page.py"
python3 "dev/tests/test_creatures_page.py"
python3 "dev/tests/test_upgrades.py"
```

- `wow_stub.lua`: stand-ins for the WoW client. Every frame method exists and does nothing; unknown CamelCase globals are forgiving stubs; timers run when the test says (`RunTimers(seconds)`); addon messages go to `OUTBOX`; chat lines to `CHAT`.
- `harness.py`: `Player(name)` is one client (its own Lua runtime with the Almanac files loaded in `.toc` order); `deliver(a, b)` carries each one's addon messages to the other. `patch=` edits a file's source as it loads, to stand in for an older copy.
- `wg_setup.lua`: Wild Gambit helpers inside a Player (a fixed card collection, `MyMove()`, `CastSpell()`, `PlayTurn()`, `BoardText()`, `Accept()`).
- `test_wg_pvp.py`: two players' Wild Gambit matches through addon messages: new against new, a copy without the board checksum against a new one, a drifted move (called off on both screens, nothing counted), every class's spell, and protocol ranges (negotiated down to a shared protocol; refused with both sides told when there is none).

- `test_season_preview.py`: `/aa season`, the pretend holiday: it reaches all three games through the shared calendar check, a holiday with no card back or table of its own falls back to the chosen ones rather than blanking, each game survives being told the season moved before its window exists, and nothing is written to the saved variables.
- `test_wg_pick_sparkle.py`: the sparkles when a card is chosen on the pick table: they live on a layer of the window's and survive the card being set to alpha 0 under its close look (which is what hid the first version entirely), they stop stepping when the last goes out, and nothing is left on the card.
- `test_wg_abilities.py`: Execute's reach (any enemy card smaller than your biggest card on the board, protocol 14) and Mind Control's 10-spike limit, with the old neighbour rule and the old 8-spike limit still in force in a match on protocol 13.
- `test_wg_cards.py`: Wild Gambit's earned cards (#54): a card from the first kill, starters, NPC cards from wins (friendly, neutral, enemy), a practice win counted, stronger NPCs, the iron ring on the Creatures page, and the card toast (new, upgrade, held in combat, stacked, off).
- `test_auction_post.py`: Alt+Right-click a bag item at the Auction House (#60): into the slot, whole stack, undercut price (per item or per stack), posting by a second Alt+Right-click or Enter, and when it stays out of the way.
- `test_auctions_rescan.py`: Characters > Auctions is re-read after posting, cancelling and opening the Auction House's Auctions tab, and never wiped while the Auction House is closed.
- `test_wg_resume.py`: a Wild Gambit game across a /reload (#50): practice comes back as it was and plays on; a player match asks for the moves it missed (theirs made meanwhile, and its own that never left) and plays to the end; a game that wasn't kept tells the other side at once.
- `test_items_page.py`: the Items page (#55): cards, the tree's branches and folding, a card's filtered tree, search, "Can't use", an item opened from elsewhere.
- `test_creatures_page.py`: the Creatures page's cards draw (smoke test).
- `harness.ALL_FILES` loads the whole addon in .toc order, for page tests.
- `test_slash_xp.py`: `/aa xp [name|target]` asks a known Almanac player how far they are through their level and prints the answer; no name and no target, yourself, an unknown name, a copy with no `xp` capability, asking twice at once and a top-level target each get a line and send nothing.
- `test_ore_levels.py`: every herb and ore the database knows needs its Classic (WoW Forever) skill level; Truesilver 230, Thorium 245 / 275; a level the game's tooltip showed still wins.
- `test_quest_map_book.py`: the Almanac's book on the Map & Quest Log's quest details: shown only for quests the Almanac knows; a click opens the Quests page and closes the map, except in combat; set up once.
- `test_quest_detail_scroll.py`: the quest on the right keeps its scroll through quest log events and list redraws; a different quest starts at the top.
- `test_talent_default.py`: the Planner's default build, through the real tab and Builds menu on a stubbed Talents window: opens on it, kept per character, unsaved plans and tab switches left alone, undone by Stop using as default or Delete.
- `test_talent_migrate.py`: Talent Planner builds saved on the 1.60.1.70755 trees (read from git, commit df2d494) moved onto the current data (stamped `+2026-12-08`): each point on a talent of the same name or its new name, what's gone or over the cap counted, builds that didn't change only re-stamped and not counted, the original kept, once only, the cached game trees dropped.
- `test_late_names.py`: creatures known only by their corpse: a name on the way out is announced; one that comes more than an hour later is quiet and journalled at the corpse's time; a boss already announced by its encounter isn't journalled twice.
- `test_tank_target.py`: the tank's target mark: found by role, moved at once by UNIT_TARGET out of combat and by the 0.25 s poll in combat, cleared for no target / a friendly / a dead or offline tank, two tanks, plates leaving and coming back, the three looks, "Also when I'm the tank", the switch, no poll without a tank, the settings section.
- `test_heal_pet_paw.py`: a pet's line under its owner's icons gets the pet's paw print in front of its first button (a tooltip on hover), without the aggro glow or badge.
- `test_healer_target.py`: other healers' targets: who counts as a healer (role, or class with no role), the dim badge for selected, the glow for a heal on its way (from incoming heals, mouseover casts included), the cast-while-selected fallback when the game won't say, the poll in combat, other units' events ignored, each switch.
- `test_tank_target.py`: the tank's target mark: found by role, moved at once by UNIT_TARGET out of combat and by the 0.25 s poll in combat, cleared for no target / a friendly / a dead or offline tank, two tanks, plates leaving and coming back, the three looks, "Also when I'm the tank", the switch, no poll in a raid without a tank, the settings section; inside dungeons: secret GUIDs and checks; a party with no tank role (the member holding the mobs is followed, a tanking class kept); the step-by-step log kept in `qol.tankWhy`.
  (2026-11-13) also inside a dungeon: secret GUIDs, secret same-unit and enemy checks, the lock-on by plate, `/aa tank why`.
- `test_people_stock_search.py`: the search over a person's Training and For sale lists on People: the box shows only when there's something listed, filters both by name (case-blind), counts "N of M", says when nothing matches, and clears when another person opens.
- `test_search_all.py`: search everything: a page's own box takes part, matches grouped by page (most first, closest names first, the current page left out), the panel after a pause, a name opening on its page (every kind, class spells on their trainer's People page), a heading opening its page with the search, the "Look in" lines, text set by the Almanac opening nothing, and closing on focus loss or under two letters.
- `test_crafting_badges.py`: the recipe list's profit badge is per item made (a two-a-craft recipe's profit halved), marked "ea", with no daily sales beside it; Top profits ranks by profit per item x items sold a day.
- `test_bag_pins.py`: bag pins on a simulated pair of bags: Alt+click pins and unpins (not plain or right clicks), the mark (kept on an empty pinned slot), the game's sort noticed through its hook, nothing moved until the bags settle, pinned items swapped back one at a time waiting for locks and an empty cursor, nothing lost or left on the cursor, a missing item left alone, the switch, the settings section.
- `test_heal_layout.py`: Healer Assist layout on a fake priest spellbook: the spells in your order (Up / Down, saved whole), a hidden spell out of the buttons and the picks but still listed, Reset order; the strip beside the portraits nudged and spaced, the window's icons at the window's size; the settings page building and rebuilding.
- `test_quest_zone_counts.py`: quests in your log counted by zone; the game's log (a fake QuestScrollFrame) gets a count after each zone heading and none on quest rows, a reused heading loses its count, the log's redraw hook brings them back, the switch; the Quests page's headings carry how many are in your log.
- `test_auctions_total.py`: the Characters page's Auctions total (buyouts, a bid where there's no buyout, and 5% less after the cut) and the tab drawing with it.
- `test_upgrades.py`: upgrade arrows (#55 part 2): talents saved, the spec, green for you, "Upgrade at NN", gold for an alt with an unbound copy, soulbound and other-realm cases, rings, two-handers, the Settings override and switch.

Run the tests after any change to Wild Gambit's messages or rules. When a test needs another file, add it to `WG_FILES` in `harness.py` in `.toc` order, and anything the client provides to `wow_stub.lua`.
