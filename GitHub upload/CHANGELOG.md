# Changelog

What changed in each version, newest first. Collected from the old task list (now `docs/DESIGN.md`) on 2026-10-07; from now on each release adds its own section at the top.

Testing status isn't tracked here: see `docs/TEST_CHECKLIST.md` and the Issues board on GitHub.

## 1.5.3 (2026-12-11)

- **Map & Quest Log: the Almanac's book on the selected quest.** Next to Back, above the quest on the right. Click it to open that quest on the Almanac's Quests page; the map closes (except in combat). Test: `test_quest_map_book.py`.
- **Talent Planner: the talent trees as the game has them now.** New talentsforever.com data (2026-12-08), with Blizzard's hotfixes up to 4 December. Druid Balance: Improved Wrath is now Starlight Wrath, Improved Moonfire is now Moon and Stars, Dreamstate replaces Moonfury, Improved Starfire has 2 ranks instead of 5, and Vengeance has a new prerequisite. Updated rank texts for every class but Mage and Warrior. Saved Druid builds move onto the new tree: points follow the renamed talents, and the planner says which builds lost points. Builds whose talents didn't move are no longer counted as moved. Test: `test_talent_migrate.py`.
- **Gathering: the right Mining level for the top ores.** Truesilver showed Mining 205 instead of 230, Small and Ooze Covered Thorium 230 instead of 245, Rich, Ooze Covered Rich and Hakkari Thorium 255 instead of 275. The levels came from a later expansion's lock table, which lowered those ores; every herb and the other ores were already right. Test: `test_ore_levels.py`.
- **Quests page: the quest on the right no longer jumps back to the top.** The page redraws on every quest log change, which the game sends constantly while you play, and each redraw started the quest from the top. Redrawing the quest already shown now keeps your place; opening a different quest still starts at the top. Test: `test_quest_detail_scroll.py`.
- **Talent Planner: a default build.** Builds > a saved build > Use as default: the Planner opens on that build for this character each time the Talents window is opened. An unsaved plan is never replaced by it, and switching between the window's tabs leaves what you're looking at. The menu and the footer mark it "(default)"; Stop using as default undoes it. Also fixed: a saved build on the Planner when the game's trees are read (a few seconds after login) keeps its point order. Test: `test_talent_default.py`.
- Healer Assist: a pet's line of buttons under its owner's (when the pet has no frame of its own) now has the pet's green paw print in front, and hovering the paw names the pet. It was being read as an extra line of buttons.

## 1.5.2 (2026-11-14)

- **Quest Targeter: badges line up with the game's quest icons.** Each target badge beside the quest tracker was centred on the quest title's text and set a fixed distance from the tracker's edge, so some sat a few pixels below the game's own "?", "!" or "..." icon on the same row. Now the game's icon for that quest is found (the small square one just left of the title, level with its first line) and the badge shares its centre, a set 6 px to its left; where no icon is found, the badge is placed as before. A badge showing a creature's face now crops its portrait a little tighter and nearer the face, so the face sits in the middle of the circle the way the "?" does (the game's portraits put it up and to the left). A turn-in's "?" is now the game's own: the badge copies the icon the tracker drew for that quest (its ring and its "?", texture by texture, scaled down), as does the small "?" in a face badge's corner; where the game's icon can't be found the badge keeps its old look. Test: `test_qt_badge_align.py`.
- **Quest Targeter: no more "blocked from an action" popup on repeated clicks.** When a click landed on a mob someone else had tagged, the targeter dropped it with `ClearTarget`, which the game forbids an addon in combat: clicking the target button again mid-fight brought up "AzerothAlmanac has been blocked from an action only available to the Blizzard UI". Now the target is only dropped out of combat; in a fight it stays, and the chat note says "<mob> is someone else's: targets can't be changed for you mid-fight." Test: `test_qt_taken_guard.py`.
- **Wings & Whispers: a flight bar with a countdown, roomier text, and the landing card goes when you walk off.** The take-off card's progress line under the creature's name is now a bar (13 px, was a 2 px hairline) with the time left counting down inside it ("1:35", then "landing" once it's due), solid for most of its length and fading away to the right; the title and words start below it. The words and the Fun Fact have a little more space between lines and under their headings. The landing card closes as soon as you start moving (not in its first half second, so the landing itself can't close it); the take-off card still stays until you close it or land. Tests: `test_wings_panel.py`.
- **"XP to level" moved clear of the gryphon.** The label on the experience bar ("7,067 XP to level 23") ended 6 px from the bar's right end, where the action bar's gryphon statue covers it; it now ends 80 px in.
- **Bag pins: items stay in their slots through Cleanup.** Alt+click an item in your bags to pin it to the slot it's in (a small pin shows in the slot's corner, and stays while the item is used up); Alt+click again to unpin. The game's Cleanup still sorts everything; once the bags have settled the pinned items are moved back to their slots, one swap at a time (whatever Cleanup put there trades places with them). A pin follows the item, so it comes back wherever Cleanup took it; an item that isn't in your bags is left alone. Per character. Settings > Bags and bank > Bag pins: the switch (on) and Unpin everything. New file `QoL/BagPins.lua`: needs a full game restart. Test: `test_bag_pins.py`.
- **Tank's target: a group with no tank role set.** A pickup group often never sets roles, and with nobody in the tank role there was no tank to follow. Now, in a party with no tank role, the member holding the mobs in a fight (the game's own threat check) is followed. A warrior, paladin, druid or death knight is kept as the tank until the group changes or someone gets the tank role; anyone else only while they hold the mobs. And so the next failure can be read without anyone typing `/aa tank why` at the right moment, the same step-by-step lines are written to the saved data (the latest 10, `qol.tankWhy`) inside instances: in a fight with nothing marked (at most every 30 s), once per visit when a mark shows, and each time you type `/aa tank why`, which now also lists the group's roles and threat and each lookup on its own. Test: `test_tank_target.py`.
- **Tank's target: `/aa tank why`, and not yet in dungeons.** Inside dungeons this client won't tell addons which mob another player has targeted (the lookups are refused, checked in game on 2026-11-14), so the mark and the purple lock-on show out in the world but not in dungeons. The mark now finds the tank's target's nameplate three ways (the game's lookup of the tank's target, by GUID, by comparing plates), and an answer the game keeps secret no longer counts as "no". New: **`/aa tank why`** says, step by step, what the game tells the mark (the tank found or not, their target, whether its nameplate was found and how); `/aa tank` opens its settings. Test: `test_tank_target.py`.

- **Tank's target: a Red glow look.** A fourth choice in Settings > Group Settings > Tank's target > Look: a red halo round the tank's target's health bar, slowly breathing brighter and dimmer. It's the nearest an addon can get to the game's red selection circle (addons can't draw on the ground). Marker above stays the default; a plate without a health bar to go round gets the marker whatever the look. Test: `test_tank_target.py`.
- **Healer Assist: move, resize and reorganize.** Settings > Healer Assist: a new **Spell buttons** list puts your spells' buttons in the order you choose (Up / Down beside each) and hides any you untick (a hidden spell isn't suggested or flashed either); Reset order puts the class's order back. Under Where the icons show: **Space between icons** (0-10 px), **Move the icons sideways** and **up or down** (the icons beside the portraits, -200 to 200 px; the window still drags), and **Window size** (50-200%, the window and its icons together). Your order is saved whole, so it holds as you learn new spells (they join at the end). Test: `test_heal_layout.py`.
- **Quest counts beside zone names.** How many quests you have in each zone, in gold just after the zone's name: on the Almanac's Quests page ("Duskwood (3)", the grey number on the right still counts every quest the Almanac knows there) and in the game's own quest log ("Duskwood (9)"). Settings > Quests > Quest counts beside zone names (on). The game's log isn't changed: the count is a label of ours placed just past the heading's text after the log redraws. New file `QoL/QuestLogCounts.lua`: needs a full game restart. Test: `test_quest_zone_counts.py`.
- **Characters > Auctions: the total.** The Posted auctions heading now says what they're all worth, adding up the prices listed (the buyout, else the bid), and what you'd get after the auction house's 5% cut: "7 · total 59s (56s after the 5% cut, seen 1m ago)". Test: `test_auctions_total.py`.
- **Alt+Right-click to sell: matches the lowest live price again.** When an item went into the sell frame before the auction house's search was back, it was priced from your last scan; when the live listings then arrived, they were only looked at if the price box had changed, and often it hadn't, so the item went up at the old scan's price instead of the lowest listed. The live listings are now read every time, whatever the box holds (live beats the last scan). For items that aren't commodities, the listings are found by the item's full key from the sell frame (they were looked up by its bare ID, which finds nothing for items with an item level, leaving the game's own suggestion). Test: `test_auction_post.py`.
- **People: the search for a vendor's or trainer's lists, always in view.** The "Search what they teach and sell" box (1.5.1) was at the top of the scrolling page under the Wild Gambit card, so on a long list it scrolled away and was easy to miss. It now sits in the window's top bar beside the page's own search, over the person's page, and stays put while you scroll; it shows for anyone who teaches or sells something. Test: `test_people_stock_search.py`.
- **People: search by what they sell or teach.** The People page's search also finds people by the names of what they sell and teach: "crusader" now lists the blacksmith selling Plans: Crusader's Silvered Chain Leggings (it found no one before, as no one's name or title held it). Opening someone found that way opens their lists already searched, so the plans are what you see; found by their own name, their lists open whole. Test: `test_people_stock_search.py`.
- **Tank's target: a purple glow, and "you're on it".** The Outline look is now **Soft glow**: just a glow round the tank's target's health bar, no hard outline, in the game's epic purple by default (a colour still at the old default blue moves over once; one you picked stays): Settings > Group Settings > Tank's target > Glow strength, Soft / Strong. And when **your** target is a tank's target, it shows: that mob's nameplate gets a bigger, brighter purple glow, pulsing (no frame), and your Target frame a purple halo (which shows even when the mob's nameplate is out of range); both go as soon as you or the tank switch. Settings: Glow colour, Glow strength, Show when my target is the tank's target, with Brighter glow on its nameplate and Glow round my Target frame (all on). These are the addon's own frames: the game's nameplate highlight and Target frame aren't changed. Test: `test_tank_target.py`.
- **Characters > Auctions: new auctions show up.** The list was only read when the Auction House sent its list of your auctions, which it does on opening and not always after you post, so an auction posted while it was open could be missing until the next visit. Now, while the Auction House is open, your auctions are asked for again and re-read just after you post or cancel one and each time you open its Auctions tab. Closing the Auction House never empties the list. Test: `test_auctions_rescan.py`.
- **Other healers' targets, marked on the group's frames.** In a group with another healer, the member they've selected gets a small badge on the top edge of their unit frame (yours, a party frame or a raid frame): the healer cross and the healer's name in class colour ("+1" when two healers are on them). While their heal is on its way the badge lights up and a soft green glow pulses round the frame, so a backup healer can pick someone else and two heals don't land on the same person. Where a heal is going is read from the game's incoming heals per healer, so a heal cast by mouseover, a click on a frame or a macro is caught too; where the game won't say, a heal cast while someone is selected counts as on them. A healer is anyone in the healer role or, with no role set, a priest, druid, paladin or shaman (not you). In combat it's read every 0.25 seconds, out of combat on the game's events. Settings > Healer Assist > Other healers' targets: the switch (on), Also who they've selected (on), the green glow (on), the healer's name (on), Preview. New file `QoL/HealerTarget.lua`: needs a full game restart. Test: `test_healer_target.py`.
- **Wild Gambit: a win that earns no card says why, and the table offers opponents whose wins count.** A creature in your Creatures records counts as an enemy unless the game said otherwise when you met it, and an enemy's card comes with your first kill: wins before that are kept and count once you have it, but the game said nothing, so a win looked like a missing reward. A win like that now says so in chat ("Kobold is an enemy: its card comes with your first kill of one. Your 2 wins against it will count then."). The opponent the table picks from your Almanac (with no one about) is now one whose card you already hold, where there are any: the Almanac doesn't keep a creature's standing, so these always counted as enemies. Friendly NPCs (guards, innkeepers, vendors) still earn their card from the first win. Test: `test_wg_cards.py`.
- **Your Deck: a New section.** At the top of Your Deck, under the stats: the cards you've earned, or that have gone up a tier, since you last opened the page, with a green "New" heading and a count. They stay in their creature-type sections too. The section stays put while you look (starring or sorting doesn't clear it) and is empty on your next visit. The first visit after this update marks your whole collection as seen. Test: `test_deck_page.py`.

- **No more dungeon discoveries announced days later.** Inside dungeons the game hides creatures' names, so a looted corpse is recorded as "Unknown creature" and its name asked for once you're outside. The game often can't answer straight away, and the question is asked again at every zone change, so the answer, and a "new discovery" alert with it, could come days later anywhere (a player got a burst of Deadmines creatures while nowhere near it). Now a name that arrives more than an hour after the corpse is filled in quietly: no alert, and its journal line goes in at the time of the corpse, among that run's lines. A creature already known by that name (a boss announced when its encounter started) gets no alert or second journal line at all. Test: `test_late_names.py`.
- **Crafting profit in the recipe list: per item, not per day.** Each recipe's badge on the profession window now shows the profit for each item made, marked "ea" ("+2.6s ea"), and the estimated daily sales no longer sit beside it, where "+2.6s ~136/d" read as profit per day. A recipe that makes several items at once had shown the profit for the whole craft; it's now split per item. Top profits shows the same, and its "profit x daily sales" ranking now multiplies profit per item by items sold a day (it had used the whole craft's profit, overrating recipes that make more than one). Daily sales are still on the recipe's Crafting profit card ("Sells about") and in the Top profits tooltips. Test: `test_crafting_badges.py`.

## 1.5.1 (2026-11-08)

- **`/aa xp [name]`: ask another Almanac player how far they are through their level.** The same question as "Ask how far to their next level" in a player's right-click menu, typed: `/aa xp Name`, or `/aa xp` with a player targeted (`/aa exp` and `/aa level` work too). Where the menu just leaves its entry out, the command says why it can't ask: no name and no target, your own name, a target already at the top level, someone the Almanac hasn't met lately, or a copy too old (or too new) to answer. Their sharing settings decide the answer, as before. Listed in `/aa help`. Test: `test_slash_xp.py`; `test_smoke.py` runs it too.
- **Talent Planner: WoW Forever's new talent trees.** Regenerated from talentsforever.com's data of 2026-11-04 (WoW Forever client build 1.60.1.70755; it was 2026-10-16, build 1.60.1.70425). 24 talents are new, 23 are gone, 5 changed tree, 64 moved within their tree and 20 changed their rank count; 84 others have new text. The biggest changes: **Paladin** (all three trees: Divine Intellect moves to Protection, Unyielding Faith to Retribution and Holy Conduit to Holy; Holy gains Oath of Light and Boundless Light, Protection Stoicism and Shieldsworn, Retribution Turn Evil and Unsealed Wrath), **Rogue** (Combat loses Improved Eviscerate and Improved Sinister Strike for Coup de Grace, Efficient Strikes, Composure and Flash of Steel; Subtlety gains Quick Getaway, Boot Knife and Death Mark for Improved Distract, Quietus, Cutthroat and Thousand Cuts; Assassination's Murder becomes Blood Splatter), **Druid** (Furor and Heart of the Wild swap trees; Feral gains Lacerate and Predatory Discipline for Improved Shifting Power and Berserk; Restoration gains Bloom for Gift of the Earthmother), **Warrior** Fury (Reckless Swings and Improved Whirlwind for Raging Blows; Flurry 3 ranks), **Mage** (Accelerant and Precision; Arcane Focus, Improved Fireball, Elemental Precision and Piercing Ice gone), **Shaman** Elemental (Call of Thunder and Lightning Mastery replace Lava Burst and Elemental Mastery) and **Priest** Holy (Holy Binding replaces Binding Heal). Warlock is unchanged.
- **Talent Planner: saved builds move onto new trees.** A saved build is a digit per talent, so a tree update used to leave it on the wrong talents, or, when it no longer fit the rules, load it as an empty build (and saving over that lost it). Now the data names its client build and where each talent of the previous trees went, by name, even into another tree (the generator writes it); at login every build saved against older trees is moved over once, in the order its points were taken. What the new trees don't allow is left out (a talent that's gone, ranks over the new cap, a row no longer reachable): one chat line says how many builds moved and names the ones that lost points. The original is kept in the saved data (`old`). The trees the planner kept from the game are read again when the data changes rather than trusted. Test: `test_talent_migrate.py`.
- **The tank's target, marked on its nameplate.** In a group with a tank (the tank role, or a raid's main tank), the enemy each tank has targeted gets a tank shield with an arrow above its nameplate, all the time, and the mark follows the tank as they switch. In combat the tanks' targets are read every 0.25 seconds (the game's own "target changed" event can be late or missing for someone far off); out of combat the events alone do it, so nothing runs then. Two tanks in a raid: both targets marked. Nothing is marked when the tank has no target, targets something friendly, or is dead or offline. Works in dungeons and raids (only friendly nameplates are locked there); needs enemy nameplates on. Settings > Group Settings > Tank's target (`/aa settings tank`): the switch (on), the look (Marker above, Outline round the health bar outside Threat Monitor's edge, or Both), the outline colour, and Also when I'm the tank (off). Healer Assist's "is this a tank" check moved to a shared helper (`ns.IsTankUnit`) that both use. New file `QoL/TankTarget.lua`: needs a full game restart. Test: `test_tank_target.py`.
- **People: search what someone teaches and sells.** A person's page with a Training or For sale list (vendors, trainers, profession trainers who also sell patterns) has a search box above the lists. Typing filters both as you type, by name and regardless of capitals ("belt" keeps Justicar's Belt and Pattern: Hillman's Belt); the headings say how many are left ("For sale (1 of 82)"), and a list with nothing matching says so. The search clears when you open someone else. Test: `test_people_stock_search.py`.
- **Search everything from any page's search box.** Each page still filters itself as you type; now a panel under the box also lists what the rest of the Almanac holds that matches: creatures, items, quests, people and flight paths, places and their areas, dungeons, gathering nodes and fishing waters, profession recipes and class spells, grouped by page with the most matches first and the two closest names under each of the first four. Click a name to open it on its page; click a page's heading to open that page with your search already in its box. Journal text and every character's bags and bank are searched by their own pages, so the panel offers "Look in the Journal" and "Look in your characters' bags and bank" to open them with the search. It waits for two letters and a moment's pause, leaves out the page you're on, and closes when you leave the box. New file `UI/SearchAll.lua`: needs a full game restart. Test: `test_search_all.py`.

## 1.5.0 (2026-11-04)

- **Your Deck: a stats strip, Your hand, and sections.** The deck screen is no longer one long grid. A **stats strip** on top shows how many cards you hold and their total power, how many are at each tier (Fought to Legendary, in the tier colours) and your strongest card. **Your hand** is a shelf of the five cards you've starred, with a dashed "Star a card" slot for each one still to choose, so starring shows. Below it your cards sit in a **section for each creature type** (the biggest first), each with a banner and its card count; starred cards are in the hand, not repeated. Searching, a tier filter or Starred only still give the plain grid of what matches. Same sort, same click to star. Test: `test_deck_page.py`.

- **Quest Targeter: never lands on someone else's mob.** The target button could still leave you on a mob another player had tagged or was fighting: the macro is only as fresh as the last nameplate scan, and it can't change in combat. Now every click first rescans the nameplates and rewrites the macros (out of combat), and afterwards checks what was selected: a mob that's tapped by someone else, or in combat with someone who isn't you or your group, is dropped as your target ("Skipped Nightsaber: someone else is fighting it."), and the next click picks another. A mob fighting you stays selected. Tests: `test_qt_taken_guard.py`.

