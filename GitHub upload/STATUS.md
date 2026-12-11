# Project status

**Version 1.5.3** · 2026-12-11 · WoW Forever (interface 16001)

Built for CurseForge (`Releases\1.5.3\AzerothAlmanac-1.5.3.zip`); 1.2.0 was the first public build, 1.4.0 the Feast of Winter Veil. **1.5.3 (a /reload is enough: no new files):** the Map & Quest Log's book opening a quest on the Quests page, the Talent Planner on talentsforever.com's 2026-12-08 data (Druid Balance changed; saved builds carried over) with a default build per character, Classic Mining levels for Truesilver and Thorium, the Quests page keeping its scroll, and a pet's paw on Healer Assist; all built and tested offline, 🧪 in game (TEST_CHECKLIST, 1.5.3). **1.5.2 (needs a full game restart: three new files):** bag pins, other healers' targets on the group's frames, the tank's target as a purple glow with "you're on it" (out in the world only: in dungeons this client refuses another player's target, DESIGN 143), quest counts by zone, the Auctions total and re-read, Healer Assist layout, People search by goods, the flight countdown, Your Deck's New section, the Wild Gambit no-card message, quiet late creature names, and fixes; all built and tested offline (58 tests), 🧪 in game (TEST_CHECKLIST, 1.5.2). **1.5.1 (needs a full game restart: two new files):** `/aa xp [name]`, the Talent Planner on WoW Forever's 1.60.1.70755 trees with saved builds carried over, the tank's target marked on its nameplate (Settings > Group Settings), a search over a person's Training and For sale lists on People, and every page's search box searching the whole Almanac; all built and tested offline, 🧪 in game (TEST_CHECKLIST, 1.5.1). **1.5.0 (launch-day update):** item level and a Journal line on item tooltips, a redesigned Your Deck (stats strip, Your hand, sections by creature type), a Wild Gambit button on the Creatures page, an "Already built in" welcome page (`/aa features`), the Quest Targeter skipping mobs other players are fighting, and the Gambit result text kept inside its frame. Its in-game pass is the top of `docs/TEST_CHECKLIST.md`; it needs a **full game restart** (a new file, `QoL/ItemTips.lua`). The 1.4.0 paragraph follows.  The Feast of Winter Veil, across the whole addon: Murloc Tac Toe's frozen pond, garland and two seasonal champions; Wild Gambit's frozen board, stag card back, snowy table and the deck wearing the holiday's own card; Gem Match's ice board; the Almanac's own windows dressed with a drift along the top, frost in the corners, flakes drifting inside and snow on the minimap button and the elite gold dragon. `/aa season winterveil` shows any of it out of season. Everything in CHANGELOG.md's 1.4.0 section still needs its in-game pass: see `docs/TEST_CHECKLIST.md` - it wants a **full game restart**, not a `/reload`, because the Winter Veil textures are all new.

Status key: ✅ verified in game · 🧪 built, needs in-game testing · ⏳ not started

## Release

Not released yet: nobody outside the two of us has the addon, so changes need no migration of players' saved data. Shannon will say when it's time to release, and the version then moves to **1.0**.

## Built

| # | Area | State | Version |
|---|---|---|---|
| 1 | Foundation: saved data, window, side tabs, settings | ✅ | 0.1.1 |
| 3 | Bestiary: creatures, research tiers, abilities, loot, spots, tooltip line | ✅ (core) / 🧪 (later additions) | 0.2.1 → 0.12 |
| 4 | Items | 🧪 | 0.4.0 |
| 5 | Merchants (stock, prices, portraits, map) | 🧪 | 0.4.0 |
| 6 | Quests | 🧪 | 0.5.0 |
| 7 | Zones and exploration (Places, in-page map) | 🧪 | 0.6.0 |
| 8 | Dungeons and raids | 🧪 | 0.9.0 |
| 9 | Trainers: spells and recipes | 🧪 | 0.7.0 |
| 10 | Townsfolk page and flight paths | 🧪 | 0.13.0 |
| 11 | Hidden databases and build tools (creatures, items, quests, dungeons, townsfolk, QoL data) | 🧪 | 0.3.0 → |
| 12 | Journal overview, day timeline and filters, milestones, account / character view | 🧪 | 0.14.0 |
| 13 | Gathering and fishing (nodes, sightings, research tiers, quest objects filtered) | 🧪 | 0.14.0 → 0.15.1 |
| 23 | Quality-of-life helpers from Plus Everything and the settings window | 🧪 | 0.10.0 |
| 24 | "My Characters" look across the Almanac | 🧪 | 0.10.1 |
| 25 | Townsfolk on the world map | 🧪 | 0.11.0 |
| 26 | Toast tiers (Common → Legendary, batching, minimum tier and sound settings) | 🧪 | 0.15.0 |
| 27 | Gathering nodes on the world map and minimap | ✅ (0.17.6 fix) | 0.16.0 → 0.17.6 |
| 28 | Bug check and polish pass (22 fixes, loot-card slots, coin art) | 🧪 | 0.16.1 |
| 29 | Spell Ranker (spellbook button, checks on open, auto-replace on training) | 🧪 | 0.17.0 |
| 30 | Gathering toggle button on the minimap rim | 🧪 | 0.17.1 → 0.17.2 |
| 32 | Ctrl-click items to try them on in the dressing room, everywhere | 🧪 | 0.17.3 |
| 37 | My Characters merged into the Characters page (tabs, name plate, list) | 🧪 | 0.18.0 |
| 33 | My Characters profession bars in the Skills window's blue style | 🧪 | 0.17.4 |
| 31–45 | 0.69.0: Journal rearranged (cards, Journey pane, entry list), "New" marks, Recipes and People, gathering skill and lockpicking, dungeon word art, card rework and portal swirl, painted toast and journal icons, First to find crests, heading hover | 🧪 | 0.69.0 |
| 30 | Journey recorder (where each character walks, flights, boats, hearths, deaths) | 🧪 | 0.69.0 |
| 95–101 | 0.70.0: welcome guide for new characters (helpers start off on new installs), Progression page brought up to date, Wild Gambit card voices and dungeon card tooltips, Quest Targeter at WoW Forever's 45-yard nameplate range with memory of mobs off camera and `/qt why`, the navigation arrow (pin, Focused quest, the game's own quest markers), bag to auction (whole silver, no undercut, any tab), bug hunt (13 fixes, lighter hot paths, smoke test) | 🧪 | 0.70.0 |
| 102–125 | Unreleased (2026-10-13 → 15): Quests page (abandon, tracker tick boxes, shift-click link to chat, live refresh, quest chain tree, quest givers' faces), Journey smoothing and whimsy, Wings & Whispers panel (ring, Fun Fact card, feathers, progress line), auction sells-a-day, Healer Assist (pet frame badge, no box for an absent pet), Beast Lore on creature cards, own skill on gathering tooltips, druid mana bar in bear/cat form, NPC titles under friendly nameplates, People page Wild Gambit card / preview, Banish up to 10 spikes (WG protocol 13); Asia: People cards, Places zone banners (58 paintings), recipe profession names | 🧪 | unreleased |
| WG | Wild Gambit card game: practice (Easy/Normal/Hard), player matches, class spells, hidden card, guided tutorial, holiday boards, header nameplates | 🧪 | → 0.49.0 |

## Not started

| # | Area |
|---|---|
| 0 | Combat log test |
| 2 / 2c | Discovery recorder and unlock rules (partly covered by the Bestiary's tiers) |
| 14 | Lore and books (the Lore tab returns with it) |
| 15 | Rares: sightings, respawn windows, alerts |
| 16 | Factions and standing history |
| 17 | Places and services: inns, hearthstones, graveyards, boats and zeppelins |
| 18 | Character stories: levels, first visits, deaths |
| 19 | More on items: sets, suffixes, containers, crafts |
| 20 | World events |
| 21 | Data plumbing: Forever cache overlay, saved-data caps and migrations, localization |
| 34 | Travels: your trail drawn on the map over time (planned; draw test passed: lines and dots both work) |
| 60 | Talent Planner (from Plus Everything, trees read from the game) | built, needs testing | 0.21.0 |
| 31 | Rivals: PvP encounters, wins and deaths, labels instead of tiers (planned, parked) |

## Needs checking in game first

- **Everything under Unreleased in `docs/TEST_CHECKLIST.md`** (2026-10-13 → 15), first of all the druid mana bar in forms (no "blocked" messages when changing form in combat).
- **Art and layout:**
  - Item cards on dark slots: the loot-window card may look squashed at slot height.
  - Coin atlases: fixed at 14 px.
  - Journal painted background: brightness.
  - Small loot-toast frame below Rare: whether the client has it.
- **Positions:**
  - Minimap pin scale: the standard yards per zoom level.
  - Flight paths you aren't standing at: converted from the flight map.
  - Gathering minimap button: default spot (55° clockwise of the Almanac button; `/aa nodes button` puts it back) and whether it clashes with other minimap buttons.
- **Spell Ranker:**
  - Button placement in this client's spellbook.
  - Auto-replace with `PickupSpell` / `PlaceAction` out of combat.
- **Talent Planner (0.21.0):** Planner tab on the Talents window; placements, arrows, tooltips, Stage + Apply.
- **Skinning by item (0.19.5):** list of leathers / hides, item page with Came from and Where, Show on map kill spots.
- **Quest reward coin (0.18.4):** gold coin on the best-selling reward choice at turn-in; position on the icon.
- **Dark panels (0.18.3):** the recipe list background shows in plain dark panels (list panes, detail bodies without a painting).
- **Characters page (0.18.0):** list rows, name plate fit (chips in two rows, XP bar), tab art and icons, each tab's contents at the narrower width (bag rows, paper doll, profession cards), search, right-click hide / remove.
- **No more "blocked SetPassThroughButtons" in combat** (0.17.7), with the world map open or after opening it.
- **Townsfolk pins on zone maps** after the 0.17.6 layer fix (gathering pins confirmed).
- **My Characters professions:** blue rank bars built from `common-stat-bar-BG` cut into three pieces (10 px caps guessed) - check the corners aren't stretched or clipped.
- **Dressing room:**
  - Ctrl-click on item slots, the Items list and icon, and Journal item entries opens the dressing room; the magnifier shows while Ctrl is held over wearables.
- **Gathering:**
  - Sightings depend on soft-interact targeting, which the gathering highlight turns on.
  - Skill is not recorded when the Professions heading is folded.

- **Wild Gambit shuffle button (goblin dealer, `Dealer_Shuffle.tga`; needs a full game restart):** on the pick screen: position bottom right over Begin on its centre line (and its clearance from the last card and the coins); the red Back arrow in the top left corner (which art the client used - the back-arrow atlas or the spellbook page arrow - that it reads as a red arrow, sits on the board's corner and goes back to the opponent screen; the first request said top right, the circle showed top left - say if it should be the other corner); the Your spell card bottom left and its label; "Choose a card" and "Choose your class" headings (lettering, rules and diamonds; the class heading centred over the class rings; the long online messages still fit; lobby "Who will you play?"), the wooden caption plank fits and reads well, "Dealing..." while shuffling, the pick cards now closer together (top-left corner less busy, the spell card on the right still clear), the "Deal a new hand" plaque fits the ring and doesn't cover the first card, ring edge is clean (no dark fringe), hover glow, press dip, rock and pulse while dealing, tooltip; the corner icon in its gold elite frame (size, the dark socket fully hiding the old portrait and its ring, ring and icon centred on each other, nothing cut off at the screen's corner); "Let fate decide" centred, also with the longer "Fate decides!" words; the "Your spell" card sits wholly on the felt and enlarges on hover (fits the felt at the bottom right, the original comes back on leaving, the tooltip sits beside it, still right while Fate has the choice); the goblin's three voice lines play (file IDs 550816 / 550811 / 550810 - confirm they are the right ones and audible, volume against the card sounds, no repeat twice running, silent with the sound setting off).
- **Murloc Tac Toe board and panels (full game restart):** the painted swamp board with each piece centred in its socket, the carved side panel and pop-ups with nothing overlapping or cut off, the winning line and bursts lined up with the cells (see the Unreleased section of `docs/TEST_CHECKLIST.md`).
- **Murloc Tac Toe, new look and champions (`/reload`):** the dark window background; the wooden buttons (the text fits: "Challenge", "My target", "Practice game", "Resign", "Sound: on"); the corner icon in the gold dragon frame with a murloc head (not an empty black circle) and the byline beside it; the VS shield; the two arrows beside your creature (only while no game is on; they change the creature and its name under it); with only the murloc and gnoll set, a message says how to add more; `/aa mtt champions`, then target a sprite darter or slime and `/aa mtt champion faerie` (etc.): the champion appears in the cycle; a challenge between two of you shows each other's champion (and a game against someone on the old version still works, as murloc vs gnoll); the practice game against a different champion; rematch keeps both champions; the round faces (are they still black? say so).
- **Gem Match side panel (full game restart for the new textures):** the carved panel's frame (corners and knotwork not stretched), everything sitting inside its field with room at the edges, the plaque holding a long score (6-7 digits) without touching "Score", the pouch not covering the buttons, the combo text ("x3") beside the moves, the divider, the five best-score rows and the three-line help text fitting above the panel's bottom edge, the 918 x 620 window on your screen.
- **Gem Match mode switch (third pass):** the "Choose your game" heading (fits with its rule and diamonds), room round the switch, the light that sweeps over it on opening and on a mode change, the slow breathing glow; the panel under it with no overlaps (4 best-score rows, the help text at the bottom); the cascade pop-up beside nothing else (under the best score) and Wild Gambit's pick-screen headings unchanged now that `Ornament` is shared. Earlier pass: the caption "Game mode (pick one)", Timed and 30 Moves as one control (touching halves, a gold diamond and glow on the mode you are playing, dim on the other), and that the panel below it (plaque, moves, pouch, buttons, divider, best scores, help text) still fits without overlaps after the 14 px shift; the tooltips; clicking the dim one starts a new game in that mode and swaps the brightness; the label text still fits in each half.
- **Gem Match hint and gem effects (full game restart for the shard sheet):** press Hint (and nothing shows by itself if you just wait): both gems clearly glow and bob (visible at a glance, not covered by neighbours), stop the moment you pick one; flying gem shards when gems clear (right colours, not too many, nothing left on screen afterwards); the faint gems behind the empty best-scores text; the gems under "Paused"; a new personal best: gems drop in with sparkles (and a plain game over with no best has no sparkles).
- **Gem Match game over (full game restart):** finish a game: the ribbon sits across the panel's top edge with "Well played!" readable on it, the title / score / best / Play again inside the panel's field, the gems peeking out below, the whole thing inside the board; the "Azeroth Almanac" byline beside the corner icon; no text colliding in the best-scores heading.
- **Gem Match selection glow:** click a gem: it gets a breathing gold glow and sits over its neighbours; clicking it again, swapping, or clicking another gem clears it; the hint's blue pulse and the special gems' glows still show.
- **Gem Match scores from group and friends:** two characters (or you and a friend) with the addon: play to a new best, the other sees your name on the list in blue (party) or green (friend); open the game while in a party or with friends online and they answer; a stranger's whisper is ignored; with the sharing option off nothing is sent or kept.
- **Gem Match window look (needs `/reload`; the board texture needs a full restart):** the dark background, the bigger corner icon in the gold elite frame, the wooden buttons (text fits, hover and press, Pause / Resume and Sound: on / off still change their words, the gold glow on the selected mode), the darker board; and that **Wild Gambit's buttons and corner icon still look exactly as before** (their code moved into the shared `WindowUtil.lua`).
- **Gem Match board (full game restart for the new texture):** the carved-oak board with the gems lined up in its sockets (top left and bottom right cells, and the right and bottom edges, not off by a few pixels), how dark the playfield is against the bright gems (say if it should go darker or lighter), the window's new size (838 x 620) against the side panel, the pause cover and game-over panel still over the grid, the board shake still moving the grid with the picture.
- **Wild Gambit round 2 (full game restart for the new textures):** Begin's size, lettering, breathing glow, sweeping light streak (stays inside the plank) and subtle gold sparkles (how many, how large and how fast they rise; not too busy next to the dealer button); the Back arrow without its ring, larger (only while it can be pressed; the dealer button still centred over it with room between them); the painted Back arrow (size in its ring, hover and press); the wooden coin tray under each player's hand (coin piles at the top and bottom ends, the middle stretched; the corners and the sides' carving not distorted, nothing cut off, cards sit well inside it); the spell card's new spot at the left.
- **Wild Gambit card scenes:** School of Fish and the Saltspittle murlocs now sit on the underwater painting (Puddlejumper, Warrior, Oracle, Muckdweller); other aquatic creatures (sharks, turtles, jellyfish, other murloc tribes) should too. Report any water creature still on a land scene.
- **Wild Gambit (0.46-0.49), from the latest screenshots:**
  - Header nameplates came out short and the score coin didn't show (0.48.0): make the plates taller, let the name run to the vs, score on the coin.
  - Holiday boards (0.49.0): the slots sit inside each board's stone frame (inner edges measured from the art).
  - Tutorial (0.47.0): the coach note over the bottom row, the gold glow following the cards, every step reachable.
  - Hand sizing (0.46.9): six cards at about 0.69 keep their spikes clear; growth as cards leave.
  - Stealth look: smoke layers rise, badge at the frame's left edge; the zoomed hidden card keeps it.
  - "Blocked from an action" popup (SpellStopCasting on Escape / logout): fixed in 0.49.1 (StaticPopupDialogs was being reassigned). Confirm it no longer appears; db.diag keeps the latest 30 blocks.
- **Open:** Logo_MurlocTacToe / Logo_GemMatch art for the flight prompt; Dark Portal board with new art.

## Review fixes (0.62.0 - 0.64.1, 2026-10-07) 🧪

A review of everything since the dungeon module, built in three parts: 0.62.0 must-fixes and player-match safety (pick cap, paced messages, resends, heartbeats, cancelled games, guards against abandoning a game); 0.63.0 character-only gaps, settings-profile whitelist, Healer Assist fixes, slash help; 0.64.0 speed-ups, dead code and old data removed, polish; 0.64.1 friendly NPCs' interact nameplates hidden when friendly nameplates are off. Details in `CHANGELOG.md`; checks in `docs/TEST_CHECKLIST.md`.

Decided 2026-10-07: the Combat Journal companion is dropped; chat item links don't count as discovered; rares use the boss tier counts.

## Housekeeping

- Removed in 0.69.0: `dev/AlmanacProbe`, `/aa maptest`, `/aa seeddungeons` and `/aa wgdebug` (the code is in git history). `/aa art` (ArtScan) stays for art work.
- Tasks: GitHub Issues and the project board (`docs/ROADMAP.md`). History: `CHANGELOG.md`. Design: `docs/DESIGN.md`. In-game checks: `docs/TEST_CHECKLIST.md`.