- **Wild Gambit result banner: text inside the frame** (Shannon's file). "Against Artanis Olaris: 1 won, 0 lost, 0 drawn" wrapped onto a third line over the banner's frame. It is now two short lines ("5 - 4  vs Artanis Olaris" and "1 won, 0 lost, 0 drawn"), long names are cut with "...", and the text can no longer wrap.

- **Creatures page: a Wild Gambit button.** The full painted Wild Gambit logo (three cards, coin and vines, 56 px, no box) sits at the left end of the bar above the creature list (the back arrow and crumb follow it, Cards and List stay on the right) and opens your deck; the bar over the list is taller to hold it. (The first version did nothing but click until Wild Gambit's window had been opened once, because the deck lives inside that window and the window is only built the first time it opens; the button now opens the window first. Test: `test_creatures_deck_button.py`.)

- **Welcome guide: "Already built in", and what runs by itself.** A new page 3 lists twelve things the Almanac already does (navigation arrow, Quest Targeter, every character's bags, auction prices, crafting profit, item tooltips, disenchant values, Talent Planner, flight timers, gathering, spell ranks, group tools), each a click that opens its settings; `/aa features` shows it again any time (listed in Settings > General > Slash commands). The Helpers page now has the switches for sharing flight times with your guild and group and auction sales with your guild, and the group page the keyword auto-invite ("inv") and joining group invites from friends and guild members: all were on by default and weren't mentioned. Nothing's default changed. Guide is now 8 pages.

- **Item tooltips: item level and a Journal line.** Item tooltips get two more lines beside the vendor, auction and disenchant ones. **Item level** on gear, only when the game's own tooltip doesn't already show it. **Journal** says whether the item is in your Almanac and how it was first found ("looted from Defias Pillager", "bought", "crafted"...), or "not in your journal yet" for an uncommon-or-better item you haven't come across (chat links, auction listings, vendors). New file `QoL/ItemTips.lua`; Settings > Economy > Item tooltips (both on). Needs a full game restart (new file).

## 1.4.0 (2026-10-23)

- **Snow painted onto the gold dragon itself.** The cap was a round dome, and a dome on a
  dragon-shaped ornament is only ever approximate - first a hat on the icon, then a dusting
  floating above the dragon's back. The ring is Blizzard's own art
  (`UI-HUD-UnitFrame-Target-PortraitOn-Boss-Gold-Winged`), so it cannot be replaced, only drawn
  over: what was wanted back from the painter was snow *alone*, lying where it would lie on that
  particular dragon. It now lies along the neck and over the head, on the upper edge of the wing,
  with icicles under the jaw and off the wing.
  The painter repaints rather than edits, so what came back was its own picture at its own size
  (1024 x 559, not the square reference). `tools/build_emblem_snow.py` registers it against a
  screenshot of the real emblem by correlating **gradient** pictures - the palette is a repaint but
  the shapes are not - and the two agree closely enough to lie on top of one another. The snow is
  then keyed out by colour, which separates cleanly because nothing else in the picture is white or
  pale blue. Two things came out: the bank of ground snow the painting stood the ring on, and a
  couple of icicles hanging past the wing tip where the real ring has nothing to hang from.
  The texture is cut to the ornament's own box, so the game simply gives it the ring's corners
  (`SetAllPoints`). A client with only the plain round ring gets none - a dragon's worth of snow on
  a bare circle would hang in the air beside it - and `Season_Emblem_Sprig`, the dome it replaces,
  is retired.

- **The emblem's cap sits on the ring, not on the icon.** Lifting it onto the crown was not enough
  on its own: at 78 px it was still wide enough to lie across the icon, so it read as a hat on the
  murloc with the gold dragon bare all round it. At 52 px it is about 42 px of snow on a ring 118
  px across - a dusting on the ornament rather than a cap on what the ornament frames. A round cap
  on a dragon-shaped ring will only ever be approximate; snow painted onto the ring's own
  silhouette would be better, and wants a clean screenshot of the emblem to work from.

- **The painted long drift is in**, one continuous run across the window's top with no repeat in
  it. It needed putting in proportion first. A drift drawn across a whole window wants to be about
  eighteen times as wide as it is tall; the render's painted content is **975 x 237, nearer four to
  one** - good snow, but three times too deep for its length, with icicles hanging half the
  picture. Drawn full width that is a 58 px band with icicles 180 px below it, straight over the
  Journal's own buttons.
  `normalise_strip` squeezes the ridge and the icicles by **different amounts** - the ridge gently,
  the icicles hard - rather than the picture equally, which would have left the icicles fat and
  stubby. The snow keeps its shape, the icicles keep their taper, and only their reach changes:
  975 x 229 becomes 975 x 54. A strip that comes back as one unbroken run across its whole width is
  detected and treated this way; anything made of separate drifts is composed as before.

- **One long drift across the window's top, scaled with it** (Shannon: "would one long image that
  just scales with the window not be better?" - it is). It has been three things: one drift tiled
  edge to edge, which read as a white streak; a sheet of four laid as separate patches, which read
  as placed copies, because the eye finds the arrangement before it finds the snow. A single long
  picture has no repeat in it to find, and is far less code besides.
  It is scaled **uniformly** - the height follows the width - so nothing is ever stretched
  sideways: a narrow window gets finer snow, which nobody notices, rather than fat stubby icicles,
  which everybody does. Clamped between 26 and 62 px for the narrowest and widest windows.
  Until a long one is painted, `long_strip` composes one from the four-drift sheet with the icicles
  shortened, since at a size where the snow read properly they hung over the window's own buttons.
  The prompt for a painted one is in `docs/ART_ASSETS.md`.

- **The painted sheet of drifts is in**: four drifts actually painted apart, so no two patches
  along a window's top are the same picture. Taking it needed more than keying:
  - **The drifts are found, not counted.** Asked for four panels, the render has five runs of paint
    - the "broken ridge with a gap" was painted as two clumps, which is right - and that gap is no
    wider than the gaps between panels, about eleven pixels either way, so no threshold tells them
    apart. `sheet_from_drifts` takes the widest four instead.
  - **Each drift gets an equal cell, ridges aligned along the top**, padded rather than stretched,
    keeping the scale they were painted at relative to each other. That is what makes one read as
    deep and heavy and another as shallow.
  - **A cell is nearly square** (246 x 238), because one drift's icicle hangs three times the depth
    of its own ridge. So `stripH` is the cell's height now, not the ridge's: at 92 the ridges come
    out around 19 px with the icicles below them, and the texture is 1024 x 256 rather than
    1024 x 64, which was squashing the cells fourfold.

- **Each drift along the window's top is a different drift** (Shannon: "it just looks kind of like
  a lazy copy and paste job"). Laying the snow as separate patches fixed the ribbon, but every
  patch still drew the same picture, and scaling and flipping it does not hide that - the eye finds
  the repeat before it finds the snow. The texture is a **sheet of four** now and each patch draws
  a different one. Until four are painted apart, the converter builds the sheet out of the single
  painting by taking four overlapping stretches of it and mirroring every other one, which gives
  each patch its own icicles. The prompt for a properly painted sheet is in `docs/ART_ASSETS.md`.

- **The snow lies in drifts, not a ribbon** (Shannon: "the snow drift across the window frame just
  looks too in-organic, just like a white streak mostly"). Softening its top edge helped but could
  not fix it: one picture tiled edge to edge is a continuous band of white, and snow does not do
  that - it gathers in drifts with bare frame between them. It is laid as separate patches now,
  each a different width, depth and facing, with gaps, placed from a fixed jitter list so a window
  looks the same each time it opens. Two patches on a narrow window, up to seven on a wide one.
  The texture now **fades away at both ends** as well as at the top (`soften_ends`), so each drift
  tapers into the frame instead of being cut off; the tiling cross-fade it used to need is gone.

- **The snow drift is softer** (Shannon: "the top snow drift looks a little harsh"). The harshness
  was a hard edge, not brightness: the painted drift runs to the very top of its picture, so drawn
  at 30 px it ended in a straight horizontal cut of white across the window. `soften_top` in
  `tools/build_season_decor.py` takes the alpha smoothly to nothing over the top fifth of the
  texture, so the snow appears to come out from under the window's own border - which is where it
  would have settled. It is also drawn a little taller (34 px) and a little short of full strength
  (88%).

- **The seasonal dress stays inside the window** (Shannon: "the effects need to be constrained to
  inside of the window outline"). It was anchored to the whole frame, so the drift lay over the
  title bar and the frost bled past the rounded corners. It is inset to the window's own border
  now, everything is anchored to that inset frame - including the flakes, which measure it rather
  than the window - and the frame clips its children where the client supports it.
- **The cap sits on the emblem's crown** rather than across the middle of it (Shannon: "the snowcap
  looks funny sitting on the icon where the gold elite dragon is above it with no snow"). Snow
  settles on the topmost thing, and the topmost thing is the gold dragon ring, not the icon inside
  it. The cap is smaller and lifted so its own middle lands at about the ring's top edge.

- **The painted seasonal dress is in**: the snow drift, the frost corner and both caps are
  Shannon's renders now rather than generated placeholders. Three things had to change to take
  them:
  - **The background key.** `art_convert.key_magenta` measures how magenta a pixel is, which suits
    pure #FF00FF. These came back on a muted pink, around (175, 55, 140), which that test scores at
    0.21 - it would have left the background four fifths opaque. `key_background` keys by distance
    from whatever colour the border actually is, and divides the background back out of the edge
    pixels, without which every edge keeps a pink fringe.
  - **The drift now repeats to fit the window.** It was a fixed three times across, and the strip
    is stretched to the window's width, so on a 900 px window a 4:1 picture was drawn at 11:1 - the
    snow read as a line with a few stray icicles. The number of repeats follows the width now, and
    is recalculated when a window is resized.
  - **The frost was overwhelming.** Painted frost is far denser than the generated placeholder, and
    four dense corners are all you can look at; it is drawn at 88 px and 45% alpha.
  The second cap render is kept as `docs/art_source/Season_Emblem_Sprig_alt.png` - flatter and
  whiter than the one in use, which has the blue-grey shading that gives it some volume. Swapping
  is one file copy and one run of the tool.

- **The caps of snow are snow-shaped now** (Shannon: "the minimap snow cap looks silly... we need
  something more organic along the top side, as it's fallen on a rounded object"). The first pass
  filled downwards from the top of its texture, which gives a white block with a flat top - not
  what snow does on a dome. It is cut from two shapes instead: a disc a little larger than the
  thing it caps, with a lumpy edge, and everything above a wavy line across it, with a few drips
  hanging under. So the top follows the curve it has settled on and the bottom is where the snow
  stops. The art leaves room above its own disc, so it is drawn **wider than the circle it caps** -
  at the socket's 84 the snow was being cut off at the top.
- **Wild Gambit's emblem was the one without snow**, and the reason was not its own: an emblem's cap
  was decided once, when the window was first built, so any window opened before `/aa season` was
  typed never got one however often the season turned afterwards. Emblems are now remembered weakly
  and redressed with everything else (`ns.RedressEmblem`). Covered by a test that builds an emblem
  out of season, turns the season on, and checks the snow arrives.

- **The Almanac itself dresses for a holiday**, not only the three games' boards (Shannon: "winter
  touches to the Almanac"). A drift of snow along the top edge, frost creeping in at the four
  corners, a few flakes drifting inside, a cap of snow on the round gold emblem, and one on the
  minimap button - the only piece that shows when nothing of the Almanac is open. It hangs off
  `ns.DressForSeason` in `QoL/WindowUtil.lua`, called from two places: `ns.NativeWindow`, which
  builds the chrome for Wild Gambit, Gem Match, Murloc Tac Toe, Welcome and the update notice, and
  the main window's own `Build`, where every page already lives in one frame. It draws above the
  border and never takes the mouse, so it cannot swallow a click, and the windows are held weakly
  so closing one does not leak it. A **table of holidays, not code written for Winter Veil**:
  Hallow's End costs art and a row. **Seasonal decoration** in Settings turns it off, separately
  from the games' "Holiday boards", and `/aa season` redraws it. The four textures are placeholders
  from `tools/build_season_decor.py`, so the code could be finished and judged before the art
  exists.
- **A seasonal champion is offered only during its own holiday** (Shannon: "ensure the champions
  for Murloc Tac Toe that are for Halloween are not still available after halloween, or for
  Winter's Veil"). The rule was already right - and a champion chosen in season already falls back
  to the murloc out of it - but `/aa mtt season` **wrote its "show them all year" switch to the
  saved variables**, so a single use of it while testing left every seasonal champion offered all
  year on that character, for good. It is a session switch now, exactly as `/aa season`'s pretend
  holiday is and for the same reason, and one saved by an older version is cleared on login.
  Test: `dev/tests/test_mtt_seasonal_champions.py`.

- **Wild Gambit's Winter Veil board is in** - the sixth painting, and the first that could be used
  as it came. The sticking point was never style, it was arithmetic: the card grid needs a bare
  panel of about 624 x 705 of a 1024 square, which leaves a border near 200 px, and every earlier
  render drew its corner medallions about 290 px across. A 290 px disc cannot sit in a 200 px band
  without hanging over the panel, so each one either kept its ornaments and fouled the corner cards
  or obeyed and shrank the panel until `ApplyBoard` had to magnify the picture and run its frame
  over the hand columns. This one draws the medallions small enough to fit the border, so its bare
  panel is **668 x 801** and nothing has to be moved. The art is drawn **553 x 629** into the
  552 x 628 the window allows - no spill, no cropped bottom edge - and the nearest card sits
  **23 px** inside the stone. A second render of the same brief is kept as
  `docs/art_source/Board_WinterVeil_alt.png` if the denser garland is preferred; swapping is one
  conversion and one `inner`.
- `tools/build_wg_board_slab.py` imposes a clean rectangular panel on a painting that has none, by
  laying a slab over the middle and letting the ornaments tuck behind its edge, keeping the
  painting's own stone everywhere but the four corners. It was written for the fifth render and is
  no longer needed, but it is kept: it is the answer when a painting is close and only fouls its
  corners.

- **Gem Match's Winter Veil board, repainted** (Shannon: "the cropping on the top especially... too
  clean looking, losing some of the texture, making it look too flat"). The sockets are chiselled
  hollows now, bevelled and shadowed, rather than squares drawn on flat ice. It also needs
  **essentially no scaling**: its grid came back within 2% of where the game draws the gems, against
  the first painting's tenth, so nothing is enlarged and nothing is cropped - which is what the
  "cropping on the top" was. Fine detail measures 10.07, against 9.29 for the board it replaces and
  4.78 for the ordinary Gem Match board. The lantern covered three sockets in the bottom right
  corner and was patched out: the sockets are a regular lattice of identical squares, so clean ones
  were cloned over it and the frame mirrored from the other side. It was then **cut out and set
  back down on the frame band to the right of the grid**, where it can light the board without
  covering any of it (Shannon: "I do indeed like the lantern here if possible"). The raw render is
  kept beside the source as `GemMatch_Board_WinterVeil_v2-raw.webp`.
- The board's grid is now measured by **fitting a lattice to the sockets' centroids**, not by
  thresholding their edges (`GEM_PAINTED`, `tools/build_winterveil_art.py`). The sockets are
  bevelled - shadow on the upper left, highlight on the lower right - so any brightness threshold
  reports them as sitting further down and right than they do, by a good 25 px a side. That is why
  the gems sat up and left of their sockets in game. A centroid fit is blind to the bevel: it
  deviates 2.2 px at worst across all eight columns, and the sockets now land **0.3 px** from the
  gems' own grid - under a fifth of a pixel on screen.

- **The deck on the Wild Gambit table wears the holiday's card back** (Shannon, in game: the deck
  was still the Almanac compass with Winter Veil on). It was the one card back the holiday did not
  reach, and not for the reason it looked: the deck lying on the table's corner is **painted into
  the felt** (`Media/Background_Pick`), not drawn as a card, so nothing in the UI could retint it.
  `tools/build_deck_card.py` already lifts that painted card onto its own texture so it can rise
  under the mouse; the new `tools/build_deck_card_season.py` makes the same cut and warps a holiday
  card back onto the card's own four corners - read off the cut's silhouette, since for a leaning
  rectangle the topmost, rightmost, bottommost and leftmost pixels are its corners - carrying the
  painted card's light over it so it does not read as a sticker. The UI then simply leaves that
  cut-out showing all the time during the holiday, exactly over the card it was cut from.
  `Media/Deck_Card_WinterVeil.tga`, `WG:DressDeck` in `QoL/WildGambitDeck.lua`.
- **Murloc Tac Toe: the champion tooltip no longer covers the champions** (Shannon: "the tool tip
  when choosing a champion really gets in the way here"). Anchored to the arrow button, it opened
  upwards over the two champion cards - the very thing it was describing. It sits beside the
  window now.
- `tools/build_deck_card.py` is **in the repo** at last. It built a texture that has shipped since
  0.70.0 and existed only on Shannon's machine.

- **`/aa season`: see a holiday's dress out of season** (Shannon: "can we do a command to preview
  all of the winter veil updates?"). `/aa season winterveil` pretends the Feast of Winter Veil is
  on **everywhere at once** - Wild Gambit's board, card back and table, Murloc Tac Toe's board,
  divider, pile, motes and seasonal champions, and Gem Match's board - and redraws whatever is
  open. `hallowsend` does the same for that one, `plain` pretends no holiday is on, and `off`
  follows the calendar again. It works because the three games already share one calendar check
  (`ns.HolidayNow`), so the pretend goes in there and reaches all of them.
  **Nothing is saved**: a `/reload` puts it back to the real date, deliberately - a pretend holiday
  that outlived its session would be mistaken for a bug months later. `/aa mtt season` still works
  for Murloc Tac Toe alone. Test: `dev/tests/test_season_preview.py`.

- **Gem Match dresses for a holiday too** (Shannon). It was the only one of the three games with no
  seasonal code at all; it now takes a board painted for the season, by the same calendar check
  (`SEASON_BOARD` in `QoL/GemMatch.lua`). A holiday with no board of its own is simply not listed
  and the ordinary board stays, so Hallow's End is unchanged until there is art for it.
- **Wild Gambit: a holiday dresses the whole table** (Shannon). The Feast of Winter Veil adds a card
  back and a table to the pickers, and the switch that already swaps the board ("Holiday boards")
  now swaps those too, so during the holiday the board, the back and the table change together and
  the ones you picked come back when it ends. `WG:BackKey` / `WG:TableKey` (on `WG`, not locals:
  that file is at Lua's 200 locals per scope). Holidays with no art of their own are absent from
  the lists and nothing changes for them.
- **Wild Gambit's Winter Veil table** (`Media/Window_WinterVeil.tga`): a dark snow-dusted timber
  table with fir, holly, bells and a low candle round its edges, matched to the tavern table's own
  dimness (mean 41 against its 44) so the players' names and scores still read over it.
- **Wild Gambit's Winter Veil card back** (`Media/CardBack_WinterVeil.tga`): a gold stag medallion
  in a fir wreath on a frost-fern damask, in the same scheme as the Almanac and Wild backs - cream
  border, gold rule, corner ornaments, one round medallion. `tools/build_winterveil_art.py`
  stretches the 3 x 4 painting onto the 256 x 512 sheet the game squashes back, and wears its outer
  edge the way `art_convert.parchment` wears the dungeon card, because neither of the other two
  backs is a clean rectangle: they are nibbled and torn and barely opaque at the outermost row.
- **Gem Match's Winter Veil board** (`Media/GemMatch_Board_WinterVeil.tga`): the frozen pond in a
  gilded oak frame, with a garland and bells over the top and a lantern on the lower corner. Its
  painted grid was about a tenth smaller than the places the code draws the gems, so
  `tools/build_winterveil_art.py` scales and shifts it onto them - every gem now sits in a socket,
  at the cost of a little of the outer frame being cropped at the texture's edge.
- **Murloc Tac Toe: two Winter Veil champions** (Shannon). The Tiny Snowman (creature 15710, model
  13610) and the Winter Reindeer (creature 15706, model 15904) join the roster while the Feast of
  Winter Veil is on, the same way the Hallow's End four do. The reindeer speaks with its own voice
  (creature sound set 187: its grunts as it places a piece, its bellow on a win, its death on a
  loss). The snowman has no voice at all - every slot of its sound set is empty - so it borrows the
  Freezing Trap's icy snap for placing a piece, as the slime and the squashling borrow theirs; its
  winning and losing sounds are still to be chosen (`/aa mtt sound <file ID>` auditions one,
  `/aa mtt voice snowman win <file IDs>` keeps it).
- **Murloc Tac Toe: the seasonal dress is per holiday, not Hallow's End or nothing** (Shannon).
  `SEASON_LOOK` holds a board, divider, pile and mote colour for each holiday, so Winter Veil gets
  its own table: the pond frozen over, a snowed garland between the players and a heap of presents
  where the pumpkins stand. `/aa mtt season hallowsend` / `/aa mtt season winterveil` picks which
  one to show out of season, for looking at it in October; `/aa mtt season` on its own still turns
  that off and on.
- **New textures** `Media/MurlocTacToe_Board_WinterVeil.tga`, `_Divider_WinterVeil.tga` and
  `_Pile_WinterVeil.tga`, so this needs a **full game restart**, not a `/reload`. All three are
  painted (Gemini on magenta; prompts and sources in `docs/ART_ASSETS.md` and `docs/art_source/`):
  a frozen pond board lit by a lantern on its corner post, a snowed fir garland with gold bells and
  red bows, and a heap of red and green presents in a drift. `tools/build_winterveil_art.py`
  converts them - the board through `art_convert.board` with the playfield measured off the render
  so the nine ice panes darken and the frame doesn't, the other two fitted and centred inside the
  rows their textures use, which land on the same `coord` and `h` Hallow's End already uses.

## 1.3.0 (2026-10-21)

- **Wild Gambit: Execute reaches across the board** (Shannon). The warrior's Execute removes any
  enemy card with fewer spikes in total than your biggest card on the board, wherever the two
  stand; it used to need the card to be next to a bigger card of yours. Your biggest card is the
  one you own *now*, so losing it shortens the reach, and a frozen card (nobody's, out of play)
  sets no reach at all. With nothing of yours on the board the spell can't be cast. The striker is
  that biggest card: its lunge is aimed at the victim's square, now that it can come from a
  distance. The card is still removed, not taken, and its owner is dealt a new one.
- **Wild Gambit: Mind Control up to 10 spikes** (Shannon); it was 8.
- **Wild Gambit: protocol 14.** Both rules above change what the two screens have to agree on, so
  the protocol goes up (`FEATURE_PROTO.executeAny` and `.mcTen`). A copy on protocol 12 or 13 still
  plays: that match keeps the old Execute (`WL.OldExecute`, a neighbour of a bigger card of yours)
  and the old 8-spike Mind Control (`WL.OldMC`), as the older copy's rules say. `PROTO_MIN` stays 12.
- **Wild Gambit: a capture is marked** (Shannon). The painting Execute uses, in white, flashes over
  a card as it changes hands, larger for a capture by 3 or more. `WG:FX` effects can carry a colour
  and have their own colour taken out (`desat`): a vertex colour multiplies, so on its own it could
  only darken the red art, never whiten it. Both are put back on the pooled texture afterwards, so
  no later effect comes out tinted or white.
- **Wild Gambit: Blackfathom Deeps' Rising Tide is one wave** (Shannon). A single sheet of water
  rises over the whole board, instead of three separate columns of bubbles.
- **Wild Gambit: three new sounds** (Shannon, picked on Wowhead). Choosing a card on the pick
  screen is a fast whoosh (sound kit 218933, file 4555731) in place of the rogue's Stealth sound;
  a capture is the artifact forge's trait-unlocked chime (kit 83682, file 1600378) in place of
  Entangling Roots; "Let fate decide" is the dice roll (kit 229319, file 5201077) in place of the
  three old dice. Each keeps the sound it replaced as a fallback: these files are newer than the
  rest of the addon's, and `PlaySoundFile` says whether it will play, so a client without one is
  not left silent. A capture by three or more still plays Thorns.
- **Wild Gambit: "Shuffling the deck..." no longer runs through its own ornament** (Shannon,
  screenshot). The deal set the hint's font string straight, instead of going through `WG:SetHint`,
  which is what re-lays the rules and diamonds (and picks the heading font) for new words. They
  stayed where the shorter "Choose a card" had put them, so the lettering sat on top of them.
- **Wild Gambit: choosing a card is marked** (Shannon). A burst of gold sparkles rises off the card
  as you pick it, beside the new whoosh; the steady lift and pulsing glow of a chosen card are
  unchanged. The sparkles are on a layer of the window's own (`WG.Sparkle` / `WG.StepSparks`),
  placed where the card is at the moment of the click: clicking a card means the mouse is on it, so
  `Zoom` has laid the close look over it and set the card itself to alpha 0, and a burst parented
  to the card was drawn but never seen. They size themselves to whichever card is on screen, so the
  close look gets larger sparkles. Test: `dev/tests/test_wg_pick_sparkle.py`.
- **Wild Gambit: the deck reads as a button** (Shannon: "still too subtle that it's a button").
  The painted deck lifts and grows a little under the mouse, dips while held down, and a streak of
  light sweeps over it every few seconds, the way the Begin plank already behaves. The deck is
  painted into the felt and cannot move, so the card is laid over the painting as its own texture
  (**new file `Media/Deck_Card.tga`**, cut from the felt by the existing `tools/build_deck_card.py`)
  and hidden until the mouse is on it; it grows by more than it rises, so the lifted card always
  covers the painted one rather than reading as a second card beside it. The sweep is masked to the
  card's own shape, so no light falls on the felt around it. The breathing gold outline stays.
- **Wild Gambit: a move with no square can't go out.** `WG:PlaceSelected(nil)` used to be let
  through - `board[nil]` reads as nil in Lua, so the "that square is taken" guard didn't catch it -
  and the move went to the other player with a nil cell, where it broke on `table.concat`. In game
  you can't click a square that isn't there, so this was only ever reachable from a test, but the
  guard belongs in the function.
- Tests: `dev/tests/test_wg_abilities.py` (new) covers Execute's reach, Mind Control's limit, and
  both old-protocol rules; `test_wg_pick_sparkle.py` (new) the sparkles when a card is chosen.
- Tests: the whole suite passes again. Two failures had been standing: `test_wg_pvp.py` (rogue
  against warlock) died on the nil-cell move above, because Pick Pocket leaves its player a spare
  card, so the board fills on a *played* card - and offline that never ends the game, since
  `EndGame` for a played card is called when the card lands and the flight runs on the window's
  `OnUpdate`, which the stub's `RunTimers` doesn't drive. `test_wg_resume.py` was waiting on the
  "still here" heartbeat, which is a `C_Timer` ticker, and the stub's ticker never ticks; that
  branch now says so rather than failing. Making the stub's ticker real is a job of its own - it
  also wakes the journey recorder's, which then writes a point in mid-flight that
  `test_journey_smooth.py` says it shouldn't.

## 1.2.0 (2026-10-18)

- **Other languages: the Almanac now works on non-English clients** (Shannon, localization step 1).
  Many features compared the game's text - in the client's language - with English, and silently did
  nothing on a German or French client. Fixed:
  - Skills are read by their skill ID (`ns.SkillLine` returns the English name for the skills it
    knows, `ns.SkillLocal` the client's name for display): gathering ranks and needs, the Gathering
    page, Lockpicking, weapon and armour skills for upgrades and "Can't use", Secondary Skills.
  - Spells by spell ID: Heal Assist's catalog (spellbook, buttons, range, cooldown, buffs and
    debuffs such as Weakened Soul; heal amounts read from the tooltip in any language), gathering
    casts, Pick Lock, Skinning.
  - Node highlight recognises herbs, veins and locked chests by object ID, not English names.
  - Quest targeting reads objectives with the client's own formats ("%s getötet: %d/%d").
  - Zone exploration totals find "Explore ..." achievements in the client's wording.
  - Class trainers are recognised whatever the language's grammar ("Entraîneur de guerriers").
  - Window and card titles use fonts with the client's letters (Russian, Korean and Chinese fall back
    to the game's own fonts; Morpheus and Friz Quadrata have no Cyrillic or CJK characters).
  - The version is read from the TOC (`ns.VERSION` still said 1.1.0 in 1.1.1, so other players'
    copies were told the old number).
  - Developers: `dev/AzerothAlmanac_Pseudo`, a tiny addon that turns on pseudo-localization -
    every translatable string accented and a third longer - to find untranslated text and layouts
    too tight for longer languages. Copy it into AddOns and enable it; never shipped.
  Still English-only (DEGRADES, listed in the audit): creature-type rules in Wild Gambit, dungeon
  names and bosses known by name only, travel routes, zone paintings and some trainer grouping.

- **Murloc Tac Toe: "attempt to index local 'text' (a secret string value)"** (Shannon's error report).
  WoW Forever can hand system chat messages to addons as secret strings; Murloc Tac Toe reads every
  one to spot "No player named ... is currently playing" (the opponent went offline), and matching
  a secret errors. Secret messages are now skipped there, in Wild Gambit's matching chat filter and
  in the auction poster's error check, as the Items and Places modules already did.

- **Talent Planner: the trees and text brought up to date** (Shannon). Regenerated from
  talentsforever.com's data of 2026-10-16 (WoW Forever client build 1.60.1.70425; it was 2026-10-01,
  build 1.60.1.70009). The biggest changes: Warrior Fury and Protection (Iron Will moves to
  Protection; Lingering Rage, Furious Precision and Gore Drinker are new; Improved Cleave, Boundless
  Rage, Precision and Toughness are gone; most of Protection moved), Shaman Elemental (Lava Burst
  now on row 5; Trial by Fire and Elemental Mastery new), Mage Fire (Improved Fire Blast and Heating
  Up replace Wake of Fire and Hot Streak; Critical Mass 5 ranks, Fire Power 3), Arcane (Missile
  Barrage 2 ranks, at the top; Arcane Wrath new), Priest Shadow (Dark Inspiration new), Warlock
  Affliction (Grim Reach and Soul Harvest), Druid Feral (Shifting Power, Improved Shifting Power,
  Natural Instinct), plus moves in Priest Discipline and Shaman Restoration and about a hundred
  rank texts. The generator is new, `tools/gen_talents_forever.py` (the old JavaScript one was
  never in the repo); it keeps the Classic spell IDs of talents that kept their name and rank count.
  Saved builds in a tree that changed may land on different talents: open them and check.

- **Heal Assist in raids: inside the raid frames** (Shannon's raid screenshot). On the group frames the
  icons sat to the right of each frame - fine in a party, but in a raid that is where the next
  group's column is, so Group 1's icons lay over Group 2's frames and Group 3's hung out over the
  floor. In a raid they now sit inside each member's own frame, along its bottom edge from the right,
  sized to the frame: heals first, then cures, then the rest, only as many as fit (3 by default,
  `/aa heal raidicons 1-6`). The "maybe" cures offered to everyone while the game hides debuffs in
  combat are left out in a raid, unneeded icons all but vanish, and among the ones that apply the
  best one stands out (full brightness and the flash, the others at half). `/aa heal raid` switches
  back to the group layout. Icons can't be moved or hidden mid-fight (the game locks secure buttons
  in combat), so the strip is set up out of combat and only its brightness changes during one.

## 1.1.1 (2026-10-17)

- **Nameplate distance: no more "secret keys" errors** (Shannon's error report). WoW Forever hands
  out a nameplate unit's GUID as a secret value, and LibRangeCheck-3.0 cached its ranges by GUID; it
  only switches to the unit token on the retail Midnight client, so here the secret went in as a table
  key and the game raised an error for every plate four times a second ("Your AddOns are experiencing
  a large number of errors"). The library now keys on the unit token whenever the GUID is secret or the
  client cannot tell (`Libs\LibRangeCheck-3.0`, marked "Azeroth Almanac" in the code).

- **Heal Assist: "attempt to compare a secret string value" in combat** (Shannon's error report). The
  name of the person your heal is going to, and UnitName itself, can be secret in combat; Heal Assist
  compared them to see whether you were already healing someone. A secret on either side now counts
  as "not casting on them" - the only cost is that, in combat, your heal in flight isn't counted
  towards that member's incoming healing.

- **Dungeons: the portal swirl stays inside the header** (Shannon's screenshot). At 180 px it spilled
  over the Overview / Abilities tabs above and the General heading below; it now draws in a clipping
  frame the size of the header card, under the dungeon's name.

## 1.1.0 (2026-10-17)

- **How far away a mob is, under its nameplate** (Shannon). Settings > Group Settings > Distance on
  nameplates (off by default): everything with a plate, enemies only, or just your target. The game
  will not tell an addon the distance to a unit outside your party - UnitPosition answers for you and
  your party alone, UnitDistanceSquared reports "not measured" for anything else, this client's
  ClosestUnitPosition (which documents itself as returning a distance for a creature id) answers for
  nothing we could find, and nameplate scale reads the same at melee range as at forty yards. What
  the game will answer is "would this spell or item reach?", so the number is built from those:
  LibRangeCheck-3.0 turns them into a bracket about five yards wide, and the display estimates inside
  it - on a bracket change you have just crossed an edge, so it snaps there, measures your speed from
  the time since the last crossing, and free-runs between samples, clamped. It can never be further
  out than one bracket is wide and corrects itself when you change direction. The approach is from
  Shannon's AggroRadar. New: `Libs\LibStub`, `Libs\LibRangeCheck-3.0` (MIT, mitch0 and the WoWUIDev
  community, `Licenses\LibRangeCheck-MIT.txt`) and `QoL\NameplateDistance.lua` - the Almanac's first
  bundled library.

- **Gathering tooltips: the rank, and two columns** (Shannon's Silverleaf screenshot). A node's
  tooltip read "Herbalism  (needs 1, you: 52)". It now reads as the game's own tooltips do, the need
  on the left and your skill on the right, and under it the node's rank with its badge and how many
  times you have gathered it ("Journeyman Herbalist / 14 gathers", "3 more to Expert"), in the rank's
  colour. The rank row is added rather than appended, so a chest or a fishing pool - which has no
  skill line to append to - gets it too. Settings > Gathering > Tooltips picks how much: nothing, the
  skill only, or all of it.

- **The Journey: Today, Yesterday and Week** (Shannon). Month and All are gone, and the length of the
  time lapse now comes from how much there is to show rather than from which frame is chosen. The
  play clock already squeezes idle time, so its total weight measures what actually happened; the
  length follows it on a curve that flattens towards a cap, because a week with ten times a day's
  travel must not take ten times as long to watch. A week used to run a flat five minutes however
  little was in it; it now runs between about 20 seconds and 2.5 minutes, and the same quiet day
  takes the same time whether you look at it under Today or under Week.

- **The welcome guide, painted** (Shannon). The seven pages a new character sees were a flat dark
  rectangle. They are now read off tooled leather (`Media\Window_Leather`, which was painted for this
  and had never been used), over the game's own recessed inset rather than instead of it, and each
  page carries a faint watermark of the Almanac's art behind the text: the logo, a tier badge, the
  Wild Gambit logo, the painting of the zone you are standing in, and your own class's crest.

- **Wild Gambit: the deck outline no longer hangs over the board** (Shannon's screenshot). It sits in
  its own frame over the table rather than on the button, so hiding the pick table left it behind -
  and the OnUpdate that fades it belongs to the button, which stops when the button hides. It stayed
  lit in the board's corner for the whole match. It now hides and shows with the button.

- **`/aa rangeprobe`** (developer command, `/aa debug`). Asks this client everything it might answer
  about how far away a unit is and keeps the answers in saved variables. Each step records its name
  before it runs, because UnitInRange takes the whole function down on this client in a way pcall
  cannot hold - which is how that was found.

## 1.0.0 (2026-10-16)

First public release, for CurseForge.

- **Wild Gambit: your collection** (Shannon). The deck painted on the table's corner is now a button: it breathes a gold outline to say so, and clicking it opens **Your deck** — every card you hold as the real cards, five to a row, with search, sort (power, name, level, tier), a tier filter and "starred only". Click a card to star it; the five you star are always offered on the pick table and are dealt to you more often. The outline is the painted card's own silhouette (`Media\Deck_Glow.tga`, built by `tools/build_deck_glow.py` from the felt itself) rather than a second card laid over it, which never landed on the painting exactly and read as a ghost card beside the deck. While the collection is up, the players' header, the table and the deck's outline are put away rather than covered: they sit at or above the panel's own frame level, so covering them left a second Back arrow, nameplates and a stray glow showing through. New file `QoL/WildGambitDeck.lua` (`WildGambit.lua` is at Lua's 200-local limit). The outline is hidden with the button: it lives in its own frame over the table rather than on the button, so hiding the table left it behind, lit, hanging over the board for the whole match (Shannon's screenshot).

- **Wild Gambit: stars with no card behind them are dropped** (Shannon). A star could outlive the creature record it was put on, and it still took one of the five slots, so starring a real card was refused as "full" while dead stars sat there. Opening the collection now unstars any favourite you no longer hold a card for and says which, by name. Favourites are also matched by number as well as outright, so an id held as `"12345"` on one page and `12345` on another no longer silently loses the star.

- **Wild Gambit: a wisp in the empty seat** (Shannon). Before an opponent is chosen, the other seat showed the game's question mark icon, a 64-pixel square with its own border that the round opening cut to pieces. It now has a wisp (creature 3681, display 10045) turning slowly on the dark portrait plate the Whispers portraits use. If no model loads, the seat falls back to the deck's card back rather than the question mark; the question mark stays only where it is honest, on a creature whose face the Almanac hasn't learnt yet.

- **Wild Gambit: the result banners light up properly** (Shannon). Victory, Defeat and Draw are **replaced textures** (`Media/Result_Victory.tga`, `Result_Defeat.tga`, `Result_Draw.tga`): the burst is no longer painted into them, so the light is now its own additive layer (`Media/Result_Glow.tga`) that fades into the background instead of stopping at the art's edge. Announced here per CONTRIBUTING rule 4: if you had changes to those three files, they are overwritten by this.

- **Wild Gambit and Murloc Tac Toe: holiday dress follows the server** (Shannon, from Asia's board showing pumpkins in advance). `ns.HolidayNow()` now asks the game's own calendar for the holiday running today and matches it by name, falling back to the old dates (Hallow's End 18 Oct - 1 Nov, Winter Veil 16 Dec - 2 Jan) when the client can't answer. Answers are cached for a minute. `/aa mtt season` still forces the seasonal champions and board on all year for trying them out, and now says that it dresses the board too.

- **Share how far you are through your level** (Shannon). "Ask how far to their next level" on another Almanac player's right-click menu, above Play Wild Gambit, with the XP icon. They are asked, and can allow it once or always; the answer prints in chat as the exact amount and percentage. New `UI/UnitMenu.lua` holds the shared menu block so each game adds itself in a fixed order (XP 40, Murloc Tac Toe 45, Wild Gambit 50), and Murloc Tac Toe now carries its own icon there.

- **The "new" counts on the tabs are legible** (Shannon). The number sits on a small painted red ribbon (`Media/Badge_Ribbon.tga`) instead of floating over the tab art.

- **Places: zones no longer offer an expander that opens onto nothing** (Shannon). A zone counted its sub-places for the card count but the fold arrow used a different number, so zones with nothing to show still offered one.

- **Smaller Back arrows** (Shannon). The table's and the collection's red arrows go from 44 to 36. The table's hover handler was also still carrying sizes from when the arrow was 60: it grew to 62 on hover and shrank to **56** on leave, so after the first mouseover it sat larger than its own size for the rest of the session.

- **Release tidying** for the first public build: the art-scan commands and `Modules/ArtScan.lua` are out of the addon, the temporary `/aadeck` measuring command and its debug box are gone, and `tools/build_release.ps1` stages a clean copy and refuses to build on a byte order mark in the TOC, a TOC file that doesn't exist, an unlisted Lua file or a development file. The CurseForge listing (description, the scrubbed Murloc Tac Toe screenshot and the game icons) is in `CurseForge/`.

- **New art carried over from the live folder:** `Media/Board_DarkPortal.tga` and `Media/WW_Wing.tga`.

- **Recipes: one card per profession** (Asia's screenshot): a trainer whose title names the worker ("<Blacksmith Trainer>", "<Miner Trainer>") made a "Blacksmith" and a "Miner" card beside "Blacksmithing" and "Mining", and those two had no picture. The worker's name now becomes its profession's (Blacksmith, Miner, Skinner, Herbalist, Enchanter, Engineer, Leatherworker, Tailor, Alchemist, Cook, Fisherman, Jewelcrafter; and the specialist titles such as Gnomish Engineer, Dragonscale Leatherworker and Armorsmith), by the last word of the title, including in records anyone saved earlier (they are put right the first time the Almanac loads), so each profession is one card with its picture.

- **People page: their Wild Gambit card** (Shannon). Where the Wild Gambit logo was, a person you've beaten now shows their card ("Their card: Fought" and how many games you've won beside it); someone you haven't beaten shows the card a first win would give, faded, with "Not earned yet" beside it. The win bar and notes stay under it. People now remember their level when you meet them (for that card).

- **Quests page: the quest chain, and quest givers' faces** (Shannon). A quest that's part of a chain now has a **Quest Chain** section: "Step 2 of 5" ("it branches" when it splits), then every quest in the chain as a tree (a straight run listed in order, branches indented under the quest they come from with a fold arrow), each with its status icon, name and level; this quest is highlighted in gold; quests not found yet are named by the game and greyed; hover for each of your characters' status, click to open one. It replaces The Story (Follows / Leads to) and Your Characters; a quest on its own has no section. The quest giver's (and ender's) slot now shows the NPC's own face once the Almanac knows it (the icon until then).

- **NPC titles under friendly nameplates** (Shannon). A small white title such as "<Cooking Supplier>" now shows under the nameplate of friendly NPCs that have one (vendors, trainers, flight masters, innkeepers...), read once from the NPC's tooltip. Not for players, pets or hostile NPCs; out in the world only (the game locks friendly nameplates in dungeons and raids). Settings > Group Settings > NPC nameplates (on).

- **Wild Gambit: Banish up to 10 spikes** (Shannon). The Warlock's Banish now removes an enemy card of 10 spikes or fewer (it could take any enemy card). Wild Gambit protocol 13 (this copy still plays protocol 12, so players who haven't updated can still play you; in those matches Banish keeps the old rule).

- **Druids: mana under the rage or energy bar** (Shannon). In bear form (and cat form) the player frame now shows your mana in a bar under the rage or energy bar, a copy of the game's own druid mana bar (size, place, art and text taken from it) that follows the Status Text setting. Settings > Group Settings > "Druid: mana under the rage or energy bar in bear and cat form" (on). (A first version switched on the game's own bar instead; that blocked the action bars when changing form, "the game blocked MainActionBar..." and a SetCooldown error, and was replaced the same morning.)

- **`/aa manacheck`** (for the druid mana bar Shannon asked for). Prints whether the game lets addons read a druid's mana while in bear or cat form, the power the bar is showing, the Status Text settings, and the bars inside the game's player frame (size, colour, texture), including any druid mana bar of the game's own. Run in caster, bear and cat form; the bar itself comes next.

- **Gathering tooltips: your skill beside the one needed** (Shannon). Hovering an herb, ore vein or locked chest in the world, the game's "Requires Herbalism (125)" line now ends with your own skill, e.g. "(you: 87)", coloured the way the game colours gathering (red too low, orange, yellow, green, grey no more skill-ups); "(you: not learned)" when you haven't the profession (nothing added for locks unless you're a rogue). The gathering map pins show it too (for locks, the account's rogue by name). When you can already gather it, the game's line is just "Herbalism" (no level), so it gets the level from the Almanac's records too: "Herbalism  (needs 1, you: 87)" (Shannon's Silverleaf screenshot).

- **Creatures: Beast Lore on the card** (Shannon). When a hunter casts Beast Lore on a beast, the lines it adds to the beast's tooltip (diet, tameable, armor, damage, health, resistances, abilities: whatever the game shows) are kept on that creature and shown on its card in a Beast Lore section, with who studied it and when. A later Beast Lore replaces them. `/aa lore` prints what the last one read.

- **Healer Assist: no box for a pet that isn't out** (Shannon: a hunter or warlock with no pet out got the Healer Assist box). With no pet summoned, your pet no longer gets a row just to offer Call Pet, so the box stays away when nobody needs anything; summoning or dismissing the pet re-lays out the icons on the party frames too.

- **Quests page: shift-click links a quest in chat** (Shannon). With the chat box open, shift-clicking a quest puts its link in the message (the game's own link for a quest in your log, else one built the same way). With the chat box closed, shift-click still puts a quest in your log on the tracker or takes it off.

- **Quests: abandons and hand-ins show at once** (Shannon: the list was slow after abandoning). A quest leaving the log used to wait about 6 seconds before being called abandoned (in case it was a hand-in the game hadn't flagged yet), and the list only noticed on the next quest-log update. Now abandoning (from the Almanac or the game's quest log) and handing in are marked the moment they happen, and the Quests page redraws as soon as a quest's record changes.

- **Quests page: abandon, track, live updates** (Shannon). For a quest in your log, an **Abandon** button sits beside Share (the game's own "Abandon quest?" confirmation asks first). Each quest in your log has a **tick box** to put it on the quest tracker or take it off, and **shift-click** on the quest does the same (a full tracker says so). The list now **redraws by itself** when a quest is taken, progresses, is completed, turned in or abandoned, or goes on or off the tracker.

- **Healer Assist: no red box round the pet frame** (Shannon picked option 1). The aggro marker drew a plain red rectangle round frames that have no status-glow art of their own (the pet frame), and that box is bigger than the frame's picture. Those frames now get only the small skull badge with the enemy count (even with the badge setting off, when the glow is on); the player and party portraits keep their own glow, raid-style frames their outline.

- **Auction tooltip: how many sell a day** (Shannon). Item tooltips now show "Sells a day" under the auction prices for every item (it was only for items you can craft, on a line of its own): estimated by comparing full scans (a listing that's gone before it could have expired counts as sold; cancels look the same, so it's a guide), over the last 7 days, with the hours watched. Until about an hour of scans has been compared it says "needs a few more scans".

- **Wings & Whispers: tipsy bubbles without dark squares** (Shannon's screenshot). A tipsy creature's rising bubbles were drawn blended, and their art is painted on black, so they showed as dark squares by the ring; now they're drawn added like the Journey's bubbles.

- **Wings & Whispers: the ring stays solid** (Shannon's screenshot). The Panel opacity setting now fades only the text box; the portrait ring always stays solid, so the box never shows through it and the model's square corners stay hidden behind the gold band.

- **Wings & Whispers: the Fun Fact card from the start** (Shannon). The card and its heading show as soon as the panel opens; only the fact's words wait their turn to type.

- **Wings & Whispers: quieter and prettier** (Shannon). Now and then a glint runs round the gold ring; a feather or two in the creature's colours drifts down past the ring as it opens (no feathers for bats); a thin gold line under the name fills as you fly (hover it for the route and the time left); on landing the creature waves or bows before the panel slides away; and Settings > Wings & Whispers has Panel size (70-130%) and Panel opacity (40-100%). New texture (WW_Feather): full game restart.

- **Wings & Whispers: only the x closes it** (Shannon). The little down arrow is gone, and clicking the panel when the words are done or right-clicking it no longer closes it: only the small "x" does (a landing quip still slides away by itself, and picking a game still opens it).

- **Wings & Whispers: Fun Fact card, a tidier panel, a bigger ring** (Shannon picked mock-ups 5 and 6). The Fun Fact now sits on its own small card (warm brown, a gold border and a gold "!" medallion); the destination shows in gold where a line names it (typed out cleanly). The "Don't show these again" checkbox has moved into a small "..." menu on the name bar (with the typing chirps, resetting the panel's position and Settings), so the bottom is just the games. The ring and the creature are bigger beside the plate (140 px, was 104), the ride medallion too.

- **Wings & Whispers: a prettier, quieter panel** (Shannon). The creature's 3D model now sits in an ornate round gold ring (new art: `WW_PortraitRing`, `WW_PortraitBack`, `WW_Badge`; no longer the Talking Head frame), and its name is on a plate that slides out to the right from behind the ring like a nameplate, the see-through backing kept. The ride count is a small gold medallion on the ring. The panel slides out on opening and back in when it goes; soft chirps as each word starts (Settings > Wings & Whispers, "Soft chirps as the words type out"); click it to see all the words at once, and when the little arrow bobs, click again to close it. The creature moves more: it sways and bobs while it talks, tilts its head on a question, dips on a full stop, exclaims on "!". And it has moods from what it says: tipsy (ales, taverns: a bigger sway and bubbles), sleepy (naps: slow, with z's), grumpy (a roar and a red flush round the ring), excited (bouncier, gold glints). New textures: full game restart.

- **Journey: the glow on slow walks, and flights over several zones** (Shannon: Zaphenat's Stormwind to Menethil Harbor flight wasn't seen as a flight, and the glow went once he walked the Wetlands). The trail behind the head shrank whenever a frame's step was short, so on a big zone map (slow on screen) it vanished; now it shrinks only once the head has stopped. The recorder wrote a point at each zone crossed in the air, which split the take-off from the landing: those points are no longer written, and ones already saved are skipped, so the flight shows as a dotted arc with the gryphon, the continent in view while in the air. A flight is now flown the whole way (it counts at most 90 seconds on the play clock).

- **Journey: brighter trail, no discovery effects** (Shannon). The trail behind the head glows brightest right behind it, then dims away as before. Passing a discovery no longer fires anything (the tier rings, blooms, rising icons, flashes and chimes are gone); a new zone still shows its name over the map.

- **Journey: a smoother, more whimsical time lapse** (Shannon). The head now glides along the line as it grows behind it, instead of hopping point to point, with a soft comet tail that shrinks into it when it stops. Idle time is squeezed: a two-hour rest or a log-out passes in a moment, so the time lapse spends its length on travel. Effects burst and settle (eased), zones crossfade instead of blinking, the death shake dies away and the head's glow breathes. Flights bow into an arc with a gryphon carrying the head (the continent shows while you're in the air between zones); footstep puffs follow a walk (pale wisps for a ghost run, bubbles behind a boat, glints in the air); the head bounces on arriving by gryphon, hearth, portal or resurrection; boats rock; the map dims to blue at night and warms at dawn and dusk by the clock beside the head; "zzz" floats over long rests; the end bursts into gold sparkles and the summary pops in. All of it follows the Journey's effects settings (off / light).

- **Upgrade arrows respect armor type** (Shannon: cloth shown as an upgrade for a hunter). Head, shoulder, chest, waist, legs, feet, wrist and hand pieces only count for the armor a class should wear: its heaviest at its level, or the one below once it has just stepped up (a level 45 hunter: mail or leather, never cloth), and never a lighter type than what's worn in that slot. Cloaks, rings, necks and trinkets are unaffected.

- **Wild Gambit: the "Deal a new hand" plank is clickable** (Shannon). The wooden plank under the goblin dealer hung outside the ring's click area; now clicking it deals a new hand too, and hovering it lights the goblin like the ring does.

- **Gem Match has its own icon** (Shannon): the gem side of the side panel's pouch (`Media/Icon_GemMatch.tga`, cropped from `GemMatch_Pouch`), in place of the game's ruby icon in the Gem Match window's title bar and corner emblem, the flight prompt, the minimap menu and the Settings list. New texture: full game restart.

- **Quest Targeter knows who drops every Classic quest item** (Shannon: Heart of Isha Awak, Unrefined Ore Sample had no target creatures). New `Data/QuestMobs.lua` (built by `tools/build_quest_mobs.py` from VMaNGOS): the names of the creatures that drop an item a quest asks for, used only to target, count and mark them, so a quest item gets its button before you've met who drops it (the likeliest six). The Almanac's pages still show a creature only once you've met it. Also "<thing> of <Name>" item names ("Heart of Isha Awak" -> Isha Awak) for WoW Forever's own quests. New file: full game restart.

- **Quest Targeter: items named for their owner** (Shannon: "Betrayal from Within" had no button for Nak's Skull). The target buttons only knew which creatures drop an item once you'd met them (the hidden database knows creatures by ID, their names come from meeting them), so a named mob you hadn't met yet gave no button. Now an item objective with no known source whose name starts with someone's name ("Nak's Skull", "Kurzen's Head") targets that name; class and trade words ("Mage's ...") are skipped.

- **Author shown as Olaris** (Shannon): the AddOns list's author line (`## Author` in the .toc) was "skain".

- **Wild Gambit: Hall of Thanes is now Restless Thanes** (Shannon). For each player's next two cards, a card placed beside a stronger enemy side is captured by it: the spirits strike back. Your own captures from that card stand; ties do nothing (Thorns too); one card is taken, never onward; Divine Shield keeps it, Reincarnation brings it back; stone cards strike too, frozen and ice squares don't. A dwarven ghost rises by the card that strikes back, a pale mist lies over the board while it lasts, and the event's card waits at the corner until both players have played their two. The practice gambler knows the rule. Anvil Oath (weakest side +2) is kept in the code, unused. Dungeon events are practice-only, so player matches are unchanged (no protocol change). The ghost and the mist are Shannon's new art (`FX_ThaneGhost`, `FX_HauntMist`: new textures, full game restart).

- **Other windows come to the front again** (Shannon: the Almanac wasn't giving other windows focus when they were clicked). The Almanac window, Settings, Wild Gambit, Gem Match and Murloc Tac Toe sat on the "HIGH" layer, above the game's own windows (bags, character, spellbook, quest log, merchant), so those could never come in front of it. They now share the game windows' layer: a click brings whichever window you pick to the front.
- **Healer Assist's icons no longer show over windows** (Shannon's screenshot: its icons over the Auction House). The spell icons, aggro glow, skull badge and pet paw were on the "HIGH" layer; they now sit on the layer of what they're beside (the party / raid frame, or Healer Assist's own panel), just above it, so any window opened over the frames covers them.

- **People: cards** (Asia): the People tab opens on small cards, like the Creatures page: a "Show all" banner, then sections as the groups are headed: Class trainers (a card per class, with its painted crest and class colour), Profession trainers, Other trainers, Services (with Flight paths), Vendors and Other (with Quest givers). A card shows the icon fading into its name and how many you have met (a green +N for new ones), and only the kinds you have met are there; it opens the list on just those people, with a back arrow and the card's name, and a Cards / List switch. Typing in the search opens the whole list. Opening a person from elsewhere (a merchant, a quest giver) shows their card's list. The list uses the same plain style as the Creatures and Items pages (small grey capital headings with a grey - at the right, "Collapse all" above), not the gold quest-log boxes it had. The kinds dropdown is gone (the cards replace it). Painted icons: the class crests, fishing, trainers, general goods, flights and quests; the rest use the game's icons until painted (the list is in `docs/ART_ASSETS.md`). New test `dev/tests/test_people_cards.py`.
- **Places: a picture for every zone, and the battlegrounds** (Asia): all the zone cards now have their paintings: 52 zones (every Classic zone, plus Mount Hyjal, Riverglades, Shen'dralas and Zephras Isle), the two continents and the Dungeons card. All were run through one converter, so they match: a painted border trimmed off, a 4% vignette trim on every side, and a new painterly filter (`art_convert.py banner ... paint=1.0`) that lifts the thin dark outlines, eases the colours about 16% and adds a fine canvas grain, so the pictures read as paintings rather than cartoons. The earlier 20 cards were re-converted the same way. Pictures are found by the zone's name without capitals or punctuation ("Un'Goro Crater" and "Ungoro crater" are the same card). The card for zones that belong to no continent (Zephras Isle, the floating island) is now "Uncharted Lands" with its own painting, a far aerial view over several lands and the sea, and a sky-blue accent. The four battlegrounds (Warsong Gulch, Arathi Basin, Alterac Valley, the Battle for the Darkspear Islands) are a group of their own at the end of the list, under a "Battlegrounds" card; each card has a blue and a red flag in front of a line saying what kind it is (capture the flag, five bases, siege, 15 v 15 with footholds and a central flag). New textures (`Zone_*.tga`, 58 of them, 15 MB): full game restart. `art_convert.py banner` also got `edge=` (now proportional on every side) and `despeckle` (smooths the little off-colour squares Gemini sometimes leaves in the sky; used on Eastern Kingdoms).

## 0.70.0 (2026-10-11)

- **The arrow follows the game's quest markers** (Shannon): a Focused quest whose area or turn-in the game marks on its map now gets the arrow even if you've never met its creatures or NPC (WoW Forever's own quests too). In progress: your own nearest spot first, else the game's area ("around here" within 60 yards of its middle); complete: the game's turn-in marker first, named for who takes it when known, else the turn-in NPC you've met.
- **`/aa navprobe [questID]`** (Shannon: the arrow should follow quests the game's map shows, met or not): prints what the game itself says about where your Focused quest is (its waypoint, its marker on each map from where you stand up to the continent, and which of these calls WoW Forever has), to build the arrow's new source on.
- **Bug hunt** (Shannon, 2026-10-11): a static check of every file, a smoke run of the whole addon (every page, slash command and common event) and a read-through of the busiest code. Fixed:
  - Healer Assist ignored its "Danger level" setting (always 30%: the setting was read before it was loaded); after combat, buffs and debuffs the game hid during the fight weren't read again until each member's next aura change; a member who left the group kept their aggro glow and skull badge on screen; in a raid, one roster change in combat put all 40 members back on full-speed checks for the rest of the fight; cooldown swirls were re-set 5 times a second.
  - Wild Gambit: winning a creature's or NPC's card never said so in chat; resuming a game after /reload played every move's sound and voice at once; a /reload in the two seconds after the board filled counted the game twice; numbers in another player's messages are checked (whole cells, a sane nonce).
  - Journey: one character's journey is drawn in gold again (the colour check read an unset name); waiting as a ghost or riding a boat wrote a point every 5 seconds even standing still.
  - Junk selling: closing the vendor part way said it sold everything.
  - `/aa townsfolk check` could error with no map (in an instance).
  - Node sparkle could ride on to a mob when the node's nameplate was reused.
  - Lighter: the Quest Targeter counted nameplates two or three times per refresh, kept scanning with its buttons off, and skips empty nameplate slots; the arrow only sends changed text; the follow button and the tween runner sleep when idle; party nameplates refresh once per burst of roster events; the threat meter follows a target change at once; dungeon cards work out their name key once; the item index survives XP, zone and talent changes; node tidying runs once a session; the Townsfolk map pins refresh only while the map is open.
- **Bag to auction from any Auction House tab** (Shannon): Alt+Right-click a bag item with the Auction House open on Buy or Auctions and it switches to the Sell tab and puts the item in; no need to pick Sell first.
- **Bag to auction posts at the lowest price, no undercut** (Shannon: WoW Forever doesn't need undercutting). An item goes in at the lowest price listed (yours or anyone's), else your last scan's, in whole silver; the old Auction House too.
- **Bag to auction: "Internal auction error"** (Shannon: frequent). WoW Forever's Auction House takes prices in whole silver only (its price box has no copper) and the server refuses a price with copper in it with that error, while the 1% undercut usually made one (60s -> 59s 40c). Prices now round down to the silver, never under 1 silver (and there's no undercut any more: see above); a price left with copper is rounded when you post. Also one post per item (Enter, the click and the press could each ask for one, and a second post of the same item is refused the same way), the quantity is checked against what's still in the slot, and an item moved since is not posted. `/aa ahpost` shows the last post and, if the server refused one, what was being posted.
- **Welcome guide** (Shannon, DESIGN 95): a new character's first login with the Almanac opens a seven-page guide: what the Almanac is, its pages, how progression works, how Wild Gambit cards are earned, then the main settings as tick boxes (out in the world, helpers, in a group). Back / Next / Skip; shown once per new character; `/aa welcome` or Settings > General > "Show the welcome guide" shows it again. On a brand-new install the optional helpers (auto repair and junk selling, auction prices, quest target buttons, node sparkles, threat monitor, Healer Assist, challenges and score sharing ...) start off, to be turned on in the guide; existing installs keep their settings. New file: full game restart.
- **Settings > Progression** brought up to date with how cards are earned: Sighted gives no card (the first kill earns it), the example row starts at Fought, companions share the hero card's quality, and a new "People and Wild Gambit" ladder (1 / 3 / 5 / 10 / 20 wins) with the friendly, neutral and enemy rules; starter cards, the "not yet earned" ring and card toasts explained.
- **Quest Targeter finds mobs without a click** (Shannon: mobs in range weren't counted or marked until the sword was clicked). The game only gives an enemy a nameplate out of combat when "always show nameplates" is on, and the count and markers work from nameplates; while the buttons are on, the Almanac now turns enemy nameplates on, out of combat too (`nameplateShowEnemies`, `nameplateShowAll`), with the 45-yard range, and puts your own nameplate settings back when you turn the buttons off. Marking still happens on the sword's click or hotkey (the game doesn't let addons place markers by themselves).
- **Quest Targeter `/qt why`** (Shannon: still late pick-ups): lists every nameplate with what the game tells the Almanac about it (name, ID, attackable, dead, in combat, someone else's) and what it's counted as, plus each objective's mobs, to find out why one isn't counted. Nameplate events now count once per frame however many plates arrive together (a pack coming into view counted once per mob).
- **Quest Targeter counts a mob in the distance on first sight** (Shannon's screenshots: a Wiry Swoop with its nameplate showing wasn't counted until targeted). On WoW Forever a new nameplate can still be blank a moment after it appears, and nothing asked again; the count now looks again half a second later, and recounts once a second out of combat.
- **Quest Targeter counts mobs off camera** (Shannon's screenshots): on WoW Forever a mob only has a nameplate while it's on screen, so one right beside or behind you wasn't counted until you turned to it. The count now remembers each quest mob it has seen: one that goes off camera still counts for up to a minute while you stay within about 60 yards of where you saw it; a dead one, or one someone else takes, drops out at once.
- Fix (Shannon's error report): the navigation arrow's "NavArrow.lua:101: attempt to call a nil value" with a map pin set (Forever hands a pin's position over as plain numbers).
- **Navigation arrow** (Shannon, DESIGN 98): Wild Gambit's gold winged pointer at the top of the screen turns to lead you: to your **map pin** first (the Almanac's "Set waypoint" buttons or one you drop on the world map; removed when you arrive), else to the quest you've **Focused** in the quest tracker (right-click a quest > Focus): its turn-in once complete, else the nearest place you've killed or seen what its unfinished objectives ask for. Name, distance in yards and time to get there under it; a soft glow when you're facing the right way; "Arrived" within 8 yards (no sound). Near the place you recorded a quest creature (within 40 yards) it says "<creature>: around here" instead of an arrow, since the Almanac records where you stood, not where the creature is. A quest with no known place shows a short line and no arrow; another continent shows the zone's name. Shift-drag to move; right-click: clear the pin, hide the arrow, reset its position. Settings > Quest Targeter > "Navigation arrow" (on; off on a brand-new install until ticked in the welcome guide), remove the pin on arrival, show the time, arrow size. New file: full game restart.
- **Quest Targeter reaches further** (Shannon): the target buttons and the nearby count use nameplates, which the game shows up to 20 yards away; while the buttons are on, the Almanac raises that to 45 yards, WoW Forever's limit (measured in game: it keeps no more, whatever is asked), the game's own nameplate range setting, so other nameplates reach as far too, and puts your old value back if you turn the buttons off. It changes only out of combat. Nameplates exist only for mobs on camera, so mobs behind you count from memory (see below).
- **Wild Gambit: cards speak** (Shannon, DESIGN 96). A card played to the board makes its creature's own sound from the game: townsfolk, guards and enemies of the playable races say a greeting ("Greetings", "Well met"...), other creatures give their battle cry, a few only an attack grunt; your hero card is silent. At most 3 seconds, and a new voice stops the last. Settings > Wild Gambit > "Card voices" (on with the game's sounds); `/aa gambit voice [creature ID or name]` (or your target) plays one. New data file `Data/CreatureVoices.lua` (`tools/build_voices.py`): full game restart.
- **Dungeons page:** hovering a dungeon's card also shows its Wild Gambit event: its name, what it does when it's drawn, and whether it lasts.

## 0.69.0 (2026-10-10, test build)

- **Places: fifteen more zone pictures** (Asia): Burning Steppes, Dun Morogh, Duskwood, Ironforge, Orgrimmar, Searing Gorge, Stranglethorn Vale, The Barrens and Thunder Bluff now have their paintings on their zone cards (`Media/Zone_<Name>.tga`, 512 x 128; sources in `docs/art_source/`). This batch had a dark vignette painted into its edges, so the converter trims a twentieth off every side (`art_convert.py banner ... edge=0.05`). New textures: full game restart. The Night Elf and Kalimdor forest zones follow in the same batch: Ashenvale, Azshara, Darkshore, Felwood, Moonglade and Teldrassil (trimmed a thirtieth off every side).
- **Shannon's list (2026-10-10)** (DESIGN 94):
  - Bag to auction no longer undercuts **your own** listings: a second stack (or copy) of something you just listed matches your price instead of going 1% under it each time; only other sellers' prices are undercut.
  - Card toasts sit about 100 px further right by default.
  - Maps that show where you are (a quest's map, Places) move your arrow as you walk and turn.
  - Wild Gambit: after combat it waits 3 seconds before unpausing and bringing the table back (the bar counts down); a table you tucked away yourself stays tucked away. The minimize button can be seen now, and the tucked-away bar shows the Wild Gambit icon.
  - Wild Gambit, Gem Match and Murloc Tac Toe open in front of the Almanac (they used to load behind it).
  - Wild Gambit, Find a match: the button reads **Stop looking** the whole time (also while a player it found is being asked) and stops it; your own characters are no longer whispered, and "No player named ... is currently playing." from its whispers stays out of chat.
  - Journey: the time frame is a drop-down (Today whenever it opens); Play / Pause and Slower / Faster are picture buttons, the speed (1x to 8x) shown between them. Opening the Journey shows where you left off (or the whole day) with Play glowing, instead of playing straight away.
  - Journey, second pass: the time frame (now with **Yesterday**) and **whose journey** are drop-downs at the top right; whose journey lists your characters with tick boxes (Everyone ticks them all) and starts on the character you're playing. Playback buttons centred under the map; Larger is a picture button too. Walking into the next zone joins the line instead of drawing portal swirls.
  - Characters: each character in the list shows its painted class crest, as on the Journal's First to find.
  - **Dungeon name plates:** new lettering in capitals (the Marcellus font), a smooth gold gradient darker at the foot, a worn, chipped finish; raids and other dungeons for more than five players in deep orange.
  - **Characters, Story tab:** a picture row of the level, the class crest and the faction banner, a strip of their adventure (creatures slain, quests done, zones, dungeons), and what they found first as cards that open their journal. The realm, repeated lines and the level list are gone.
  - Characters: the big portrait at the top shows the same class crest as the list.
  - Fix (Shannon): Creatures cards' names no longer change size while you scroll.
  - Creatures' list has the red back arrow and "Creatures › All creatures" like Items and Recipes (also from the List button); stray badges no longer float between the Creatures cards.
  - Creatures, Items and Recipes open on the cards at the start of each session.
  - Fix (Shannon's error report): Heal Assist's "attempt to perform arithmetic on local 'btop' (a secret number value)".
  - **Cobwebs on the dungeon cards:** 1 to 3 per card, each in a different corner of the doorway, every one its own size, turn and shade, chosen by the dungeon so a card always keeps the same webs (Dungeons page and Wild Gambit's dungeon cards).
  - Dungeon name plates: longer names go onto two lines and every name sits inside the plate's corners.
  - Items, "On my characters": each character's card shows its painted class crest.
  - People: a trainer's list includes what you've already trained, each with a green tick (the trainer window's "used" filter was read wrong on this client, so learned spells could be left out: open the trainer once to fill them in).
  - People: Wild Gambit comes first on every person, under the game's logo.
  - Gem Match: "Azeroth Almanac" sits in the bottom-left corner, as in Wild Gambit and Murloc Tac Toe.
  - Journey: times show on the 12-hour clock ("Oct 10 9:05 PM").
  - **Page order:** the window's tabs and the minimap button's menu now run Journal, Characters, Places, Dungeons, Quests, People, Creatures, Items, Gathering, Recipes.
  - Wild Gambit: the Gambit Tutor's portrait is a wisp's face, drawn from the game's own Wisp model (the die only on a client that can't draw it).
  - **Clean-up:** the development tools `/aa maptest`, `/aa seeddungeons` and `/aa wgdebug` and the old `AlmanacProbe` test addon are gone. Test dungeons the seeder left in your records (marked as seeded) are taken out once at login; your own records stay.
- Fix (Shannon's screenshots): **Gathering:** Earthroot (and any herb or vein first opened without its gathering cast being seen, or taken for a chest) was filed under Treasure; a node that needs Herbalism or Mining is now always a herb or a vein, and ones already recorded move at login. The "Where" rows on Gathering and Creatures show the painted Places picture instead of the old map icon.
- Fix (Shannon's screenshots): **Recipes:** a blank profession card ("19 0 / 0") was Cooking: its everyday meals and Camping recipes (Basic Campfire) come from a profession window that gives no name; they now sit under Cooking with its painting. "Junior Skinning" (from a trainer's rank title) is Skinning: its recipe is under Skinning, Apprentice. Saved records are put right at login.
- Fix (Shannon's screenshot): **upgrade arrows for plain gear.** Frayed Pants (4 armor) weren't marked as an upgrade over Novice's Pants (2 armor), though the game's own compare showed +2 Armor. Gear with no stats but armor scored nothing, so it could never win. Now, when the stats can't tell two items apart, the one with more armor is the upgrade, and the tooltip says "Upgrade for you (Frost): +2 Armor".
- **Wild Gambit logo on its menu entries** (Shannon): "Play Wild Gambit" on unit right-click menus and "Add to Wild Gambit deck" / "Discard its Wild Gambit card" on your pet's menu now start with the Wild Gambit icon.
- **Journey: zone by zone, then the continent** (Shannon). The time lapse now plays on the map of the zone you're in at that moment: when your line crosses into another zone, that zone's map fades in with its name over it and the line carries on there. When the time lapse ends, the view pulls back to the whole continent with the full journey drawn on it, then the closing ripples and summary. At rest (paused, scrubbed to the end, or reopened without playing) the journey shows on the continent. Scrubbing the slider follows the zones too. Both the Journal's small pane and the Characters page's Journey tab.
- **Wild Gambit: adding a companion plays the card toast** (Shannon). Right-click your pet > Add to Wild Gambit deck: its new card turns over in the card toast ("Companion joins your deck") and drops into your bag, like a creature's earned card. Re-adding a pet that's already in your deck doesn't.
- **Creature tooltips** (Shannon): a creature you've only sighted shows "Almanac: Sighted" and, under it with the Wild Gambit icon, "Defeat <its name> to earn their Wild Gambit card." (e.g. "Defeat Captain Hecklebury Smotts to …", instead of "(1 to Fought)"). Once killed: the tier's badge, then "7 slain, 8 to Master Hunter" and the next tier's badge, on through Epic and Legendary Hunter (it used to stop at Master Hunter); at the top, "212 slain, Legendary Hunter".
- **Wild Gambit: companions share their master's quality** (Shannon, DESIGN 91). A hunter's or warlock's companion card now has the same quality as your hero card (it rises with the creatures you master), instead of climbing with kills made together. Those kills are still counted and show by the skull on the companion's card ("kills together"); no more chat lines when they cross a step.
- Fix (Shannon): a row holding cards (Show all, the pair cards on Creatures, Items and Recipes) no longer lights up beside the card as if it were a second button; only the card itself glows under the mouse.
- **Gathering page rebuilt** (DESIGN 88, Shannon). A card per profession (Herbalism, Mining, Treasure, Fishing, Skinning) with its count, new finds and your skill; open one to see everything you've gathered for it, A to Z, with where it grows, the skill it needs, its rank and how often you gathered it.
  - **Session tally:** a gold strip at the top once you've gathered something this session: each profession's icon and count, a rough auction value when prices are known; a number that goes up pulses gold.
  - **Too high for you yet:** a red card listing nodes you've seen but can't gather yet, with the level each needs and where.
  - **Painted cards:** every card wears its own painting (Herbalism, Mining, Treasure, Fishing, Skinning, Too high for you yet).
  - **Fishing** lists each kind of fish you've caught (once, however many waters), with how many times; a fish's page shows where you caught it (each water opens its own page) (Shannon).
  - **Treasure:** chests and locks are one kind now (Lockpicking levels show for a rogue, lockboxes listed with them).
  - The "Show" menu is gone (the cards fold). Profession cards on the Characters page and Journal research cards open with only that card open.
- **Recipes page: cards and ranks** (DESIGN 90, Shannon). Cards (default) or List, as on Creatures and Items: Show all (the account), a card per profession (count, new, your best skill), and For <you>: Can learn now, Not yet, Learned. The list goes profession, then the game's ranks (Apprentice, Journeyman, Expert, Artisan) by the skill each recipe needs. Each recipe's icon wears a badge (tick learned, plus can learn now, lock not yet), and a learned recipe's name takes the game's skill-up colour (orange, yellow, green, grey) as your profession window last showed it.
  - **Painted profession banners:** the professions are full-width cards with their own paintings (Alchemy, Blacksmithing, Enchanting, Engineering, Leatherworking, Tailoring, Cooking, First Aid), each showing its count, new recipes and your best skill; click to open it. Herbalism, Mining, Skinning and Fishing (their trainer spells, such as smelting) reuse the Gathering paintings. A profession without a painting gets a plain tinted card.
  - With nothing picked, the right side shows what you can learn now (training cost, the nearest trainer you've met), recipes learned lately, and recipe items you carry but haven't learned.
  - A recipe's page adds **Can make now** (your bags and bank), cost and auction price when scans know them, the recipe item and who sells it, and who crafted gear would be an upgrade for.
  - The "Show" menu and the Overview rows in the list are gone (a profession's heading or card shows its overview).
  - Fix (Shannon's screenshot): a profession's overview showed two skill bars with the names cut to one letter, so it looked like the same bar twice; they are two characters (each with Alchemy). Each name now sits on its own line above its bar, with how many recipes it knows (or "open their profession window to list their recipes"), the character you're playing first.
- **Elites wear the winged gold dragon** (Shannon). Elites, bosses and world bosses on the Creatures page (the face beside the name and the faces in the list) are now framed with the game's winged gold dragon, the same art as the Wild Gambit window's emblem, instead of the old target-frame dragon; rares and rare elites get the matching silver one. The old art is only used if the game lacks the new one. A design rule now: every elite anywhere in the Almanac uses it. Wild Gambit's card name plates still use the old half dragons (to be decided).
- **Creatures: models no longer reset** (Shannon). The page redraws as discoveries come in (up to twice a second, e.g. with creatures around you), and each redraw loaded the card's creature and the iron ring's model again, so they kept snapping back. A card or ring already showing that creature now keeps its model.
- **Creatures and Items: Cards / List as pictures** (Shannon). The two red word buttons over the list are now small square view buttons, a grid of four tiles for Cards and lines for List, gold for the view you're in and grey otherwise, named in the tooltip. Creatures' **Show all** card shows the Creatures tab's own picture (it was a murloc). Long card names such as "Legendary Hunter" wrap onto a second line instead of being cut.
- **Creatures: the "not yet earned" ring filled** (#54, Shannon). The creature's 3D model now fills the whole iron ring, framed closer (it was small and off-centre). A model can only draw in a square, so whatever it draws past the circle is hidden under a cover in the page's dark, and the ring is drawn over the top: a big creature is cut by the ring like a portrait in a frame, never outside it. `/aa ringzoom <n>` (with `/aa debug` on) tries other framings live: 1 = the whole creature, lower = closer (default 0.85); `/aa ringzoom` alone goes back to the default.
- **Sticky headings** (#62). On the Creatures cards (sections and continents) and on the Items page (card sections and the tree's kinds), the group you're scrolling through stays pinned at the top of the list as a slim bar in its colour with its fold sign; click it to fold the group. Built into the shared list, so the Places page can use it with one line (Asia's page: left for her).
- **Upgrade arrows** (#55 part 2, DESIGN 80). On the Items page and in item tooltips: a **green arrow** when an item would be an upgrade for the character you're on, a **gold arrow** when it would be for another of your characters on the same realm and faction and you own a copy that isn't soulbound (so you can mail it). Above your level: "Upgrade at 32" instead. Tooltips name them: "Upgrade for you (Frost): +18% · rough guide", "Upgrade for Bob (Fury): +12% · in your bank", or in grey "Also better for Bob (Fury) if they get their own (binds when picked up)"; the item's page gets an "Upgrade for" line.
  - Scored by each character's talents (the tree with the most points; saved as you play each one) with standard Classic stat weights per class and tree, weapons by their damage per second, a small bonus for "use" and "chance on hit" effects; compared with what the character wears (rings, trinkets and dual-wielded one-handers against the weaker of the two, a two-hander against main and off hand together).
  - Who can use it: your own armor and weapon skills (mail and plate from 40), the others' by class.
  - **In your bags too:** the arrow sits at the bottom right of the item's icon (green for you, gold for another character), in the combined backpack or separate bags.
  - Fix (Shannon's screenshot): a worn item with a random suffix ("Ivycloth Bracelets of the Whale") counted as nothing, so anything for that slot read "Upgrade for you: an empty slot". Its stats are now read from a full link; a worn item whose stats the game hasn't sent yet gives no arrow rather than "an empty slot". The grey line for another character reads "Also better for Elfo (Holy) if they get one", or "if they get their own (binds when picked up / yours is soulbound)".
  - Fix 2 (Shannon's second screenshot, still "an empty slot"): the saved gear kept only the item's number, which drops a random suffix ("of the Whale") in this client (it's in the link's bonus IDs), so the worn bracelets counted as plain armor and scored 0 for Frost. The full link of each worn item is now saved too and used for its stats; and a slot only reads "an empty slot" when nothing is worn there (a worn item that scores nothing for the spec is compared against a small floor instead). Talents are now read from WoW Forever's trait trees (as the Talent Planner does): the saved data showed no character had any talents recorded, so every character was scored for its class's usual tree.
  - **Class-only items** ("Classes: Rogue" on the tooltip) are read from the game's tooltip data: the Items page tags them "Can't use" for other classes, and no character of another class gets an arrow for them.
  - Settings > Bags and bank > **Upgrade arrows**: on / off, and each character's tree to score for (By talents, or e.g. Feral Combat for a druid who tanks).
  - The bag and bank scan now also records which copies are soulbound; talents are saved per character.
- **Items: cards and a tree** (#55 part 1, DESIGN 80). The Items page's left side now works like Creatures: **Cards** (the default) or **List**, at the top, remembered.
  - **Cards:** Show all; **By kind** (Weapons, Armor, Consumables, Trade Goods, Recipes, Containers, Quest Items, Ammunition and Quivers, Keys, Miscellaneous, Junk; each card shows your best item of that kind); **By quality** (only the qualities you've found, in their colours); **On my characters** (what each carries now). Counts and a green +N for new items. A card opens the tree for it under "Items › Weapons" with the back arrow.
  - **The tree:** kind, then its split (weapons by type; armor by Plate / Mail / Leather / Cloth / Shields / Jewelry and cloaks, then by slot; consumables, trade goods, recipes and containers by sub-kind; quest items by the quest's zone), best quality and item level first, item level and required level on the right. Branches start folded (rows are only built when opened, so big collections stay quick); Collapse all / Expand all; grey items in Junk at the bottom. Search jumps to the whole tree with every matching branch open. An item opened from another page opens its branch.
  - **Can't use:** armor and weapons your character has no skill for (mail before 40, plate, a weapon type you haven't trained) or isn't the level for are tinted red and tagged ("Can't use", "Level 25").
  - **Recipes** open their recipe on the Recipes tab when you've seen it there.
  - The Quality and "Owned by this character" filters are gone (the cards do their job). Upgrade arrows come in part 2.
- **Wild Gambit survives /reload** (#50). A game in progress is kept as it's played; after a /reload (or a disconnect) it comes back as it was, the moves replayed silently, and play carries on. In a player match your Almanac asks the other side for the moves you missed meanwhile, and sends any of yours that never left (both on this build; an older Almanac on the other side just carries on as before). Practice games keep for an hour, player matches for four and a half minutes (the other side gives up after five). A game that can't be picked up now tells the other side straight away, so they're not left waiting five minutes: it's cancelled there at once, not counted. Not kept: the tutorial, and a practice game once a dungeon event has fired.
- **Auction House: bag to auction** (#60, DESIGN 82). With the Auction House open on its **Sell** tab, **Alt+Right-click** an item in your bags: the whole stack goes into the sell frame, priced 1% under the lowest price listed right now (the game's own search), or with nothing listed 1% under your last scan. **Enter**, or Alt+Right-click it again, posts it. Plain right-click, Shift-click and Ctrl-click are left alone; on the Buy and Auctions tabs Alt+Right-click does nothing new. Works with WoW Forever's Auction House (and the old Classic one), the combined backpack, separate bags and bag addons. Settings > Auction House > "Alt+Right-click a bag item to sell it". `/aa ahpost` says what it sees when it doesn't work.
- **Wild Gambit: cards are earned, not spotted** (#54, DESIGN 79):
  - **A card for the kill.** Seeing a creature still records it (Sighted stays a tier on the Creatures page) but no longer gives a card: the first kill does, at Fought (elites and rares at Hunted, bosses at Master Hunter, as before). A brand-new character gets the meadow critters (rabbit, cow, chicken, gazelle, sheep) as **Fought** starter cards until five real ones come in.
  - **Not yet earned:** on the Creatures page, a creature you've only seen shows an **iron ring** with its 3D model where its card would be ("Slay this creature to earn its card"); the favourite heart only shows for cards you hold.
  - **A card for a win.** Beating an NPC at Wild Gambit counts for it, each NPC on its own: 1 win Fought, 3 Hunted, 5 Master Hunter, 10 Epic, 20 Legendary (never below its starting tier: a guard's first win is Hunted). **Friendly** NPCs (guards, innkeepers, vendors: never creatures) earn their card only this way; **neutral** ones by the kill or the win, whichever is higher; **enemies** by the kill, their wins counting once it's yours. Lost, abandoned and called-off games don't count. **The NPC plays stronger** as your card for it climbs (a card of theirs a tier up for each tier past Fought).
  - **People page:** a "Wild Gambit" section on everyone you've met: their card's tier (or "Not yet earned") and a wins bar ("1 / 3 · 2 wins to Hunted"). The Creatures page lists "Wild Gambit wins" once you've beaten a creature.
  - **The card toast:** a card earned or upgraded shows as the card itself, **bottom right, above your backpack** (high enough to clear the action bars above it; Settings > Discovery alerts: "Move card toasts" to drag it elsewhere, "Reset card toasts" to bring it back), at the size of a card zoomed in your hand. As it ends it shrinks and drops into the backpack with a glint in its tier's colour and the bag sound. A new card turns over from its back; an upgrade shakes and bursts in the new tier's colour. For a creature it replaces the tier alert (one toast, not two). Cards earned in a fight wait until it ends and come as one fanned stack ("+2 more cards", the best on top). Click-through. Settings > Discovery alerts: "Card toasts" (off: the normal alert instead) and "Show a test card"; the alerts' minimum tier applies (Fought counts as Common). `/aa cardtoast [new|upgrade|stack|all|move|reset]` (with `/aa debug` on, like `/aa toast`) shows samples from your own cards.
- **Mini games across versions, part 2** (#59, DESIGN 81): **Wild Gambit's desync guard.** Each move and spell now carries a short checksum of the board as it will be; the other screen works out its own and, if they ever differ, the game is called off on both screens and nothing is counted ("the boards no longer match"). Older copies send none and ignore it, so they still play new ones; the protocol stays 12. **Offline tests are back** under `dev/tests/` (see its README): two clients play whole Wild Gambit matches through addon messages, new against new, old against new, a drifted move, every class's spell, and protocol ranges.
- **Counts read right with one**: "1 creature", "1 zone", "1 kill", "1 entry", "1 day ago", "1 flight", "1 other Almanac player known" and so on, instead of "1 creatures" (Creatures, Places, Dungeons, Journal, the Journey summary, Settings, `/aa version`, `/aa stats`).
- **Back follows links, not tabs**: picking a side tab yourself greys out Back (nothing to go back to); following a link to another page (a creature named in the Journal, a quest's giver, an item's source ...) still sets Back to return you to where you were.
- **Creatures: category cards** (#52, DESIGN 78). The left pane opens on cards (Cards / List at its top, remembered):
  - **Show all**: the full list, searchable.
  - **Creature Mastery**: a card per research tier you've reached, its tier icon fading into the name (the Journal's card look), how many creatures are at it, and a green +N for new ones.
  - **Creature Types**: a card per type you've met on its painted Wild Gambit scene, the name in the gold banner lettering of Asia's Places cards.
  - **Zones**: banner cards (Asia's Places look, her paintings where a zone has one), grouped by continent with fold signs, your current zone first and marked "You are here", dungeons in their own group last; Collapse all / Expand all over the list.
  - A card opens the list of its creatures under "Creatures › Beasts" with the painted back arrow; Back returns to the cards. Typing in search from the cards opens the full list. Links from other pages (a creature, the Journal's research cards) open the list with the creature or tier.
  - **Nothing open yet?** The right side reopens on the creature you last read; on a first visit it shows a summary instead of an empty page: your newest finds, the creatures nearest their next tier, and what lives in the zone you're in (each one opens the creature).
  - Card names (types, continents, zones) use Asia's banner font, the same gold lettering as the Places cards, instead of Morpheus.
  - The Type, Zone and Tier dropdowns are gone (the cards do their job). The right side keeps the creature you were reading while you browse the cards.
- **The Journey, full size** (#46-#49, DESIGN 74):
  - **A Journey tab on the Characters page** (#46): the time lapse filling the page for the selected character, with Everyone for all your characters. `/aa journey` opens it. Clicking a discovery's dot opens it in the Journal.
  - **Scrub and speed** (#47), on the Journey tab and the Journal's Journey pane alike: a slider over the whole width to scrub through the time lapse (the heads jump there, no effects while you drag), and 1x / 2x / 4x / 8x (1x is slow enough to follow a busy week: 80 seconds in the Journal's pane, 200-300 on the tab). Each head shows the time and zone beside it. Play starts from where the slider stands.
  - **Names in Everyone mode** (#48): a legend of your characters in their class colours over the map (Journal pane too); click one to hide or show their line (remembered).
  - **How you travelled** (#49): flights drawn as dotted lines, boats and zeppelins dashed (a zeppelin is now recorded as its own mark, from the port it left), ghost runs pale blue. Anchor / zeppelin pins at both docks, an ankh where you came back to life. Every pin is round.
  - **Heads** (#49): each character's line ends in a head: the live face of the character you're playing, the round class icon for the others, in the carved ring (class colour in Everyone mode), with a short comet trail. The face greys while dead or a ghost; it bobs on a boat, sways on a zeppelin, lifts on take-off.
  - **Readable at any size**: the map zooms to the area you travelled (up to 3.5 times the whole map, the route in the middle, never past the map's edges); pins, dots and lines are sized by the pane, not the zoom; pins of a kind that would overlap become one. At rest the line stays, discoveries are small specks that grow under the mouse, the swirls of unexplained jumps go (they show only while playing), and each character keeps a small head on their last spot.
  - **No more straight lines across the map for teleports**: two points are joined only if the way between them could have been walked or ridden, judged by the real distance in yards and the speed (over 150 yards at more than 30 yards a second is a jump: a hearth the recorder missed, a portal, a summon). **Older stretches fade**: the newest part of the line is full strength, the oldest about a third, so a busy week reads newest-first.
  - **Effects and sounds** (#49): as the time lapse passes them: a glow on take-off, dust on landing, bubbles at the docks, a pillar of light at a hearth, the portal swirl, a red ripple and a small shake on a death, a light on the way back, purple flashes for an unexplained jump; discoveries ring in their alert colour, the bigger the find the bigger the moment (the zone's name in large letters over the map; a column of gold at level 60). At the end: three gold ripples, a closing sound, and a summary (zones, flights, deaths, discoveries). Sounds play on the Journey tab only (the Journal's small pane stays quiet), one every 0.4 s at most, and at 4x only for the bigger moments. Settings > General: "Journey effects", "Lighter Journey effects", "Journey sounds". Travel sounds are placeholders until picked by ear: `/aa journey sounds` plays every one, `/aa journey sound <name> <file ID>` sets one (`default` puts it back).

- **Mini games across versions, part 1** (#59, DESIGN 81). The Almanac's hello now carries each mini game's protocol range (Wild Gambit 12, Murloc Tac Toe 1, Gem Match 1), so:
  - **Before you challenge:** Wild Gambit's Challenge tile shows a mark for the name typed (or your target): green "same version", yellow "plays, with limits", red "their Almanac is too old" / "your Almanac is too old". The challenge pop-up shows the challenger's mark too.
  - **Both sides are told** who needs to update when a game can't be played (Wild Gambit and Murloc Tac Toe; before, only the older side heard, and Murloc Tac Toe's newer side waited for nothing). When the other copy is newer, the update quest is offered.
  - **Wild Gambit plays a range of protocols:** a challenge goes out at the newest; a copy that can't read it answers with its range and the challenge is sent again at the newest protocol both play. Features newer than the match's protocol switch off for that match (`WG:Feature`). For now the range is just 12, so nothing plays differently yet.
  - Wild Gambit's messages no longer say the whole Almanac version must match (only the game's protocol has to). Gem Match reads its score messages even if a later version adds fields.
  - Protocol numbers: unchanged (Wild Gambit 12, Murloc Tac Toe 1, Gem Match 1). Release rule: they go up only when the messages change, with a line here.
- **Quest givers' tooltips** (#57): hovering someone who gives quests lists the quests you've seen them offer (on any of your characters) that this character can take now: the game's glossy quest "!" and the name in its difficulty colour; "?" for one already in your log; greyed with "(level N)" when you aren't high enough yet. Quests you've done, quests for another race or class, and follow-ups whose earlier quest you haven't done are left out. Up to six lines, then "+N more". Settings > General: "Quests on quest givers' tooltips".
- **Friendly NPCs' tooltips** no longer say "Almanac: not yet in your Almanac": they belong to People, not the Creatures page, so that line only shows on creatures you could fight.
- **Quick fixes** (#56):
  - **Follow button** only shows on a target you could follow: a friendly player other than you (hidden on enemies, NPCs, yourself, the dead and with no target). It still greys out while they're too far away. Over an NPC it no longer blocks clicks on the target frame (in combat it is only made invisible until combat ends).
  - **Healer Assist** beside the unit frames: the icons start level with the top of the health bar, and leave room between the frame and the icons for the aggro badge (skull and enemy count), so the count no longer sits on the health numbers.
  - **Healer Assist** greys out a spell that can't be cast on that member right now: out of range, not enough mana (or a missing reagent), on a cooldown longer than the global one, or a cure / resurrection / buff with nothing to do on them.
  - **Dungeons:** moving from one boss to another keeps the tab you're on (Abilities, Loot or Other) instead of going back to Abilities.
  - **Shift+J opens the Almanac** (J for Journal; Alt+A if Shift+J is taken). Set once, only if the key is free and the Almanac has no key yet; never replaces another binding and never comes back after you change or remove it. The key shows in the minimap button's tooltip ("Shift+J: open or close the Almanac") and in Settings > General > Key bindings, written out in full.
- **Fix: the detail pane no longer jumps back to the top** (#53). When item names arrived from the server (often, while loot information loads), Creatures, Quests, Dungeons, Trainers and Items redrew the entry you were reading and scrolled the right-hand pane to the top. These redraws now keep your place, like the background refresh already did (`ns.UI:Redraw`).
- **Recipes and Items: no black frame round the icon** (Asia): the page header of a recipe and of an item drew its icon inside the game's black quick-slot square; both now have slightly rounded corners and a thin gold edge, as the game's own icons (the item's icon also loses its own rim). New textures `Icon_Mask.tga` and `Icon_Ring.tga` (full game restart); the shared `W.RoundIcon` in `UI/Widgets.lua`. On an item the edge also shows its quality: its colour (green, blue, purple, orange) and a thicker line from uncommon up, thin gold below.
- **Places: each zone is a banner card** (Asia): on the Places tab every zone is a full-width card (70 px tall) with its painted picture, a dark fade from the left under its name, and "done / total explored" (or the number of places) beneath; a small gold-edged box in front of its name (+ when its areas are folded away, - when open; hover for "Show areas (12)" / "Hide areas"), a gold edge when picked, a faint wash under the mouse. The areas start folded away, so every zone card shows and none of the areas until you open one (clicking a zone's card a second time also folds it; a search opens the zones whose places match); the places stay listed underneath an open zone in the same list style as before. Dungeons and raids are one card, the size of a continent's, with its own painting (a torch-lit gate, a mine with a ship, Blackrock's lava, an open portal) and a ">" box in front of its name, that takes you to the Dungeons tab (`Media/Zone_Dungeons.tga`). The continents are cards too (taller, with their zone count and how many zones are fully explored, a default card tinted in the continent's colour until its picture is painted: both continents now have their paintings), with their zone cards (a little smaller) nested under them: a thin rail in the continent's colour runs down the left of its zones and places, and the + / - box on a continent folds its zones. A zone with no picture yet gets a default card (dark oak with the zone icon faded in on the right). Pictures so far: Elwynn Forest, Stormwind City, Westfall (`Media/Zone_<Name>.tga`, 512 x 128; sources in `docs/art_source/`); more are added to the `ZONE_ART` table in `UI/Pages/Places.lua` as they are painted. `UI/Widgets.lua`: `W.List` takes an optional `heightOf(item)` for rows of different heights (other lists unchanged). `tools/art_convert.py` has a `banner` mode (trims a painted border, crops to 4 : 1, 512 x 128). New textures: full game restart.

- **Journal cards with a fading icon** (Asia): the cards on the Journal's overview (Discoveries, Research and Milestones) are now one box each: the icon larger, solid on the left and fading to nothing on the right, with the title and count over the faded part and no card behind them. A thin gold rule runs along the foot of each card, a card under the mouse gets a faint gold wash, and the picked card a stronger one. Only the Journal's cards change: `UI/Widgets.lua` gets an opt-in `cards` look for the `slots` block (other pages' item and ability lists look as before).

- **"New" on every page** (#38). Whatever you've found since you last looked at a page waits at the top of its list under "New since you last looked (n)", newest first, each with a soft gold glow and a "New" tag; the rest of the list follows as before (a new entry isn't listed twice). The glow stops once you've clicked it; the group empties when you leave the page or close the window. Creatures, Items, Quests, Gathering, Places, People and Recipes; on Dungeons a new dungeon's card comes first with a gold "New" ribbon. Each side tab shows the count in a small gold coin (and its tooltip says how many), and so does the minimap button's menu. A page you've never opened starts with nothing new. Settings > General: "Glow on new entries" (off keeps the group and the counts). New file: **full game restart**.
- **Spells & Recipes is now Recipes** (#41). It lists only profession recipes, sorted by the skill they need; each profession's overview shows your characters' skill on the blue skills bar used on the Creatures and Gathering pages. Class spells, weapon skills and riding moved to their trainers' pages in People. A class spell's link (Journal, Items) opens the trainer who teaches it; `/aa spells` opens People, `/aa recipes` opens Recipes; the minimap menu says Recipes.
- **People: a person's page, reworked** (#42).
  - The name plate carries everything general: the title and their other roles on one line ("<Innkeeper>  ·  Food & drink"), where they stand (no coordinates), and the side they serve as a crest on the portrait's ring. Hover the portrait for who met them first and who else has, and for a merchant your standing, visits and when the stock was checked. The General block is gone.
  - **Training** (a trainer): everything they've shown you, in the same slots as the stock: name and rank, the level (or skill) it needs and its cost with the coin art, coloured for the character you're playing (green can learn now, red not yet, grey learned). Hover for the spell's own tooltip; Shift-click links it; a recipe opens in Recipes. Only what that trainer teaches. It replaces the "What they teach" link.
  - **For sale** (a merchant) as before, its heading line saying your standing, visits and when the stock was checked. Then their quests and their flight path.
- **Toasts and the Journal wear the Almanac's painted art** (#34, #39). A new zone, place or flight path shows the Places painting; a dungeon the Dungeons one; a creature, a quest, a herb or vein (and fishing waters), a merchant or trainer, a level reached, a new character: their page's painting, shown whole (no trimmed edge). The same art on Journal entries, an entry's details and the Overview's Discoveries; "Fully explored" too. Rare finds keep the item's icon, research tiers their tier stone, milestones their own icon. Merchant, trainer, flight path, fishing and level use the nearest page painting until their own art (#43) arrives.
- **Characters > Professions: the cards open their page** (#40). Hover a profession card for a soft highlight and "Open in Gathering" or "Open in Recipes"; click it: Herbalism, Mining, Skinning and Fishing open Gathering with only Herbs, Ore and stone, Skinning or Fishing open; a crafting profession, Cooking or First Aid opens Recipes on that profession with the others closed, at the top. Back returns to Characters.
- **Other Almanac users' tooltips** now say "Fellow Almanac Adventurer" (after the logo, in the Almanac's red) instead of "Almanac". The Journal's Fish caught card wears the painted fishing art. The trainer milestones (5, 10, 25 trainers) wear the painted Training lectern, in the Journal and on their toasts. First to find shows each character's class crest in the carved ring, tinted the class colour, with the Alliance or Horde banner tucked on its bottom right (as on the bags' portrait).
- **Folding headings light up under the mouse** in every list (Places, Quests, Creatures, Gathering, Townsfolk, Trainers, the Journal ...): the quest log's yellow glow over the heading's box, its name turns white and its - / + gold. "Collapse all" / "Expand all" lights its - / + with its words.
- **Wild Gambit:** the Forfeit button sits centred under your card tray. Cards whose creature had no known face (fought before faces were kept, or never targeted) no longer settle for the type icon (the hunter's wolf on a gorilla): the card loads the creature by its NPC ID on its own model, unseen, and when the game answers the creature appears and its face is kept for next time (three tries per creature a session; the icon stays only if the game doesn't know it).
- **Wild Gambit, Pick Pocket reworked:** the rogue now trades a card in their hand for one in the opponent's hand, at most 2 spikes bigger than the card given up; never either player's hidden card, never a spell card. Click the spell, then a card of yours (the cards that can trade glow), then the card of theirs to take (only those within reach glow). The practice gambler takes the biggest step up it can. Nothing on the board changes, so Reincarnation and Divine Shield don't come into it. PvP protocol 12 (both players need this version).
- **Wild Gambit, Freezing Trap stays hidden:** the opponent's spell card no longer glides to the square it trapped; it fades where it is (the sound and the note still say a trap was set). Your own trap still shows you its square.
- **Wild Gambit:** the candle's flicker sits on the flame; the Back arrow on the pick screen moved up off the board's edge.
- **Chat messages wear the Almanac's mark**: every line the Almanac prints starts with its logo (the crimson journal) and "Azeroth Almanac:" in the logo's red, instead of light blue. Wings & Whispers' lines come the same way (logo, red name, then "Wings & Whispers:"), as Wild Gambit's already did.
- **The Journal, rearranged** (Shannon's design): the overview moves to the left, its cards two to a row with the new painted art (Zones, Places, Dungeons, Creatures, Items, Quests, Merchants, Trainers, Recipes, People, Flight paths, Gathering, Fishing, Levels, Characters), each with its count and a green +n for this session, then Research, Milestones and First to find. Pick a card and the list (now bottom right, under the Journey) shows only those entries, newest first; pick it again, or All discoveries, for everything. Hover an entry: its journal record in a tooltip (who found it and when, where, how often seen, who else) and its spot lit on the Journey; click: open it on its own page (a level opens Characters; a milestone is just its tooltip). The Overview button and the Kind filter are gone (the cards do both); the Journey is a little shorter (300) so the list has more room. Recent discoveries left the overview (the list is newest first). The Items card wears the painted treasure chest (an item's own entry still shows the item); Research labels shortened so none is cut off (Hunted, Master Hunter, Defeated, Quests done ...). Each Research card opens its page on just what it counts: Herbs picked, Veins mined, Fish caught and Skinned open Gathering with only that group open; Hunted and Master Hunter open Creatures on that tier (every type and zone); Defeated opens every creature; Quests done opens Quests on the done ones, every zone open. Each card's tooltip says where it goes.
- **Dungeon cards: an abandoned look** (full game restart: new textures): the gold word-art names are tarnished, grimy and chipped, with fine scratches; the stone arch has cracks, dirt and soot, a little moss, and cobwebs in the doorway's upper corners; the parchment edge has water stains and small scorch marks; the dungeon's picture is a touch dimmer. Wild Gambit's event card too.
- **Fix: a dungeon listed twice** (seen with the Hall of Thanes): a record made by `/aa seeddungeons`, or kept under a made-up key for a WoW Forever dungeon, now gives way to the real one once the game has named the dungeon ("The Hall of Thanes" and "Hall of Thanes" count as one). The real card also gets the dungeon's levels and word-art name from the records whichever way the name is written.
- **Toasts never cut text off** (no more "New zone discove..."): the heading and the detail ("Eastern Kingdoms") share the top line only when both fit whole; otherwise the detail drops to its own line under the name. A long name takes a smaller font, then two lines, then three small ones, rather than ending in "...".
- **Dungeon cards, reworked edges** (full game restart: new texture): the stone arch now reaches into the parchment border (no flat tan strip between them); the parchment's outer edge is worn and nibbled, darkened like old paper, with see-through tears instead of a clean rectangle; each card has a soft drop shadow in its own shape. Wild Gambit's event card the same.
- **New painted art** (full game restart: new textures): the dungeon name plate (carved stone, knotwork corners, a recessed panel for the gold name) on the Dungeons cards and Wild Gambit's event card, replacing the drawn stand-in; **Recipes** (the open recipe book) on its side tab and the minimap menu, and on recipe entries; **Training** (the lectern and glowing rune) on trainer toasts and Journal entries; **Merchant** (the market stall) on merchant toasts and entries; **Fishing** (the rod, bobber and creel) on fishing toasts and entries. **Level up** (a hero in silhouette, a beam of gold light rising from them) on level-up toasts and Journal entries. **Flight paths** (Alliance): a painted war gryphon on its perch, on flight toasts, Journal entries and the Journey's flight pins; Horde characters see a painted wind rider on its totem perch (the action bar's own gryphon was tried first and didn't read well at icon size). **Wild Gambit's window** wears the new painted icon in its gold corner frame (it was a Darkmoon card icon). `/aa toast` includes a new flight path toast.
- **"Mark all seen"** on the New group's header (every page with one): clears the New group and the tab's count without leaving the page.
- **Journal: herbs, veins and chests show their own item** (a Peacebloom entry shows Peacebloom; a chest that gives several things keeps the Gathering painting), in the list and the entry's details. The toast keeps the Gathering painting.
- Lockpicking stays with things that hold loot (chests, footlockers, lockboxes); doors aren't recorded (decided).
- **The Journey recorder** (DESIGN 74). The Journey now follows the path you really walked: while you move, where you are is noted every 5 seconds (once you've gone about 15 yards; standing still or AFK adds nothing), per character, per day, kept small (days older than a week are thinned). The line shows how you moved: a gryphon where a flight took off and where it landed (the flight isn't drawn), a hearthstone where you arrived by hearth, the portal swirl where you went into or out of a dungeon and at both ends of any jump nothing explains (a mage portal, a summon), a skull where you died; boat and zeppelin rides fainter, the ghost run back fainter still. Your discoveries stay the dots you can click. Only your own characters; nothing is shared. Settings > General: "Record my journey". New file: **full game restart**.
- **Dungeon cards: word-art names, a dark name plate, the creature cards' parchment** (#31, #32, #33). Every dungeon and raid name is gold word art in the LifeCraft font (bevelled, bronze-outlined; raids in a deeper red-gold), on the Dungeons page's cards, the big name on a dungeon's page, and Wild Gambit's event card; a name without word art falls back to the plain text. The plaque under the arch is now a dark recessed plate with a bronze rim so the gold stands out (a stand-in until the painted plate art arrives). The cards' edge is the creature cards' own painted parchment (worn, stained) instead of the flat parchment and drawn line. On Wild Gambit's event card the plaque holds the dungeon's name and the event's name moves under the card, over its rules. New textures and file: **full game restart**.
- **Dungeons: the portal swirl** (#45). Fixed while testing: the Hall of Thanes didn't swirl while you were in it (WoW Forever's own dungeons come back from the game without an instance ID); the dungeon you're in is now also found by name ("The Hall of Thanes" matches "Hall of Thanes"), from the instance's name or the zone's. New `/aa where`: what the game says about where you are (instance info, zone names, map) and which card the Almanac thinks you're in. Hover a dungeon's card and a violet-and-gold portal opens in its doorway, turning slowly with a gentle pulse, over the scene and under the stone; it fades when the mouse leaves. The dungeon you're in keeps it swirling (a little brighter) on its card, and behind its name on its page. Settings > General: "Portal swirl on dungeons".
- **The Journal in three panes, with the Journey** (#35). The timeline on the left is narrower; top right, the **Journey**: where you went, on the game's own map art, drawn as a time lapse each time the Journal opens (a gold line through the places in the order you reached them, its head glowing), then left drawn. Today, Week (last 7 days), Month (last 30) or All; Play / Pause; Everyone shows every character at once, each in its class colour, on one clock (the header's character filter shows that character's). The map is the zone you're in, or the continent when the line leaves it. Hover a dot for what you found there and when; click it to open that entry. Click an entry in the list: the Journey turns to that zone and rings its spot. Larger gives the Journey the whole right side. The details and the Overview sit in the bottom pane. Until the Journey recorder exists the line joins your journal's own places (each discovery), so it's straight between finds. New file: **full game restart**.
- **The skill a node needs** (#36). Every herb, vein and locked chest now says what it takes: "Herbalism 125" on its row in Gathering, a "Needs" line on its page and a line in its map pin's tooltip, coloured for the character you're playing as the game colours gathering (red too low, orange, yellow, green, grey when it gives no more skill-ups). The levels come from the Classic lock table, added to the hidden database; if the game's own tooltip on a node names a different level (WoW Forever may change some), the Almanac takes the game's.
- **Rogues: lockpicking** (#37). Follows Settings > Almanac shows: for the account, lock levels show on every character when a rogue is on the account ("Lockpicking 70  Shadow can open this", coloured by that rogue's skill); for this character only, only a rogue sees them.
  - A **Locks** group on Gathering: the locked chests and footlockers you've met (out of Chests and objects) and the lockboxes you've come across (Battered Junkbox, Iron Lockbox ...), each with the level it needs; a lockbox opens its item page, which says "Pick the lock: Lockpicking 70".
  - Every Pick Lock on a chest is recorded: times, by whom, the skill at the time; a pick that fails because the skill is too low notes "Too hard for Shadow at 60" on the chest's page until that rogue picks it.
  - Lock ranks and toasts like gathering: Apprentice at the first pick, then "Journeyman Lockpick" at 5, Expert at 15, Artisan at 50, Master at 200.
  - Lockpicking gets its own card on Characters > Professions; it opens Gathering on Locks.
- **Fix: herbs on the Gathering page had no icon** (#44). A herb you've only seen (never gathered) now shows its own herb (a sighted Peacebloom shows Peacebloom), from what the hidden database says it gives, as the map pins already did; the node's portrait too. The Herbs icon itself is now the herb tracking icon (file 133939, which this client loads) instead of a name that drew blank, on the Gathering page, the herb Apprentice badge, map pins and the herb milestones.
- **A new Murloc Tac Toe icon** (`Media\MurlocTacToe_Icon.tga`, 256 x 256): a grinning murloc with a lily pad and a violet flower, wooden Xs and Os, bubbles and fireflies. It replaces the murloc badge in the window's corner, and the old icons in the minimap button's menu (the murloc-costume chihuahua), Settings (the fish) and the flight prompt (the murloc head). A replaced texture: `/reload` is enough.
- **A new Wild Gambit icon** (`Media\Icon_WildGambit.tga`, 256 x 256): three glowing cards fanned out with a gold coin and purple-flowered vines, painted for the job, replacing the blurry 64 px crop of the logo. Shows in the minimap button's menu. A replaced texture: `/reload` is enough.
- **Follow button: footsteps** (Asia): the button is now a pair of gold footprints with no frame, a small press nudge, and a gold aura (two soft rings of light) behind them that breathes the whole time you are following someone (it starts when the game says you follow and stops when you stop; the tooltip names who you follow); it greys when the target can't be followed. The button sits on the MEDIUM strata, above the target frame (which took clicks wherever it overlapped the button, so the prints themselves didn't respond), and under the windows; its click area is the prints plus a small margin (about 1.3 times their size each way). New texture `Follow_Footsteps.tga` (full game restart). The footsteps are the new default icon: once, a saved winged boot (the old default) switches to them, and the Settings picker shows the right name; the boot stays a choice in Settings > Follow button > Icon and then sticks.

## 0.68.9

- **The Almanac's new logo** (the closed crimson journal with its gold compass, `Media\Logo_Almanac`) replaces the game's red book everywhere: the AddOns list, the minimap button (whole, not cut round) and its menu title, the addon compartment, the window's fallback portrait, Settings > General, the "Almanac" line in other players' tooltips, the update quest's portrait, and any icon the game can't find.
- **The journal badge** (the open journal, a page burning with gold writing, `Media\Badge_Journal`):
  - the Journal page's icon (tab, window portrait, the minimap menu's Journal row);
  - toasts: the old "Almanac" tag (red word on a dark strip) is gone; toasts that write a journal entry (discoveries, levels, milestones, fully explored) wear the badge as a seal over the top right corner, half over the gold frame, its page glowing as the toast arrives. Tier ups don't write an entry, so they don't wear it;
  - every entry on the Journal page has a small seal on its icon's corner (the icon still shows what the entry is about).
- Issues 24 and 25.

## 0.68.8

- Fixed: a Lua error hovering "Pin last kill" on a creature from `/aa seeddungeons` (the seeder stored the last kill as a time, not a spot). The seeder no longer sets it, and the button only shows for a kill with a spot.

## 0.68.7

- **Boss names on the Dungeons page** come from the creature's own record once the game has named it; the dungeon's entry for a boss could still say "Boss #1696" from before (pins, lists, the boss's header, loot notes).

## 0.68.6

- Dungeon cards: the parchment rim over the arch's top is a sliver now (the sides and foot unchanged).

## 0.68.5

- **Dungeon cards: the arch fills the card**, the parchment only a thin rim round it, the same width on every side (as the creature cards' art fills theirs). The dungeon's name stays on the arch's plaque; nothing else is written on the card.
- **Under the card:** "5-man · levels 13-20", then "Bosses killed: 3 of 4 met".
- **Group size in its tier colour** (item quality): 5-man green, 10-man blue, 20-man purple, 40-man orange; under the cards, in the dungeon's header, its Overview and a boss's Where.

## 0.68.4

- **Dungeon cards look like cards.** A parchment face edge to edge (as on the creature cards) with a drop shadow and a thin dark edge; the stone arch is smaller, inside it, and the group size and levels are inked on the parchment under it ("5-man · levels 13-20"). Under the card: bosses killed of those met.
- **Group size instead of "Dungeon" / "Raid"**: on the cards, the dungeon's header, its Overview (Group size) and a boss's Where. The size is what the game says inside (recorded each time you enter), else the usual one: 5 for dungeons, 10 for Blackrock Spire, 20 for Zul'Gurub and Ruins of Ahn'Qiraj, 40 for the other raids.

## 0.68.3

- **Dungeon maps: no black band.** Blizzard's map picture fills only the top left 1002 × 668 of its 1024 × 768 tile grid; only that part shows now (boss spots unchanged).
- **A boss's "Where"** names its dungeon (click to open it there), since inside a dungeon the game doesn't say which map you're on; it used to say "?".
- **`/aa seeddungeons` fills everything** (development only): real boss names (a new dev file, `Modules\DevSeedNames.lua`, from AtlasLoot Revival's data), every boss at Master Hunter or beyond (3 to 200 kills), and the facts a fight would record: health samples, a self-heal on some, abilities that hit you with damage figures, a debuff, casts, every drop with counts, money and skinning. Running it again refills the seeded bosses; your own records are left alone.

## 0.68.2

- **Dungeon floor maps.** This client's `C_Map` has no dungeon maps (and inside one, the game doesn't say which map you're on), but Blizzard's own dungeon map art is still in the game files. The Dungeons page now draws each floor from those pictures (`Interface\WorldMap\<dungeon>\`, 12 tiles in a 4 × 3 grid), as Plus Everything's dungeon journal did.
  - Bosses you've met stand on the map as round portraits at their spot from AtlasLoot Revival's data (MIT, already credited in `Licenses\`). Unmet bosses still aren't drawn.
  - Dungeons with several floors get a floor picker (arrows and the floor's name); choosing a boss turns to its floor, and bosses met on the other floors are listed under the map.
  - 27 dungeons and raids have maps; Hall of Thanes and Ruins of Lordaeron keep their journal art and a boss list.
- `tools/build_dungeons.py` now keeps each dungeon's map folder and floors and each boss's floor and spot; the loot and boss data are unchanged.
- The 0.68.1 "floors found by name" lookup is gone (it found nothing on this client), and `/aa seeddungeons` no longer makes up boss spots.

## 0.68.1

- **Dungeon cards: the scene fills the arch.** The game's journal backgrounds only fill the top left of their texture (the rest fades to nothing), so the cards showed a dark band; now only the picture's own part is used, reaching under the stone. The same fix is on Wild Gambit's dungeon event cards.
- **Back** on a dungeon returns to the collection.
- **Floors found by name:** a dungeon with no floors recorded (inside, the game may not say which map you're on) now looks its floors up by its name among the client's maps.
- Polish:
  - the bosses are listed once, on the left (the Overview now shows met / defeated / mastered);
  - shorter notes ("3 kills");
  - a chosen boss's subtitle shows its level, type, research tier and kills;
  - the count is out of 28 (Lower and Upper Blackrock Spire are one instance).

## 0.68.0

- **The Dungeons page, redesigned** (design: `docs/DESIGN.md` section 73).
  - **Collection:** every dungeon and raid you've found is a card (the stone arch, its journal art, flickering torches), four to a row, dungeons then raids by level. Hovering grows a card; under each are its levels and the bosses killed of those met; the header counts how many of the 29 you've found.
  - **The dungeon** (click a card):
    - its floors on the game's map art, with a round portrait where you met each boss. Click a portrait to choose the boss; bosses with no spot are listed under the map.
    - on the right, the dungeon's **Overview**: facts, bosses met (unmet ones only counted), other creatures recorded inside, loot from its bosses, your characters' runs and its Wild Gambit event.
    - for the chosen boss, **Abilities**, **Loot** and **Other**, as far as its research tier unlocks them: 1 kill for every ability, 3 for the full loot table, immunities and resistances.
  - A dungeon whose floors can't be drawn shows its journal art.
- **Developer: `/aa seeddungeons`** (with `/aa debug` on) fills your Almanac with every dungeon and raid, their bosses at assorted kill counts, loot and runs, for testing; `/aa seeddungeons clear` takes it all out again. Nothing you recorded yourself is changed. Bosses still called "Boss #…" get their names the next time you change zone outside an instance.
- New files: **full game restart**.

## 0.67.4

Fixes from the WoW Forever addon developer guide (wowforeverguides.com/addons, beta build 69913):
- **Profession skill levels are read again.** The skill list now comes from `C_SkillInfo`; the old `GetNumSkillLines` / `GetSkillLineInfo` don't exist on WoW Forever, so the Trainers page's profession bars and gathering's skill check had nothing to read. Shared helpers: `ns.NumSkillLines()`, `ns.SkillLine(i)`.
- **Waypoints no longer trip "Interface action failed because of an AddOn".** The extra `C_SuperTrack.SetSuperTrackedUserWaypoint` call is protected on WoW Forever and is gone; the waypoint itself is set as before.
- **Nameplates are read a frame later** (Creatures, Townsfolk, Quest Targeter, the hidden interact nameplate): the event comes before the plate's unit is filled in, so creatures and NPCs seen only on nameplates were sometimes missed. Party Plates already did this.

## 0.67.3

- **Dungeon cards: no washed-out scenes.** Some journal pictures fade out toward their edges, and the parchment showed through them (Maraudon looked pale and misty). The scene now sits on a dark backing.

## 0.67.2

- **Dungeon cards look like the other cards:** the Almanac's parchment sits behind the stone frame, and the event's name is in dark ink on it.
- **A bigger scene in the arch:** the journal art is closer in and reaches under the stone.
- **More drama:** the card holds the stage longer, then steps aside, and the event plays out in full view (every effect runs about 60% slower).

## 0.67.1

- **Developer: a dungeon events debug panel** (removed once the events are done; `QoL/WildGambitDebug.lua`). With `/aa debug` on, `/aa wgdebug` or the **Dungeons** button on the Wild Gambit table opens it:
  - one button per event (raids in orange, WoW Forever's in blue), each with the rules in its tooltip, greyed while it would change nothing;
  - **Random event**, **New practice game** and **Show the table**;
  - a status line: whose turn it is and which event has fired.

## 0.67.0

- **Wild Gambit dungeon events** (practice games; design: `docs/DESIGN.md` section 72). Each time a card leaves your hand (a card played or your spell cast) there's a 5% chance, once a match, that a dungeon you've entered sets off its event at once. The dungeon's card rises over the board on a violet portal, with flickering torches, its journal art and "Triggered by" whoever set it off, and the event hits both players. All 29 dungeons and raids have one, among them:
  - **Shadowfang Keep:** no magic, both spell cards gone under an anti-magic dome.
  - **Gnomeregan:** every card placed may blow up (1 in 4); its player gets a new card and goes again.
  - **Molten Core:** fire and meteors wipe the board, and both players get a new hand.
  - **Onyxia:** a row is breathed away.
  - **Naxxramas:** a square freezes over.
  - **Uldaman:** the board's cards turn to stone.
  - **Ruins of Lordaeron:** every card changes sides.

  Lasting events keep their card small at the board's corner (hover it for the rules). An event that would change nothing is never chosen.
- New cards come from your whole collection once the three reserve cards are spent.
- Developer: `/aa wgdungeon [dungeon]` (with `/aa debug` on) fires an event now in a practice game; `/aa wgdungeon list` lists them.
- New textures and new files: **full game restart** (not /reload).

## 0.66.4

- **Murloc Tac Toe: the Bombay Cat is offered in the Hallow's End line-up.** It was looked for only among your companions, and this client's companion lookup never found it; it now loads from its own creature (NPC 7385), so you don't need to own the pet.
- **Murloc Tac Toe: the line under each player card fits.** The champion and the record ("Plagued Cockroaches   Mudfin") are now one centred line the width of the card, ending in "..." if too long (a long champion name used to run off the card's left edge).
- **Murloc Tac Toe: the "Your turn" ribbon sits lower,** clear of that line, with the board 12 px further down to make room (the window is 837 x 699).

## 0.66.3

Asia's work, merged 2026-10-07: the wg-spell-cursor and murloc-tactoe-restyle branches. (Also: the dungeon cards' design moved to DESIGN section 72, since 70 was already Gem Match's board.)

- **Murloc Tac Toe in the mini games' look** (Asia): the dark window background, the carved-oak buttons with gold lettering, the shared gold dragon frame round a murloc-head corner icon (the empty black circle is gone) and Wild Gambit's carved VS shield.
- **Murloc Tac Toe, a painted swamp board** (Asia): a carved mossy-oak board with vines, mushrooms and a lily pad round nine sockets (`MurlocTacToe_Board.tga`), with Gem Match's carved side panel and carved pop-ups, a murloc badge as the corner icon, a swamp ribbon carrying the result, and mossy carved arrows to choose your champion. The window is 837 x 687. New textures: full game restart.
- **Murloc Tac Toe, refined** (Asia): carved rings round the pieces instead of the neon ones, a glowing winning line with a light that leads it, soft round glows, the status line on the green ribbon, fireflies over the board, and the idle banner as the swamp ribbon.
- **Murloc Tac Toe, a win to remember** (Asia): fireflies burst up from the winning line, and the winner's card glows while its creature celebrates.
- **One soft click on every wooden button** (Asia): Wild Gambit, Gem Match and Murloc Tac Toe, each following its own Sound setting.
- **Murloc Tac Toe, whole creatures** (Asia): the camera stands further back and the model frames have headroom, so tall creatures keep their heads; `/aa mtt cam <champion> <zoom>` tunes one.
- **Cleaner art edges** (Asia): the magenta tint left in the loops of the rope divider (Gem Match and Murloc Tac Toe) is gone, and the other cut-out pieces were converted again with the same fix. New textures: full game restart.
- **Murloc Tac Toe, choosing after a game** (Asia): changing your champion (or the computer's) after a game now changes the cards at once, and the sound you hear is the new champion's, not always the murloc's.
- **Murloc Tac Toe plays swamp music** (Asia): the game's light Jungle day tracks, one after another at random while the window is open (they replace the zone music until it closes), with a Music on/off button beside Sound.
- **Murloc Tac Toe: stumps and champion pickers** (Asia): each creature stands on a mossy stump in a pool (the cards are taller), and a Champions block in the side panel chooses your champion and, for a practice game, the computer's (or Random).
- **Murloc Tac Toe comes alive** (Asia): your champions are the pieces: small animated 3D models standing in the sockets (they act on being placed, the winner's cheer and the loser's slump); each player card has a carved nameplate with the creature standing behind it, and a gem lights on the nameplate of whoever's turn it is. Voices and swamp ambience can be set in game (`/aa mtt voice`, `/aa mtt ambient`, `/aa mtt sound`) until their sound IDs are built in.
- **Hallow's End champions** (Asia): the Sinister Squashling, the Bombay Cat and the Plagued Cockroach join Murloc Tac Toe's champions from 18 Oct to 1 Nov (the same dates as Wild Gambit's Hallow's End board). The Squashling and the cockroach are found by their creature IDs a few seconds after login; the cat from the Bombay pet among your companions (you need to own it), or set it by targeting a Bombay cat and typing `/aa mtt champion bombay`. The holiday calendar check is now shared between the two games.
- **No repeats in Murloc Tac Toe's sounds** (Asia): a champion's voice (and the ambient sounds) never plays the same sound twice in a row where there is a choice; the music already avoided it.
- **A crunch for the Plagued Cockroach** (Asia): one sound (the cockroach's death, file ID 559315) plays for placing a piece, winning and losing. Change it with `/aa mtt voice`.
- **Squish sounds for the Sinister Squashling** (Asia): placing a piece, winning and losing play eight squelchy Azure Span decay sounds (file IDs 4555783-4555797). Change them with `/aa mtt voice`.
- **Cat sounds for the Bombay Cat** (Asia): placing a piece, winning and losing play the cat mount's meows (file IDs 3598605-3598623). Change them with `/aa mtt voice`.
- **A Hallow's End look for Murloc Tac Toe** (Asia): from 18 Oct to 1 Nov the board is a darker oak one with pumpkins, candles and cobwebs, the side panel's dividers become bat-and-pumpkin ones, a heap of pumpkins and sweets sits at its foot and the drifting fireflies turn to embers. Same dates as the seasonal champions (`/aa mtt season` shows it early).
- **Champions** (Asia): choose who you play as with the arrows beside your creature; your opponent sees it. The Sprite Darter (with the Sprite Darter Egg's icon) and the Excitable Slime are found by their creature IDs a few seconds after login and join the choice (`/aa mtt champions` lists what was found). Challenge, accept and rematch messages carry the champion; older versions still play (murloc against gnoll). Details: `docs/DESIGN.md` section 71.
- **Wild Gambit, an aimed spell glows at the cursor** (Asia): once you click your spell card and it is waiting for a target, the cursor wears a pulsing blue glow and sheds sparkles until the spell lands or you put it back. Picking a card from your hand while a spell is chosen also puts the spell back (and takes that card).

## 0.66.2

- **Developer: `/aa ejscan`** (with `/aa debug` on) checks which dungeons and raids have the game's dungeon journal art on this client: backgrounds, lore pictures, journal buttons, group-finder art and loading screens, trying several spellings of each dungeon's name. Results are saved to `AzerothAlmanacDB.ejscan` on `/reload`. For the Wild Gambit dungeon cards (DESIGN section 72).

## 0.66.1

- **Fix: a dungeon creature's journal line showed where you were when it got its name** (e.g. Orgrimmar), not the dungeon. The corpse's spot is now kept until the creature is named, and the journal line uses it. Lines already written by 0.66.0 are moved to the dungeon once, the first time you're outside after updating.

## 0.66.0

- **Dungeon creatures are recorded from their corpses.** Inside instances the game hides every creature's GUID and name from addons (in and out of combat), and the combat log is closed to addons, but the loot window still gives each corpse's real GUID. Looting a corpse now makes its Creatures record if it has none: the kill is counted, the loot recorded, and the dungeon's map logged. Its rank comes from the Classic records.
- **Names arrive on the way out.** The game only answers "what is NPC 11320 called?" outside instances, so a creature first met in a dungeon shows as "Unknown creature #11320" until you leave. Then it gets its name, its journal line and its discovery alert. Seeing it anywhere its name can be read also names it.
- **Groupmates' loot counts.** When someone else in the group loots a corpse inside an instance and runs the Almanac (0.66.0 or later, with "share" on), their Almanac tells yours, so the kill still counts for you. Loot statistics still count only corpses you looted.
- **Boss stand-ins fold into the real creature.** Once a boss's corpse is looted and named, its 0.65.4 encounter stand-in (e.g. Oggleflint under -2732) merges into the real record, keeping the larger kill count, and the Dungeons page points at the real one. A boss counted by its encounter isn't counted a second time when you loot it.

## 0.65.4

- **Dungeon bosses reach Creatures.** Inside instances the game hides a creature's GUID and name from addons, so a boss like Oggleflint was counted on the Dungeons page but never made a Creatures record. Now the boss encounter makes that record: the boss's name, level, rank and type, where it was fought, and kills that count toward its research tiers. Where its NPC ID can't be read, it's kept under the encounter's number. Bosses killed before this update get their record (with their kills) the first time you log in. The Dungeons page now links them to Creatures. Ordinary creatures inside instances still can't be identified (the game hides their names too).
- **Healer Assist pets on the game's pet frames:** a party pet's icons now start in the same column as its owner's, and its paw print is hidden, because the pet frame already shows it's a pet. Tip: party pet frames show after `/run SetCVar("showPartyPets",1)` and a `/reload`.

## 0.65.3

- **Healer Assist beside the portraits:** with "right", the icons now start under the name plate, level with the health bar (they used to start level with the name). A pet with no frame of its own (party pet frames are often hidden) now gets its line of icons just under its owner's, a little indented, instead of being left out (needs "Group members' pets" on; your own pet keeps its pet frame).

## 0.65.2

- **Healer Assist: icons on party members' frames.** This client's party frames have no global names (the old `PartyMemberFrame1` ... don't exist), so a party member's icons went to the Healer Assist window instead of under their portrait. The frames are now also found as children of the party frame (and the raid-style party frame), pets included. `/aa heal debug` now lists which frame each member's icons are on.

## 0.65.1

- **Fix: opening Wild Gambit could throw "attempt to perform string conversion on a secret string value"** when a nameplate or your target belonged to a unit the game keeps secret (enemy nameplates in combat). Every unit Wild Gambit reads (opponent nearby, Play Wild Gambit on a unit, challenge by target, portraits, your pet) now goes through `Readable`: a secret counts as unknown, so that unit is simply skipped.

## 0.65.0

Asia's `gem-match-wood-board` branch merged into main (with everything up to 0.64.2).

- **Gem Match, a painted wooden board** (Asia): a carved-oak board with the gems in its sockets (`GemMatch_Board.tga`), a carved side panel with a score plaque, rope divider and gem pouch, a "Well played!" game-over panel with a ribbon and spilling gems, flying gem shards when gems clear, a louder hint (only from the Hint button), a gold glow on the picked gem, and a "Choose your game" mode switch. Best scores now come from your guild, group and online friends. The window is 918 x 620. New textures: full game restart.
- **Shared window pieces** (Asia): the wooden buttons, their gold lettering, the gold elite corner frame and the gold headings moved from `WildGambit.lua` into `QoL/WindowUtil.lua`, so Gem Match and Wild Gambit share them (Wild Gambit looks the same).
- `tools/art_convert.py` gains `board` and `cut` modes. Details: `docs/DESIGN.md` section 70; checks: `STATUS.md` (Gem Match items).

## 0.64.2

- Minimap button menu: the mini games sit under their own "Mini Games" plate (a dark band between gold rules), Z to A: Wild Gambit, Murloc Tac Toe, Gem Match; a thin gold rule closes the section before Settings. Menus can now have section plates (`section = true`) and thin dividers (`divider = true`).

## 0.64.1

- **Friendly NPCs no longer get a nameplate and health bar when friendly nameplates are off.** The cause: the gathering highlight turns on the game's interact nameplates (it needs them for nodes), and the game gives the NPC you face one too. That NPC plate is now made invisible unless your friendly nameplates are on; a gathering node's plate is untouched. Settings > Gathering > Game display: "Nameplates on friendly NPCs I face" brings them back if you liked them.

## 0.64.0

The last part of the review: speed, clearing out what's no longer used, and polish.

- **Faster:** minimap gathering pins only look at the continent you're on; an open Almanac page refreshes only when something it shows changes; milestones are counted in one pass over each kind; the journal is trimmed in chunks past its cap instead of on every entry; "x of y areas" answers are kept for 30 seconds (dropped when you explore somewhere); Healer Assist in a raid works every other tick.
- **Removed:** the game-art Wild Gambit board, card ornaments and talent-painting card backgrounds (the painted ones replaced them long ago); the board "eyes" and "crest" support; the Grounding Totem code (no class has it); the old spell buttons by the portraits; unused helpers (`WL.Synced`, the old card tooltip, a duplicate chat helper, a never-read tutorial flag); the old Merchants page (merchants live in People); `UI/Pages/Placeholders.lua`; `/aa setkills` and the art recording session (`/aa artlog`). Saved data drops what nothing reads any more (each character's "firsts" lists, two old exploration fields, an art recording), and a merchant's price history keeps only changes from the last 30 days for items still on sale.
- **Developer commands** (`/aa maptest`, `art`, `toast`, `atlascheck`, `whatis`, `cards`) answer only with `/aa debug` on.
- **Polish:** a Wild Gambit card with no kills shows no skull and 0; closing the Wild Gambit window mid-game (Escape, the close button) keeps the game in the bar, one click back; the pick note no longer lingers on the lobby; trainers in Places and the journal open their People page; the minimap button's menu lists every page; a zone or place counts a visit when you arrive, not at every subzone and indoor change; "Your characters" lists sort by name (not by class colour); Reset window positions also puts back the alerts and the gathering button; stale comments brought up to date.

## 0.63.0

The second part of the review fixes: the character-only Almanac, settings profiles, Healer Assist and smaller polish.

- **"This character only" fills its gaps:** something new to the character you're playing now gets its alert and journal line even when another character found it first; milestones are counted per character as well (a "Milestone reached (this character)" alert, and the journal's milestone list is that character's own); gathering totals, kill-based tiers and boss kills in milestones follow the character; gathering pins on the maps, people on the world map, mailboxes and "sold by" lists show only what this character has found; zone links skip zones this character hasn't been to.
- **Settings profiles hold choices only:** what's saved is the list of settings the defaults (and the Settings window) define, never what a helper has learned or one-off upgrade flags. Switching profile replaces every choice it covers (one the profile lacks goes back to its default). Copy from... and Delete keep where your windows are. A character new to the Almanac opens every window in its default spot instead of where the last character left it. The character key is the same from the first moment of loading (the realm name read the normalised way).
- **Healer Assist:** the screen-edge alert now works in combat while the game hides health (a red edge per member under attack below the danger level, following the game's health curve; no sound in that case, as the number can't be read); the red throb on buttons uses your Danger level setting instead of a fixed 30%; out-of-range or out-of-mana buttons grey out in combat too; a newly learned rank updates the existing buttons; a pet no longer pushes a more urgent member off the panel, and the line joining a pet only links it to its own master; combat starting mid-drag drops the panel where it is; the opacity setting changes only the opacity (no full re-layout).
- **Threat monitor:** "Pulling aggro at %" goes up to 100 (the game's figure never passes 100, so higher settings never warned); saved values above 100 count as 100.
- **Gathering highlight:** "The game's own" search direction is kept as a real choice (it survives profiles and reloads).
- **Quest Targeter:** mobs your group members' pets are fighting count as yours.
- **Hollow minimap rings:** a game not restarted since the ring art was added shows the pin see-through instead of nothing.
- **Exploration:** "x of y areas" finds zones whose achievement wasn't loaded yet the first time it looked (it checks again, at most once a minute).
- **Slash commands:** `/aa help`; `/aa gathering` (also herbs, ore, fishing) opens Gathering; `/aa people check` works again; `/aa tf` opens the people-on-the-map settings; an unknown command says so before the list; the list matches today's pages.

## 0.62.0

Fixes from the review of everything since the dungeon module, and player-match safety. **Protocol 11**: both players need 0.62.0.

- **Wild Gambit, the pick cap:** your picked card still plays at full strength, unless the two hands would end more than 3 spikes apart even with every other card at its lowest. Then it drops a tier at a time (never below its floor), only as far as needed, and you're told: a line in chat, a note on the table, and the red down arrow on the card. The pick note says it may be downgraded. In matched-collection tests this happens in about 1 game in 400.
- **Player matches hold up when messages go missing:** every whisper goes out through one paced queue (retried when the game turns it away); a setup with cards missing after 15 seconds is sent again and asked for again, and called off after 40; a "still here" every 15 seconds during a game, a note after a minute of silence (End, not counted / Keep waiting), and the game is called off after five minutes. A move this screen can't play now cancels the game instead of leaving it stuck.
- **Cancelled games** show a "Cancelled · Not counted" banner (out of step, a card the other Almanac couldn't accept, an opponent who stopped answering).
- **Games end even when the window is hidden:** the result counts the moment the last card is placed; tucked away, docked or closed with Escape, the game still finishes.
- **No more abandoned games:** starting something else during a practice game (Play Wild Gambit on a unit, `/aa gambit new`, the lobby, the tutorial, a challenge) asks to forfeit it first; during a player match you're asked to finish or Leave. Accepting a challenge mid-practice says it forfeits the practice game. The tutorial is set aside quietly.
- **Tutorial:** the coach waits while the window is tucked away and carries on when it's back; after the tutorial, "Play for real" starts a game against a creature (it could re-challenge your last player).
- Started in combat: the game is paused from the first move (and the other player told). Combat flickering on and off sends one pause message, a second later.
- Received hands are checked against the table's spike budget; skull cards (level unknown) are no longer refused.
- Freezing Trap: only your own traps rule a square out (the other player's hidden traps no longer show by being untargetable).
- Another version challenging you gets a reply naming your version, and you see theirs; only the player you challenged can call off your challenge. Matchmaking across realms compares full names, so exactly one of two lookers sends the challenge.
- **Almanac:** resetting the Almanac keeps settings profiles and the blocked-action log; a merchant's stock refreshing while you shop (a purchase, a buyback) no longer counts as another visit or finds every item again; map pins left over from a longer list no longer come back with Places' pin toggle.
- **Quest Targeter:** no nameplate scan while it's off; an item name found nowhere and each drop list are remembered for a short while (fewer full searches several times a second); a target listed twice counts once.

## 0.61.1

- Places map: hovering a place that has no outline (pinned places) shows its pin on the map the same way: temporarily, with the selected place's own pin stepping aside, and put back on leaving.

## 0.61.0

- **Wild Gambit: your picked card always plays at full strength.** Hands are still built to the shared spike budget, but the pick is never capped or lowered (not when building the hand, not when the two hands are evened out); the other four cards fill what's left and, when needed, drop below their usual floor tier (an elite may play at Sighted). Both players' picks are protected; the practice gambler's Easy setting may still weaken its own. Weakened supporting cards show a small red down arrow on their tier badge; a note under the pick heading says the card plays at full strength. **Protocol 10** (the lowered mark travels with each card): both players need 0.61.0. Tested: 400 random hands with a legendary pick never lowered it; with matched budgets 99% of hand pairs end within 1 spike.
- **Places map:** the place outline is 25% stronger (wider gold rim, brighter glow). Hovering a place in the list outlines it on the map shown; moving off puts back the selected place's outline (or none for a zone).

## 0.60.1

- Toasts 20% larger (331 x 115, icon 62): longer titles and names fit before shortening.
- Wild Gambit kill strip about 15% smaller (skull 7.5, number 7.3).

## 0.60.0

- **Toasts** carry the Almanac's mark: its icon (a quarter of the big icon's size) and "Almanac" in red, on a small dark tag at the top right.
- **Wild Gambit kill count, a trophy on every card:** the raid skull and the kills (account or character, as "Almanac shows" is set; companions their kills together; never the hero or a sheep) on the strip between the art and the name panel, placed per tier from each frame's measured strip; 1.2k / 15k for big numbers. Shown on both sides in player matches: **protocol 9**, both players need 0.60.0.

## 0.59.0

- **Settings profiles** (Settings > General > Settings profile, new `Modules/Profiles.lua`): every character uses Shared unless you pick This character or a named profile (New profile..., Copy from..., Delete this profile). A profile holds every choice of the Almanac and the helpers (on / off, colours, sizes, opacity); recorded data, prices, flight times, bags, Wild Gambit records and the "Almanac shows" choice are never in it. Each character now keeps its own window and button positions. Your current settings became the Shared profile. Switching reloads the interface.

## 0.58.0

- **Account or character Almanac** (Settings > General > Almanac shows): *My whole account* (as before) or *This character only*: every page, count, the journal, creature tiers and gathering ranks show only what the character you're playing has found, killed and gathered, and Wild Gambit plays that character's own cards. The window title names the character. Recording is unchanged; each creature and node now also keeps per-character kills / gathers (from this version on: earlier kills count for the account only). Prices, flight times and other characters' bags stay account-wide.
- **Minimap gathering pins** about 40% smaller (default 7, existing sizes scaled once; the size setting now goes down to 4).

## 0.57.0

- **Places:** zones are indented under their continent (places further in). Each zone shows how much of it this character has explored, from WoW Forever's exploration achievements: "7/12" on its row, an Exploration section with the areas still to find, and a "Fully explored" alert and journal line when the last one is found (the one exception to ground rule 9).
- **Creature abilities** show what one use does, from the spell's own tooltip ("15 - 25 per hit", "45 over 15 sec", or both); melee per hit from the Classic records once fought. The per-fight total moved to the tooltip.
- **Minimap button menu:** Places uses the new Places art, Characters your own portrait, Murloc Tac Toe the murloc-costume chihuahua, Wild Gambit a square cut of its logo (`Media/Icon_WildGambit.tga`).
- **Gathering highlight colours** (applied once): herbs #00FF00, ore #FFFFFF, chests #FF0030, quests #FFD130.
- **Minimap gathering pins:** while your Find Herbs / Find Minerals / Find Treasure is on, pins of that kind become hollow rings (`Media/Ring_Hollow.tga`), so the game's own dot for a live node shows inside.

## 0.56.0

- **Healer Assist:** "Show the icons" offers Beside the portraits (below / right) or The Healer Assist window. The window has a see-through dark mesh background (`Media/Panel_Mesh.tga`) in a thin gold border, with a Window opacity setting. Buttons not needed are fainter; a recommended spell is fully visible with a yellow throb, which turns red when the member is under 30% health (also in combat, where health is hidden, through the health curves). Pets sit indented under their master's row, joined by a thin line.
- **Threat Monitor and the flight bar** use the same mesh box and border, each with its own opacity setting.
- **People** now holds merchants too: a merchant's page shows your standing and their full stock with prices. The Merchants tab is gone (links and `/aa merchants` open People). The Trainers tab is renamed **Spells & Recipes**; the trainers themselves are on People.
- **Places:** zones are grouped under their continent (each folds); places sit under their zone. A place's page shows its zone map with the place outlined in gold (its own uncovered-area shape, a gold rim and a soft glow), or a pin where you first entered it when the game has no shape for it.

## 0.55.0

- **New menu icons** (`Media/Tab_*.tga`, painted): Characters, Creatures, Items, Quests, Gathering, Places, Dungeons, People. Characters shows the journal icon instead of your portrait.
- **Creatures page:** your Wild Gambit card grows 30% while the mouse is over it (no tooltip any more). Alliance and Horde creatures wear their faction crest at the bottom right of their portrait, on their list row, and on their Wild Gambit card (recorded from the next time you see them). Tier badge rings are half as thick.
- **Quests:** the page opens on "In your quest log". A quest in your log gets a yellow ! (Show in quest log, opens the game's quest log at it) and a Share button (offers it to your group; greyed when solo or not shareable).
- **Records:** "Print what's recorded" now summarises blocked actions (one line per function, how often, the latest) and only for the current version; older reports are cleared at login. New "Clear blocked log" button.
- **Quest Targeter:** creature health is secret on this client, so "already hurt" never worked: a mob fighting someone outside your group now counts as taken whatever its health, as does one tagged by another player; with taken mobs in sight, out of combat only the nearest untaken nameplate is targeted (no fallback to the closest by name).
- **Gathering highlight defaults** (applied once to existing settings): sparkle 32, reach 15, all around me, all kinds on (herbs #00A025, ore #3F837E, chests #FFD133, quests white), chime, the game's interact icon and object name off. Search direction is a full-width dropdown.

## 0.54.0

Asia's branch `wg-shuffle-dealer-button` merged into `main`.

- **Wild Gambit pick screen, Asia's rework:**
  - The Shuffle button is the goblin dealer in his carved ring (`Media/Dealer_Shuffle.tga`), captioned "Deal a new hand" ("Dealing..." while the cards move), over Begin; he says one of three lines each deal, never the same twice running.
  - Begin is larger, with a breathing glow, a sweeping light streak and gold sparkles; the Back arrow is painted (`Media/Back_Arrow.tga`), larger and ringless.
  - The hand trays are a wooden coin tray (`Media/Tray_Coins.tga`); "Choose a card" / "Choose your class" headings with gold rules and diamonds; the Your spell card enlarges on hover; the corner icon in a gold dragon ring.
  - Aquatic creatures (School of Fish, Saltspittle murlocs) on the underwater scene.
  - `tools/art_convert.py` additions for the new art.
  - Full notes: Wild Gambit pick screen: the Shuffle button is now the goblin dealer in his carved ring (`Media/Dealer_Shuffle.tga`, 256 px, round, source `docs/art_source/Dealer_Shuffle.png`) with its "Deal a new hand" caption on a small carved wooden plank (`Button_Wood`, like Back / Begin) across its lower edge; the lettering brightens on hover and reads "Dealing..." while the cards move. It sits bottom left, over the board's painted coin pile (the deck the cards fly to and from, `shuffle.dx/dy` = -265, -498), same `WG:Shuffle()`; Back is now the plank's width (128) and sits directly under it, centred on the same line. Pick screen headings: "Pick your card and class." is now "Choose a card" and "Play as" is "Choose your class", centred above the nine class rings (the ring row is centred on the board); both in gold Morpheus lettering with a deep shadow and a thin gold rule and diamond each side (`WG.Ornament`). Back and Begin use the dealer caption's lettering (13 pt gold Morpheus with a shadow; dimmer gold when Begin is disabled): `WG.WoodLettering`. The "Your spell" card on the pick screen enlarges on hover like the pick cards (`WG:PickSpellZoom`: a copy at the pick zoom, 1.7x, grows where it lies, kept inside the window, the original fades under it; the full rules stay in the tooltip beside it). Round 3: Begin also gets a streak of light that sweeps across it every 2.6 s and a few small gold sparkles that kindle round the plank, drift up and fade (both only while it can be pressed; a gold border was tried and dropped as too hard-edged); the spell card 20 px to the right of where Round 2 left it (further in from the felt's left edge); the Back arrow lost its gold ring and socket and is bigger (56 px, 62 on hover). Round 2 of the pick-screen layout: the spell card 12 px further left; Begin is bigger (172 x 32, 18 pt lettering) with a gold glow that breathes while it can be pressed, the dealer button still centred over it (`WG.BEGIN_W`); the Back arrow is now the painted red arrow (`Media/Back_Arrow.tga`, source `docs/art_source/Back_Arrow.png`, from a baked checkerboard: new `arrow` mode in `tools/art_convert.py`); the boxes that hold each player's hand are the new wooden coin tray (`Media/Tray_Coins.tga`, source `docs/art_source/Hand_Tray.png`: the landscape tray turned a quarter turn, the coin-pile ends kept and only the middle stretched into a 128 x 512 texture, new `tray` mode in `art_convert.py`; slice margins 40 / 81; the older oak tray `Tray_Hand.tga` stays in Media and the swap is one line, `Frame.trays` in `Build`). The board's own slots keep the stone `Slot_Board`. New textures need a full game restart. Pick-screen layout swap: the "Your spell" card (and its label, under it) moves to the bottom left, mirroring Begin; the dealer button moves to the bottom right over Begin on Begin's centre line (computed from the panel size: `shuffle.dx/dy`); Back is no longer a wooden button but a red arrow in a gold ring in the board's top left corner (the game's `common-icon-backarrow` atlas where it exists, else the spellbook's page arrow, desaturated and tinted red; glow, press and tooltip); the last card on the table lies up and in a little (`SCATTER[10]`), and the spell close look is kept on the felt on the left as well as the right. The "Your spell" label sits under the card (the lower row of cards overlapped it above) in 14 pt gold Morpheus. The "Your spell" card is a little smaller (0.9) and moved in from the board's carved edge so it lies wholly on the felt, and its close look is kept on the felt too. "Let fate decide" is centred on the board (the die and its words centred as a group, `WG:LayoutFate`, also when the words change). The window's corner icon is bigger (74 px) in the gold elite frame (the boss portrait's gold dragon ring, `UI-HUD-UnitFrame-Target-PortraitOn-Boss-Gold`) over a dark socket that covers the template's small portrait (`WG.AddEmblem`). The dealer talks: each click on his button plays one of three goblin lines (`WG.DEALER_LINES` = file IDs 550816 / 550811 / 550810, GoblinMaleZanyNPCPissed01 / 03 / 04), chosen at random, never the same one twice running, on the Dialog channel, off with the Wild Gambit sound setting. Longer online-match messages stay plain 15 pt gold sentences ("Pick" became "Choose" in them too). The pick-screen cards sit closer together (column step 106 → 96, rows 272/404 → 282/408) to free the top-left corner, and the whole set of cards is centred on the board (shifted 32 px right; was 40 px left of centre to leave room for the spell card). The Wild Gambit logo on the pick and lobby screens is bigger (310 → 370 px wide) and sits higher (62 → 36 px from the top); the hint line under it follows. Glows on hover, dips on press, glows, pulses and rocks while the cards are shuffled and dealt. Card scenes: "School of Fish" (a Critter with no family) showed the meadow because the habitat rules had no fish words; `HABITAT_WORDS` Underwater now also matches fish (whole word, so "Fisherman" stays on land), "school of", jellyfish, starfish, piranha, squid, octopus, frenzy, thresher, manta, whale, dolphin, and the murloc tribes (Saltspittle, Bluegill, Greymist, Coastrunner, Puddlejumper). That also fixes Saltspittle Puddlejumper / Warrior / Oracle (no scene) and Muckdweller (Swamp). Checked against every creature in the saved Almanac and a list of land lookalikes. New `round` mode in `tools/art_convert.py` (round medallion on a flat dark background: outside the ring transparent, squared). New texture: needs a full game restart.
- **Merged with 0.52's shuffle:** the dealer's voice line now plays on every shuffle, including the opening deal when the pick screen opens, and the riffle sounds play during the riffle animation instead of all at once at the start.
- Housekeeping: `docs/TASKS.md` (replaced by `docs/DESIGN.md`) and the unused `Board_DarkPortal.tga` removed.

## 0.53.1

- Wild Gambit: a card in a new hand could still wear the last game's Divine Shield bubble (or another spell's mark): card frames are reused, and now start each game clean.
- Progression page: the Your progress rows sat on top of the section heading (they were placed upwards); Creatures now first, then Gathering, then the hero line. The last card's name ("Legendary Hunter") no longer runs past the edge, and less empty space under the cards.

## 0.53.0

- **Progression page** (Settings, was "Research tiers"; `/aa settings progression` or `tiers`):
  - Creatures: a ladder of the six tiers with their badges joined by a line in the tier colours; for each, the kills needed (and for rares and bosses), what it reveals, the alert it earns, and the Wild Gambit spike bonus on a small card in that tier's frame.
  - Gathering and fishing: the same ladder for the six ranks (gathers needed, what each reveals, the rank alert such as "Expert Miner").
  - Wild Gambit: level base + tier bonus = card spikes, the same level 30 creature drawn at every tier (4 to 12 spikes), frame flourishes, head starts for elites, rares and bosses, and how your hero card climbs.
  - Your progress: how many creatures sit at each tier and nodes at each rank, and your hero card's tier with how many more mastered creatures reach the next.
  - Every number is read from the modules, so the page follows any change to the thresholds.

## 0.52.1

- Dark Portal test done: the board and its art are taken out and Forest glade is the default again (it returns later with new art; the glowing-eyes and no-vs-shield support stays, driven by a board's `eyes` / `crest` fields).

## 0.52.0

- header: the score coin sits inside the nameplate's round end (smaller, font 19) and the spell and portrait move out 6, so the plate starts clear of the portrait frame.
- shuffle: the pick table always opens face down and shuffles in front of you (gathered, riffled twice in two halves, dealt one by one face up); "Shuffling the deck..." and a glow under the deck while it runs; Begin waits for the deal. Refreshes while open don't reshuffle.
- new board: The Dark Portal (Media/Board_DarkPortal.tga, arch foreshortened above the board), the default board for testing (a board picked before is reset once); the dragon's red eyes and the four corner creatures' fel green eyes glow and pulse; no vs shield on this board (the dragon stands between the players). Needs a full restart (new texture).

## 0.51.1

- the turn glow round the nameplate is twice as strong (two glow layers) and reaches twice as far.

## 0.51.0

- Wild Gambit:
  - Opponent in combat: a note over the board (they're in combat, the game waits) with "Tuck it away" (into the bar, docked as set) or "Wait here"; when they're back, the table returns if it was tucked away for them, with a ready-check chime and a line in chat.
  - Shuffle on the pick screen (above the first card): the cards are swept into the deck, riffled and dealt again one by one, turning over as they land (paper and page sounds). You and your companions always come back; the rest are drawn at random (favourites a little likelier). The picked card stays picked if it comes back.
  - Let fate decide is a die between Back and Begin (Interface\Icons\INV_Misc_Dice_01 in a gold ring): it glows on hover, pulses and rocks while fate has the choice, with a dice sound. Fate now picks your class too (the class picker and spell card grey out; a class or card clicked takes the choice back).

## 0.50.0

- player matches (first real 1v1 test), protocol 8 (both players need 0.50.0):
  - The opponent's portrait is never a card any more (it was their first card: their hidden one). Their live portrait when they're in sight (target, focus, group, nameplate), else their race's portrait (race and sex now travel with the setup message). Same on the cards' owner clasp.
  - Whose turn: a warm glow round that player's nameplate (with the arrow). Nameplates taller; the score on a bigger bronze coin over the frames, outlined.
  - A card taking several lunges clearly at each in turn (bigger lunge, a little slower).
  - Pick Pocket: the hint says "click one of your cards on the board" (a click in the hand no longer selects a hand card while choosing a target); the status line is short enough not to be cut off.
  - In combat the game pauses for both players (P|gid|1/0); the practice gambler waits too. The window tucks into a small bar (Settings, Wild Gambit, In combat: dock top / left / right, float, or leave open) and comes back when combat ends. A "-" button on the window tucks it away by hand (floating, movable); click the bar to come back.
  - The "forfeits" at Ready: a game the other screen called off (a card it rejected, or out of step) now says so on both screens and isn't counted. The creature level check against the database is gone (WoW Forever's levels don't always match it; it rejected cards on one screen only). A first move that arrives before this screen has begun is kept and played.
  - Grey (Poor) cards keep their scene in colour.
  - Settings: the practice difficulty, table, board, holiday boards and card back pickers now change the Wild Gambit settings (they were writing to the Gem Match settings).

## 0.49.1

- fix: "AzerothAlmanac has been blocked from an action" (SpellStopCasting / SpellStopTargeting, on Escape and logout). Cause: QoL/WildGambit.lua reassigned the game's StaticPopupDialogs table ("StaticPopupDialogs = StaticPopupDialogs or {}", added in 0.42.2 and 0.44.2), which taints it; the game menu then refuses its own protected calls. Both lines removed; only our keys are added to the table. Traced from the blocked-action log (db.diag).

## 0.49.0

- holiday boards: Hallow's End (Media\Board_HallowsEnd: pumpkins, skull, bat and cat, ember runes) and the Feast of Winter Veil (Board_WinterVeil: yetis, reindeer, holly, frost runes), in the Board picker; with "Holiday boards" on (the default) the board dresses for the season by itself during Hallow's End (18 Oct - 1 Nov) and Winter Veil (16 Dec - 2 Jan), whichever board you picked.

## 0.48.3

- the turn arrow points back along the nameplate at the name whose turn it is (it pointed away).

## 0.48.2

- the hidden card's badge moved left to the frame's edge.

## 0.48.1

- fix: the tutorial errored at the deal (the Tutor's icon face went to SetPortraitTextureFromCreatureDisplayID in the card clasp); icon faces are drawn as textures.

## 0.48.0

- the players' header dressed: a carved nameplate (Media\Header_Nameplate, mirrored for the opponent) from each portrait towards the vs, the name along it over an inlay of the class colour, the score on a bronze coin (Header_ScoreCoin) in its round end, and a gold arrow (Header_TurnGem) at its far end nudging towards the board on that player's turn.

## 0.47.1

- the close look at your hidden card keeps its stealth look (smoke, shimmer, frame tint, hooded badge).

## 0.47.0

- How to play: a guided match against The Gambit Tutor (15 steps on a parchment note over the board's bottom row, a gold glow on what it talks about). Your hand, spikes, your hidden card, your spell; the Tutor plays first (scripted), you capture its card (6 against 1), it takes yours back (7 against 2), you win it back (5 against 3); only the asked-for card and square work until then, and your spell waits. Then "Play on": the rest of the match against an easy Tutor that casts no spell. Not counted in your record ("Tutorial complete!"). Offered once in the lobby (Play the tutorial / Got it, for everyone, old players included), then a How to play button under the record; /aa gambit tutorial. Skip the tutorial any time.

## 0.46.10

- the hidden card loses its violet outline (the cloaked frame, badge, smoke and shimmer stay).

## 0.46.9

- hands size themselves: each card is as big as its row allows with its spikes clear of its neighbours (six in hand about 0.69, five 0.83), never wider, spikes and all, than the plank (0.88 at most); as cards leave, the rest spread out and grow; the flight to the board starts from the card's current size. The hidden card's hooded badge moved down onto the band under the art.

## 0.46.8

- the blocked-action record keeps the latest 30 (it had filled with the old map-pin blocks of 0.17.6 and stopped recording), so a new "blocked from an action" popup can be traced from SavedVariables.

## 0.46.7

- hidden card art: Media\Badge_Hidden (the hooded figure with violet eyes, replacing the eye icon) and Media\FX_Stealth (violet smoke on black) in two layers that rise and fade in turn across the art window; choosing a card on the Prepare screen plays the rogue Stealth sound.

## 0.46.6

- the close look at a hovered card in a match is 35% smaller (1.56x, was 2.4x).

## 0.46.5

- the hidden card is unmistakable: a pulsing violet stealth outline round the whole card, its frame cloaked a dark violet (spikes and number stay bright), and a hooded-eye badge at the bottom left of the art (an eye icon until Media\Badge_Hidden is painted), on top of the shimmer and haze. The haze now always uses the placeholder until FX_Stealth arrives (a missing file would have drawn nothing).

## 0.46.4

- lobby: the Challenge and Find a match icons (and Practice's question mark) zoomed in so their square edges stay inside the round frames.

## 0.46.3

- prepare screen: the Play as row and "...or let fate decide" moved down clear of the lower cards; a hovered pick card grows less (1.7x, was 2.4x); the elite/rare plate dragons no longer show on the painted frames (they read as stray rings on the narrow name panel).

## 0.46.2

- practice difficulty: Easy (misses the best move about half the time, ignores what your hand could do, uses its spell less, and its two strongest cards play a tier lower), Normal (the default, a little gentler than before) and Hard (the old near-perfect play). Set on the Practice tile (Difficulty: X >) or in Settings, Wild Gambit, Practice difficulty. The hidden chosen card now looks stealthed instead of the Shadowmeld icon: the model shimmers half-seen under a drifting haze over the art window (spikes stay readable); uses Media\FX_Stealth when that art arrives, a tinted glow until then.

## 0.46.0

- a three-step flow. 1) Who will you play? (the lobby on the felt): Practice (the creature near you, or the best your Almanac knows; "Someone else" picks again), Challenge a player (name box, My target), Find a match (search clock on the tile); what you played last glows; your practice and player records; a first-time tip (three lines, Got it). 2) Prepare: the opponent already in the seat; the ten cards with "...or let fate decide" under them; Play as with your spell shown as its card (hover: full rules); Back, and Begin / Ready (greyed until a card is picked or fate chosen); against a player the line says waiting / accepted / they're ready. 3) The match; the result offers Play again (same opponent: back to step 2, or a new challenge) and New opponent (step 1). Challengers and match-made players now press Ready when they've chosen (no more sending the card the moment the other side accepts). Portrait "Play Wild Gambit" and accepting a challenge go straight to step 2. Creatures page: the favourite heart moved to the top left of the card box.

## 0.45.4

- flights offer a game, not just Gem Match: Wild Gambit (its logo as the button), Murloc Tac Toe and Gem Match side by side, one recommended each flight (a different one from last time, glowing gold, named in the prompt). In the prompt at the top of the screen and on its own line in the talking-portrait panel.

## 0.45.1

- spell cards carry a short rules line (WL.ABILITIES[..].short); the full rules show in a tooltip beside the close look and on the class picker. The shrink-to-fit now measures with a set width (it measured before layout and didn't shrink).

## 0.45.0

- Freezing Trap rule: the card played onto a trap is frozen solid: nobody's card, takes nothing, can't be taken or targeted, its square out of the game (8 cards count, so 4-4 draws can happen); Reincarnation still saves it. Look: frost over the card (Media\FX_FrozenCard, added as light), ice round the creature's feet (Media\Mark_IceShackles), the model paused and lit cold blue, ice-blue owner tab with no face or gems. The practice gambler hides its trap beside its own cards. PvP protocol 7.

## 0.44.4

- fix: spell effects (frost on a trap, Banish, Execute ...) were drawn on the window itself, under the card frames, so they never showed; they're on their own layer above the cards now. Creatures page tier filter wide enough for "Legendary Hunter".

## 0.44.3

- favourites wear a ruby heart (Media\Badge_Favorite) on the Creatures page button, in the creature list and on the card. Settings: a search box over the page list; every page is built the first time you search, and every heading, option and its tip is indexed; results (option and page) replace the list, and clicking one opens its page scrolled to it with the row flashing gold.

## 0.44.2

- end-of-match sounds: quest complete (win), quest failed (loss), quest accepted (draw), stopped by 2.8 s. Forfeit button (bottom right, practice and against players; confirm first): a loss for you; your opponent sees "X forfeits the match" and the win is theirs.

## 0.44.0

- habitat scenes (Media\Scene_Habitat_Underwater / Shore / Desert / Snow / Swamp / Cave): a card's scene follows where the creature lives before its type: words at the start of a word in its name or family (shark, crab, murloc, naga, makrura -> Underwater; pirate, privateer, crocolisk -> Shore; frost, yeti -> Snow; sand, scorpid, silithid -> Desert; kobold, trogg, tunnel -> Cave; bog, mire, ooze -> Swamp), else its home zone (Tanaris, Silithus, Desolace, Badlands, Thousand Needles desert; Winterspring, Dun Morogh, Alterac snow; Swamp of Sorrows, Dustwallow, Wetlands swamp); else the type scene as before. Companions by species; heroes keep their capital.

## 0.43.3

- an opponent who wanders out of sight keeps its face: its appearance is learnt from the unit while in sight, else from its creature ID (SetCreature), kept on the creature's record, and shown in the seat and owner tabs once the live portrait is gone (a few retries if it isn't known yet).

## 0.43.2

- cards fly from the hand to their square (0.42 s, eased arc, growing from hand size to board size with a little extra mid-flight, then a 0.18 s settle); the place sound, captures, traps and Reincarnation follow the landing; the opponent's hidden card turns over in the air; clicks wait while a card is in the air. A cast spell card glides toward its target as it fades. Spell rules text (and a long name) shrinks to fit the card's panel.

## 0.43.1

- practice opponents: a random creature near you (nameplates, target, mouseover, focus; not dead, not your pet), else one from your Almanac by rank (dungeon boss > named / rare > elite > any); its name and portrait in the seat (the unit's own portrait while in sight, its appearance learnt and kept). Right-click any portrait (target, focus, party, raid, boss, players, friends): "Play Wild Gambit": a creature becomes the next practice opponent (shown in the empty seat on the pick table), a player is challenged.

## 0.43.0

- spell cards: each player's class spell is a sixth card at the end of their hand (Frame_Spell, Gem_Spell tinted by kind, Spell_<Name> painting, name and rules in the panel), face up for both; click it to cast (targeting as before), it fades from the hand once used; hover for a large view; the header spell box is gone. Shaman: Reincarnation replaces Grounding Totem (the next card of yours taken by a capture, trap, Mind Control or Pick Pocket, or removed by Banish / Polymorph / Execute, stays yours; one use; ankh by the portrait while waiting). Effects: FX_* paintings grow, turn and fade over the target (Banish, Execute, Polymorph, Divine Shield, Mind Control, frost on a trap, coins on Pick Pocket, spirits on Reincarnation); Divine Shield's bubble and Barkskin's mark painted. PvP protocol 6.

## 0.42.2

- companion cards: the pet that's out is drawn from the unit itself (model), and its appearance is learnt (a near-invisible on-screen model read back while it loads, or the card's own model) and kept for when it's dismissed and for the other player's screen; its level follows UNIT_LEVEL / UNIT_PET; right-click the pet again: "Discard its Wild Gambit card" (confirm; kills together are lost). Levels: the hero card is rebuilt from your level and Master Hunter count every time the pick table opens; a companion's level and kills update as it levels and fights.

## 0.42.0

- pick table of ten: your hero card first, then your favourites, your companions, then your strongest (no separate hero slot). Favourites: a star on the Creatures page card box (top right); up to 5 (WG.FAV_MAX), a sixth asks which to replace; starred creatures show a gold star on their card and in the Creatures list, are always on the pick table, and are three times as likely (WL.FAV_WEIGHT) to be among the four cards drawn with yours (your own hand only; the practice gambler draws evenly). Kept account-wide (wildGambit.favorites).

## 0.41.4

- add-on policy check (Blizzard UI Add-On Development Policy, 2009: free, visible code, no realm impact, no ads, no donation asks, T-rated, ToS, Blizzard's discretion): all clear. Addon messages paced to the game's per-prefix allowance (10, then about 1 a second): auction sharing 0.3 s -> 1.1 s, Almanac-player hellos 0.35 s -> 1.1 s, Wild Gambit's match whispers 0.3 s -> 1.1 s and at most 20, travel sharing 1 s -> 2 s (two channels each).

## 0.41.1

- hero art in (crest, six capital scenes, nine class medallions, paw badge). 0.41.2 the Skyborne (WoW Forever's new race: Windshaper Horde, High Order Alliance, starting on Zephras Isle): recognised by race name, their spikes lean toward Zephras Isle (its map found by name and remembered) and their scene is Scene_Hero_ZephrasIsle once painted; heroes now travel with their home scene ("hero:CLASS:Home").

## 0.41.0

- hero and companion cards. Hero: your character (name, level, race), Fought, then Hunted / Master Hunter / Epic / Legendary at 10 / 25 / 50 / 100 creatures at Master Hunter or above (WL.HeroTier); shape by class (Warrior, Paladin: front and back; Rogue, Hunter: flanks; casters even), leaning toward the race's capital; only ever the chosen card (its own slot on the pick screen, "You"); your screen shows your character's model, the opponent's their class medallion. Companions (Hunter, Warlock): right-click the pet's portrait > Add to Wild Gambit deck (or /aa gambit pet; /aa gambit pet remove Name), kept per character with its species, level and face; Fought, then by kills with it out (5 / 15 / 50 / 200, WL.PetTier); in your deck like any card (the practice gambler doesn't draw them). PvP protocol 5: heroes travel as class "hero:CLASS:Race", companions "pet:Kind"; both skip the wild-level check but keep the spike rules. Art hooks: HERO_ART (crest, capital scenes, class crests, paw badge).

## 0.40.1

- ranks: Sighted (seen, never gathered), Apprentice 1, Journeyman 5 (everything it can hold), Expert 15 (how likely each is), Artisan 50, Master 200; the creature tiers' colours and badges (Apprentice wears the profession's icon); the blue skills bar like a creature's ("9 / 15 · 6 to Expert", rolling on past Master); toasts "Expert Miner", "Journeyman Herbalist", "Artisan Angler" (chests: the rank alone). Tier counts for creatures and gathering are fixed in code (Bestiary.TIER_KILLS, Gathering.AT); Settings > Research tiers only lists them, and old saved tier settings are dropped (Store migration 4).
- the chosen card is hidden: the opponent's stays face down in their hand (no glow, no hover) until played, turning over as it lands (or at the end if never played); yours carries a stealth mark. The practice gambler hides its strongest card the same way and no longer counts yours when it plans. No protocol change (the chosen card already travels first).

## 0.40.0

- class abilities reworked into removal / protection / swap (see the rules line above). Targets glow by kind (red removal, gold protection, purple swap; Pick Pocket: your card, then theirs). A removed card shrinks and fades (Polymorph: it turns into the sheep and trots off; Execute: your card strikes first); its owner is dealt the reserve closest in spikes (lowered a tier or more if that's closer), face down with the page-turn flip; a sixth hand card closes the gaps up. Removal frees a square, so the board still ends at nine. Each spell plays its class sound (Banish: Dimensional Rift, Polymorph: the sheep, Execute, Divine Shield, Barkskin, Grounding: wind cast, Mind Control: shadow whisper, Pick Pocket: coins, Freezing Trap: trap set; the trap's snap on the catch). PvP protocol 4: three reserves travel as K 6..8 and are checked like the hand; U carries Pick Pocket's second square; a target the other screen's rules don't allow cancels the game. Tested offline: rules per spell, practice with every class, two clients ending on the same board for every pairing (including two removals).

## 0.28.1

- "Find a match" overlapped "My target" on the pick screen: it now sits above Practice (same width), clear of the challenge row.

## 0.28.0

- Find a match: a "Find a match" button on the pick screen (Stop looking to cancel; a running clock). Q|-|best goes to the guild, the group, the Almanac players met this week (whispers, from Peers:Recent) and, only while looking, a hidden realm channel AzAlmGambit (joined and left automatically, kept out of every chat tab, its notices filtered; Settings > Wild Gambit "Find a match across the realm" to turn it off). Two lookers pair up: the name that sorts first sends C|gid|q, the other accepts by itself, both set up with the card and class already chosen. Simulated pairing tested.
- card frames: a gold hairline inside the stroke from Studied; comets (sparks with a trail) running round the edge: one Mastered, two Epic, three Legendary, in the tier colour; the tier glow breathes; Epic gets the shine sweep (violet), Legendary's is faster and gold, and embers rise off Legendary cards; pick-screen cards animate too.
- polish: the turn's portrait glows; the hand that isn't playing dims; a spell's valid targets glow (cards and empty squares); the result panel is slimmer and sits low on the board so the final board shows; dead code removed; class list from the rules module.

## 0.27.0

- class abilities: "Play as" row of the nine class emblems on the pick screen (your class by default, remembered); the round's spell as a button in your header (the opponent's shown too), once per match, not using up the turn: Charge (next card wins ties), Divine Shield (a card can't be taken or touched; gold bubble + icon), Freezing Trap (hidden square; the next enemy card there is frozen and yours; only the trapper sees the mark), Pick Pocket (random hand swap), Polymorph (an enemy card becomes a sheep 1/1/1/1, sheep model), Drain Soul (up to 3 spikes from an enemy card to your neighbouring card's facing side, takes it if stronger), Mind Control (an enemy card of 8 spikes or fewer), Chain Lightning (next card's captures chain on), Shapeshift (a quarter turn, takes what it now beats). Targeting mode with hints; the practice gambler uses its spell when it pays. Rules in WildGambitLogic (WL.ABILITIES, CanTarget, Use, BotAbility; traps / shields / chains in Place); tested offline for every class.
- player against player: pick a card (click to choose) then Practice, or Challenge (name box / My target / "/aa gambit Name"). Prefix AzAlmWG: challenge popup, accept, both send best-five spikes + class + half the dice; budget = the lower best; each builds a hand and sends its five cards; every card checked (spikes = level base + tier bonus, side caps, level against the creature data) and the hand against the budget, else the game is cancelled; the dice decide who starts and Pick Pocket identically on both screens; numbered moves and spells, out of step = cancelled; Leave button; records per opponent. Two simulated clients played full games with every class pairing and ended on the same board.

## 0.26.0

- spikes 50% bigger (18 px), 42 px between slots, 30 px board margin; the window on the Almanac's dark panel (LIST_BG); the header like the player frame: round portrait (yours; the gambler wears one of its deck's creatures) in the follower portrait ring, the round's class emblem round in a class-coloured ring at its bottom right, name and cards owned; the tier name on each card is now the tier's icon (the Creatures page icons; beast upgrade stones for Epic / Legendary) in a tier-coloured ring; more ornament by tier: covenant sanctum borders round the name plate (Kyrian Mastered, Night Fae Epic, Venthyr Legendary) and gryphons at a Legendary's foot; captures play out: the new card lunges at the loser (attack animation), the loser is knocked back and squashed with a shake (flinch animation), flashes and turns colour at the hit, one capture after another; card tooltips (level, tier, spikes per side).

## 0.25.2

- the pick screen showed two blank white circles in the header (no game yet): now your emblem and name, and "An empty seat" with a question mark across the table.

## 0.25.1

- from the first screenshots: board cards were zoomed onto the creature's chest (a model's camera doesn't follow a scale change): models now show the whole creature and are refitted after every move between hand, board and hover; the tier glow was a big coloured block bleeding over the roots: tighter (9 px) and fainter; round gems are now masked round (diamonds stay turned squares); the fireflies were square (bags-glow-white): soft round dots; the turn line overlapped the opponent's score: moved under the board; spikes 12 px (were 10) with a 28 px gap between slots.

## 0.25.0

- prototype (practice only): QoL/WildGambitLogic.lua (card spikes, hands and spike budget, captures, the practice bot; tested offline: totals always match, symmetric shapes stay symmetric, bot beats a sloppier bot ~72%) and QoL/WildGambit.lua (the table). Cards: profession card face by creature type, 3D creature (or type icon), name banner, tier tag, tier frame (stroke -> quest-log frame + filigree -> diamond corners -> metal corners + sparkles -> gold winged dragon + shine sweep), bags-glow in the tier colour, gold arrowhead spikes on the edges, class-coloured gems (round = you, diamond = opponent). Board: the druid talent painting cropped and dimmed, bark-and-moss roots, four herb blossoms, mossy slots, fireflies, forest ambience. Pick screen (your 10 best, or let fate choose); practice opponent from your own collection at 80% of your best-5 budget; hover a hand card to enlarge it; Gambit won / lost / stalemate with a practice record. /aa gambit, minimap menu, Settings > Fun > Wild Gambit. Not yet: class abilities, playing other Almanac players.

## 0.24.2

- /aa atlascheck tests ~400 candidate atlases and texture files (quality card borders, vine / covenant frames, class and forest paintings, herb / nature icons, Darkmoon card icons) and saves AzerothAlmanacDB.atlascheck. Run in game: 127 of 465 atlases, 60 of 64 files (quality borders loottoast/auctionhouse/bags-glow in all colours, all nine talent-background-<class> and UI-Character-Info-<Class>-BG paintings, Profession-background-card-Herbalism/Skinning/Leatherworking/Alchemy, covenant sanctum borders, Boss-Gold-Winged / Rare-Silver dragons, gryphon and wyvern, classicon-* for all nine, talents-arrow-head/line yellow; no vine frames).

## 0.24.1

- Characters list rows roomier: 60 px rows (was 50), portrait kept at 46, 4 px between the name / race-class / money lines (was 2).

## 0.24.0

- **Almanac players and the update quest**

## 0.23.2

- / 0.23.3: player cards kept plain (CARD_PLAIN: no frame, background or stage painting; the models stand on the window), models 5 px higher.

## 0.23.1

- **Gentler mouse-wheel scrolling**

## 0.23.0

- **Creatures page: dragons, Sighted colour, counts, rename**

## 0.22.9

- Bestiary page icon is now Icon_UpgradeStone_Beast_Legendary (falls back to the old creature icon). Creature toasts and fallbacks keep the old icon.

## 0.22.8

- in combat the aggro glow drew a big red box round the player frame (a 2 px rectangle on the 232x100 frame, much bigger than its 198x71 picture). On portrait frames (player, party) the glow is now the game's own status glow (UI-HUD-UnitFrame-Player-PortraitOn-Status, or the frame atlas + "-Status") laid over the frame's picture and tinted by threat level; other frames (raid) keep the rectangle.

## 0.22.7

- the border too. The slot is part of the player frame's single texture (UI-HUD-UnitFrame-Player-PortraitOn, 198x71); from the /aa art layout snapshot the health bar sits at x 68..192, y 26.5..45.5 in it. Cut in three (right end with the frame edge, a stretched middle, the right end mirrored for the left since the real left end meets the portrait ring), scaled to the bar's height, drawn under the bar like the game does. Cut numbers in SLOT (HealAssist.lua) if it needs nudging.

## 0.22.6

- **Healer Assist: the player frame's health bar**

## 0.22.5

- polish: bigger window portrait (74 px murloc face) in the classic elite target frame's gold dragon (UI-TargetingFrame-Elite, cut and mirrored to wrap the window's outside); player cards and board in the quest page's map-box look (dark list background, QuestLog-frame border, filigree); QuestLog-frame-devider dividers in the side panel; "VS" in the game's big Friz font (Morpheus made "vs" read "V8").

## 0.22.4

- live test got stuck: the game started on the accepting side but the challenger never saw the accept. Cause: Forever surnames ("Zipporah Olaris", typed "Zipporah-Olaris"): the Almanac squashed spaces and added a realm, so the sender name never matched the opponent. Names are now sent exactly as given and compared loosely (case / spaces / hyphens ignored, own realm dropped, a bare first name matches the same first name with a surname). A new challenge to / from the same player, or once the other side is quiet, replaces the stuck game; `/aa mtt leave` ends one with no record. Simulated with surname names in both sender formats.

## 0.22.3

- `/aa version` prints the loaded version.

## 0.22.2

- the game writes an offline Name-Realm as "Name Realm" in its "No player named" message, so offline players weren't caught and the challenge sat "waiting" (blocking new ones). Now matched without spaces / hyphens; a new challenge also replaces one still waiting. Realm part capitalised. (The "PingZipporah" challenge came from 0.22.0 still being loaded: no /reload after the update.)

## 0.22.1

- first live test, the challenge got no answer (and "the game blocked UNKNOWN() while meeting townsfolk"). Added `/aa mtt ping Name` (asks the other Almanac to answer with its version and whether it takes challenges), `/aa mtt debug` (prints every message sent / received), and a chat warning when the game refuses to send (SendAddonMessage result code). Townsfolk: CheckInteractDistance no longer called in combat (restricted there).

## 0.22.0

- **Murloc Tac Toe**

## 0.21.4

- **Talent Planner: unspent counter and native node look**

## 0.21.3

- most quests had no map: they were read from the quest log (taken before the Almanac, or never seen at the giver), so they have no giver / ender position (only 22 of the records do). The map now falls back to: people the quest names whom you've met (QuestDB starters / enders, their recorded positions, pinned as "!" / "?"), then the zone named by its quest log heading (`rec.cat`, matched to your discovered zones by name), then where you killed its targets.

## 0.21.2

- **Quest map at the top of the quest page**

## 0.21.1

- **Quest page layout like the quest log**

## 0.21.0

- **Talent Planner**

## 0.20.5

- **/aa whatis saves its output**

## 0.20.4

- **Item tooltip card on the Items page**

## 0.20.3

- **Gear tab: class emblem for other characters**

## 0.20.2

- **Taller window**

## 0.20.1

- **Almanac and Journal icon**

## 0.20.0

- **Quest log look on more lists**

## 0.19.9

- polish from a side-by-side with the quest log: headings were blank (the heading box frame drew over the row's text; now box, then words on a layer above); everything scaled down (quest titles GameFontNormal, headings GameFontHighlightMedium, rows 24 px, no spacer rows before headings: `W.List{ spacers = false }`); icons on the log's round button `UI-QuestPoi-QuestNumber` (captured) with "?" when ready to turn in (C_QuestLog.IsComplete), "..." in progress, the log's yellow tick `QuestLog-icon-checkmark-yellow` for done, "!" offered, red cross abandoned.

## 0.19.8

- **Quests list in the quest log's look**

## 0.19.7

- **Recipe-list row highlights**

## 0.19.6

- **Page order, Townsfolk renamed People**

## 0.19.5

- **Skinning by what you skinned**

## 0.19.4

- **Townsfolk icon**

## 0.19.3

- **Places icon**

## 0.19.2

- **Mastered icon**

## 0.19.1

- **Chest icon, second pick**

## 0.19.0

- **Characters tab shows your portrait**

## 0.18.9

- **Quests icon**

## 0.18.8

- **Bestiary icon**

## 0.18.7

- **Dungeons icon**

## 0.18.6

- **Items icon**

## 0.18.5

- **Gathering icon**

## 0.18.4

- **Best vendor reward at quest turn-in**

## 0.18.3

- **Dark panel background**

## 0.18.2

- the page still came up empty: Build stopped at the tab strip because `W.Detail` never exposed its scroll frame (`detail.scroll` was nil). Now `holder.scroll` is set.

## 0.18.1

- error on first open ("attempt to index upvalue 'invScroll'"): the search box fired a change while the page was still being built, so Refresh ran before the tabs and inventory scroll existed. Refresh now waits for Build to finish, and the search only redraws when its text really changes.

## 0.18.0

- **My Characters merged into Characters**

## 0.17.9

- Battered Chest showed Ice Cold Milk (its most common drop). Chests and objects that give more than one kind of item now always use the chest icon (page portrait, list row, Show on map pin, world map / minimap pins); one-item objects (Farm Chicken Egg) still show their item.

## 0.17.8

- **Chest icon**

## 0.17.5

- **World map pins not showing**

## 0.17.4

- **My Characters profession bars**

## 0.17.3

- **Dressing room on Ctrl-click**

## 0.17.2

- in game the button was not visible; at a fixed 225° it sat under the Almanac's button (moved to ~235°). Now first placed 55° clockwise of wherever the Almanac button is, drawn one level above it, `/aa nodes button` resets it, and a failure to build it prints in chat.

## 0.17.1

- **Gathering toggle on the minimap**

## 0.17.0

- **Spell ranks**

## 0.16.1

- **Bug check and polish**

## 0.16.0

- **Gathering nodes on the maps**

## 0.15.0

- **Toast tiers**

## 0.14.0

- **Overview: the adventurer's journal**
- **Gathering and fishing**

## 0.13.0

- **NPCs and flight paths**

## 0.11.0

- **Townsfolk on the world map**

## 0.10.1

- **My Characters look across the Almanac**

## 0.10.0

- **Quality-of-life helpers and the settings window**

## 0.9.0

- **Dungeons and raids**

## 0.7.0

- **Trainers: spells and recipes**

## 0.6.0

- **Zones and exploration**

## 0.5.0

- **Quests**

## 0.4.0

- **Items**
- **Merchants**

## 0.3.0

- **Hidden database (build tools)**

## 0.2.1

- **Bestiary – creatures**
- plurals ("1 kill", "once", "twice"), debuff merged into its ability line, critter icon (wolf, grey).

## 0.1.1

- **Foundation**
- fixed: tainting `StaticPopupDialogs` (caused the "blocked" popup), missing icon files (candidate lists), continents recorded as zones (skipped + cleaned up), class-colored names on parchment, "also found by", scrollbars only when needed. Blocked-action recorder added (`/aa stats`).
