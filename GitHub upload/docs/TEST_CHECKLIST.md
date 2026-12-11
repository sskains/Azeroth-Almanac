# In-game test checklist

Everything built but not yet confirmed in game, grouped by area. Tick a box once it works. If it doesn't, open a GitHub issue labelled `bug` and note the issue number next to the item.

Before testing: install the latest build, note the version (AddOns list), and copy any red Lua error text exactly.

Suggested order: Wild Gambit first (it changes the most), then the Almanac pages, then the quality-of-life helpers.

## 1.5.3 (/reload)

- [ ] **Map & Quest Log book:** open the map, click a quest in the log: the Almanac's book sits right of Back, not over the title. Hover: tooltip. Click: the map closes and the Almanac opens on that quest. Pick another quest: the book stays. In combat, a click opens the Almanac and leaves the map open. Check the book isn't hidden behind the parchment or clipped at the pane's edge.
- [ ] **Talent data update:** on a Druid with a saved Balance build, log in: one chat line says the build moved, and another names it if it lost points (Moonfury, or Improved Starfire ranks over 2). In the planner, Balance shows Starlight Wrath, Moon and Stars, Dreamstate and Improved Starfire (2); the points that were on Improved Wrath and Improved Moonfire are still there. Other classes' saved builds: no message, nothing changed. Compare a few tooltips (e.g. Rogue Dual Wield Specialization, Priest Shadow Weaving) with the game's own talent frame.
- [ ] **Ore levels:** hover a Truesilver Deposit (and Thorium veins, if you can find them) with a miner: the tooltip's Mining line and the Gathering page show 230 (Small Thorium 245, Rich Thorium 275). With a skill below that, the game's own "Requires Mining (N)" should say the same number.
- [ ] **Quests page scroll:** open a long quest (rewards at the bottom), scroll down, then kill quest mobs, loot a quest item, or track/untrack a quest: the right pane stays where it is. Click a different quest: it starts at the top.
- [ ] **Talent Planner, default build:** Planner > Builds > hover a saved build > Use as default. Close and open the Talents window, then the Planner tab: it's on that build, "(default)" in the footer and the menu. Again after /reload and after logging in. Load another build, switch to Primary and back: still that one. Make an unsaved plan, close and open: still there. Another character: no default until it picks its own. Stop using as default and Delete both end it.
- [ ] Healer Assist, in a group with a hunter or warlock whose pet has no party pet frame: the pet's line under the owner's icons starts with a green paw print; hovering it shows the pet's tooltip. The paw goes when the pet is dismissed or dies, and when the group leaves.

## 1.5.2 (**full game restart**: the new files QoL/BagPins.lua, QoL/HealerTarget.lua and QoL/QuestLogCounts.lua)

- [ ] **Quest Targeter badge alignment:** with several quests tracked (one-line and two-line titles, turn-ins, a quest with two target badges side by side): each badge is level with the game's own quest icon on that row and the same small gap from it; a turn-in badge's "?" looks like the game's own "?" beside it (same ring, colours and glyph, a little smaller), and so does the small "?" in a face badge's corner; hovering the game's icon doesn't leave a glow on ours; a badge with a face (turn-in NPC or quest mob) has the face in the middle of its circle, not up or to one side (try a few different creatures); nothing overlaps the game's icons; collapse and expand the tracker, scroll it, change the UI scale: the badges follow (after combat if it changed during one).
- [ ] **Quest Targeter, no blocked popup:** near quest mobs that other players are fighting, click the target button several times, both before a fight and during one: no "blocked from an action" popup; out of combat a mob someone else is fighting is dropped ("Skipped ..."), in combat the target stays with the "someone else's ... mid-fight" note.
- [ ] **Wings & Whispers card:** take a flight: under the name, a gold bar fills as you fly with the time left in it (the bar fades away smoothly on its right side, and the fill fades with it as it gets there), counting down (and "landing" at the end); the title and words sit below it, not under it; the lines of the words and the Fun Fact have a little more space and nothing overlaps or gets cut off at the bottom (the games row still fits). Land: the landing card shows, and walking (or turning with the keys) closes it; standing still, it slides away on its own as before. Hovering the bar still shows the route.
- [ ] **XP to level label:** the "... XP to level ..." text on the experience bar is fully visible left of the gryphon statue (both the main and a second bar, if you show one), and still hides while the game's own XP text shows.
- [ ] **Bag pins (full game restart: new file QoL/BagPins.lua):** in the combined backpack and in separate bags, Alt+click an item: a chat line says it's pinned and a small pin shows in the slot's corner (say if the pin art is missing or ugly); Alt+click doesn't also pick the item up or use it; hover: the tooltip says it's pinned. Pin two or three items in different bags, press the game's Cleanup (the broom): everything sorts, then within a second or two the pinned items hop back to their slots; nothing ends up on the cursor or lost. Use up a pinned stack: the pin stays on the empty slot, and a new stack of it goes back there after the next Cleanup. Alt+click to unpin; Settings > Bags and bank > Bag pins > Unpin everything. Works in and out of combat (moving items isn't blocked); no "blocked from an action" popup.
- [ ] **Tank's target with no roles set:** in a party where nobody has the tank role, in a dungeon: once the fight starts, the mob the warrior/paladin/druid holding aggro targets gets the mark / purple glow, and it stays on their target after the fight; giving someone the tank role switches to them. A mage who pulls aggro is followed only while they hold it. Then `/reload` or log out and tell Claude: the saved data has `tankWhy` lines from the dungeon, which say which lookup works there.
- [ ] **Tank's target in a dungeon:** with a tank-role player, enemy nameplates on: inside a dungeon the tank's target gets the mark / purple glow, it follows them as they switch, and targeting the same mob lights the brighter purple glow and the Target frame halo. If it doesn't, type `/aa tank why` in the dungeon with the tank on a mob and send the chat lines (they say whether the tank was found, what the game tells about their target, and whether its nameplate was found). Out in the world it still works as before. No Lua errors.

- [ ] **Tank's target, Red glow:** Settings > Group Settings > Tank's target > Look > Red glow; in a group with a tank: a red halo round the tank's target's health bar, breathing slowly, easy to pick out in a pack of mobs but not blinding; it moves with the tank's target; it doesn't hide the health bar or the name; next to Threat Monitor's edge on the same mob it still reads. Say if it should be bigger, redder or calmer.
- [ ] **Healer Assist layout:** on a healer, Settings > Healer Assist > Spell buttons lists your spells with their icons; Up / Down moves one and the buttons on the party frames (and in the window) follow after the change, out of combat; the page stays where you'd scrolled; untick one: its button goes and it's never the flashing pick; Reset order. Space between icons widens and narrows the gaps; Move the icons sideways / up or down shifts the icons beside the portraits (below and right modes) without touching the window; Window size scales the window and its icons together, the icons staying lined up with the rows and health bars; dragging the window still works. In a raid (icons inside the raid frames) nothing looks shrunk after using the window.
- [ ] **Quest counts beside zone names (full game restart: new file QoL/QuestLogCounts.lua):** open the game's quest log (L): each zone heading reads like "Duskwood (9)", the number matching the quests listed under it, in gold right after the name and clear of the collapse button; collapse a zone: the count stays; scroll, search the log, accept and abandon a quest: the counts keep up and none sits on a quest's own line. The Almanac's Quests page: "(n)" in gold after each zone you have quests in, the grey total still on the right. Settings > Quests > Quest counts beside zone names off: both go.
- [ ] **Characters > Auctions total:** post a few auctions, open Characters > Auctions: the heading shows the total of the prices listed and the amount after the 5% cut (check it against the rows), on each character that has auctions.
- [ ] **Alt+Right-click to sell, lowest price:** at the auction house, Alt+Right-click a stack of something with several listings (cloth, herbs): the price ends on the lowest listed per item (rounded down to the silver), even when the chat line first says "last scan"; the chat line names where the price came from. Try a piece of gear (not stackable) that's listed by others: it's priced at the lowest buyout listed, not the game's own suggestion. A second stack of what you just posted matches your own listing.
- [ ] **People, the lists' search in the top bar:** open a vendor with a long list (a blacksmithing supplier): "Search what they teach and sell" sits in the top bar right of the page's Search, over the person's page; scroll the list to the bottom: it's still there; type "boots": the list narrows at once; it's hidden for a flight path and for someone with nothing to teach or sell; opening another person clears it. It doesn't overlap the "N of M" count on the right.
- [ ] **People, search by what they sell:** on People, search "crusader" (or any item a vendor you've visited sells): the vendors and trainers who have it are listed; click one: their For sale / Training lists open already filtered to it, with the search in the top-bar box; search someone's name instead: their lists open whole. Typing stays quick with many people.
- [ ] **Tank's target, purple and lock-on:** Look > Soft glow: a purple glow round the tank's target's health bar with no hard edge; Glow strength Strong is brighter; a character that had the old blue now shows purple. In a group with a tank, target the mob they're on: its nameplate gets a bigger, brighter pulsing purple glow (no frame) and your Target frame a purple halo (not covering the portrait, level, or the frame's buttons); target something else, or the tank switches: both go within a quarter of a second in combat; step back until the nameplate disappears: the Target frame halo stays while you're on it. Each switch does what it says.
- [ ] **Characters > Auctions after posting:** at the Auction House, post an item (from the Sell tab, and by Alt+Right-click), then open the Almanac's Characters > Auctions: the new auction is there within a few seconds, with the total updated; cancel one on the Auctions tab and it goes; open the Auctions tab and the list matches it; close the Auction House and the list stays. No Lua errors.
- [ ] **Other healers' targets** (**full game restart**: the new file QoL/HealerTarget.lua): in a party with another healer (Asia), with the party frames and with raid-style frames: when she selects a member, a dim badge (healer cross, her name in class colour) sits on the top edge of that member's frame, not covering their name or health; when she casts a heal, the badge brightens and a green glow pulses round the frame until the heal lands, then it goes back to dim; a heal she casts by mouseover or a click on a frame (without targeting) still lights the right frame; a heal on you lights your own frame; she targets an enemy: no badge; in combat it follows her switches within a moment. A priest/druid/paladin/shaman in the damage role isn't counted. The switches in Settings > Healer Assist > Other healers' targets each do what they say; Preview shows the look for 10 seconds. Badges sit beside Healer Assist's icons and aggro glow without hiding them. No Lua errors, no frame-rate drop in a raid.
- [ ] **Wild Gambit wins and cards:** right-click a friendly NPC (a guard, an innkeeper) > Play Wild Gambit and win: "you've earned X's card" and the card toast. Win against a hostile creature you've never killed: a chat line says it's an enemy whose card comes with the first kill, and how many wins are waiting; kill one, and the card arrives with those wins counted. Open Wild Gambit with no one about: the opponent offered is a creature whose card you already hold.
- [ ] **Your Deck, New:** open Your Deck once (nothing new the first time), earn a card (a kill or a win), open it again: a green "New" heading under the stats with that card, also in its type section; star or sort while looking and it stays; close and reopen: gone. A card that went up a tier shows there too.

- [ ] **Late creature names are quiet:** after a dungeon, leave and play elsewhere: no alerts for that dungeon's creatures turn up later. On the way out (within the hour) its new creatures can still be announced. The Journal page shows them on the day of the run, not the day the name arrived, and a boss isn't listed twice.
- [ ] **Crafting profit badges:** open a profession window: each recipe's badge reads like "+2.6s ea" (green for a profit, red for a loss) with no "/d" figure; a recipe that makes two or more at once (Rough Sharpening Stone, Copper Shells, Smelting) shows the profit for one item; the name still fits beside the badge. Top profits: "ea" on each row, the tooltip's "Profit ... each" and "About ... a day" make sense together.

## 1.5.1 (**full game restart**: the new files QoL/TankTarget.lua and UI/SearchAll.lua)

- [ ] **`/aa xp`:** with another Almanac player (party, guild or friend): `/aa xp Theirname` prints "Asked ... how far they are through their level..." and then their level, percent and experience to go (or the popup on their side, if their sharing is set to ask); targeting them and typing `/aa xp` does the same; `/aa xp` with nothing targeted gives the usage line; a level-60 target says they're already at the highest level; a name nobody's seen says it isn't a known Almanac player; asking twice in a row says to wait; `/aa help` lists it. No Lua errors.
- [ ] **Talent Planner, new trees:** open the Planner for a Paladin, a Rogue and a Druid: the trees match the game's own Talents window (the same talents in the same places, rank counts, arrows), every talent's tooltip has text (none blank), and a talentsforever.com link for each copied from the site loads the same build. A character that had saved builds before this update: at login one line says they were moved onto the new trees, naming any that lost points; load each one and check its points sit on the talents you'd chosen; a followed build's level-up hint names a talent that's in the tree; Stage in game still adds the points. No Lua errors.
- [ ] **Tank's target:** in a party with a player in the tank role (or a raid main tank), with enemy nameplates on: the mob the tank targets has the tank shield and arrow above its plate, out of combat and in it; when the tank switches mid-fight the mark moves within a moment (a quarter of a second); it never sits on a friendly NPC, and goes when the tank has no target, dies or disconnects; with two tanks, both targets are marked. In a dungeon too. Settings > Group Settings > Tank's target: Outline shows a coloured edge round the health bar outside Threat Monitor's edge (both visible on the same mob), Both shows the two, the colour changes it; Also when I'm the tank marks your own target while you have the tank role; switching it off clears every mark. No frame-rate drop in a big pull, no Lua errors.
- [ ] **People, search a person's lists:** open a vendor with a long list (a leatherworking supplier, a general goods vendor) and a trainer: the search box sits above Training / For sale with "Search what they teach and sell" in it; typing narrows both lists at once and keeps the box focused (you can keep typing), the headings read "N of M", the page doesn't jump back to the top, clearing it (the x, or deleting the text) brings everything back; nothing matching says so under the heading; someone with nothing to teach or sell has no box; opening another person (from the list or a link) starts with the box empty. Item tooltips and shift-click links still work on the filtered items.
- [ ] **Search everything:** on any page, type two or more letters in its search box ("wolf", "copper", a person's name): the page still filters itself, and after a moment a panel opens under the box with "Elsewhere in the Almanac: N", groups by page (icon, name, count, most matches first) and the closest names under the first four. Clicking a name opens it on its page (a creature on Creatures, an item on Items, a person on People, an area on Places, a recipe on Recipes, a class spell on its trainer's People page); clicking a heading opens that page with the same search in its box. "Look in the Journal" and "Look in your characters' bags and bank" open those pages searched. The page you're on is never in the panel. It doesn't cover the page's own list in a way that blocks it; it closes on Escape, Enter, clicking elsewhere, switching pages and closing the window; typing stays smooth with a large Almanac. Item icons fill in once the game has them.

## 1.5.0 (**full game restart**: the new file QoL/ItemTips.lua. The Winter Veil textures from 1.4.0 are new too)

- [ ] **Your Deck page** (open it from the Creatures page's Wild Gambit logo or the card on the table): a stats strip at the top (card count, power, a coloured square and number for each tier, the strongest card on the right), then Your hand with the cards you've starred in the first slots and a dashed "+ Star a card" slot for each empty one, then sections by creature type (biggest first) each with a banner and its card count; nothing overlaps (cards sit above the hand shelf and the banners), the text fits the strip at a narrow and a wide window, scrolling is smooth and the scrollbar reaches the last section; clicking a card in a section stars it (it moves up into the hand), clicking one in the hand unstars it (back into its section); with five starred, the sixth says the cap; typing in Search, picking a tier or ticking Starred only drops the stats, hand and banners and shows a plain grid of the matches (clear it and they return); a brand-new character (starter cards only) still looks right; no Lua errors.

- [ ] **Quest Targeter skips tagged mobs** (`/reload`): with a quest mob grey (tagged) by another player close to you and a free one further off: the target button/keybind picks the free one, never the tagged one; if it does land on one that's tapped or fighting another player, the target is cleared with "Skipped <name>: someone else is fighting it." (not spammed) and the next press picks another; a mob that's fighting you (or your group) stays targeted; works from the keybind and from the tracker buttons, in and out of combat; no Lua errors or "blocked" messages.

- [ ] **Gambit result banner text:** win/lose/draw a PvP game: the banner shows "5 - 4  vs <name>" and "1 won, 0 lost, 0 drawn" on two lines inside the plaque, not touching the frame; a long name (e.g. a 20-letter one) is cut with "..."; the practice banner shows "Practice"; the tutorial and cancelled banners are unchanged.

- [ ] **Creatures page, Wild Gambit button:** the whole painted Wild Gambit logo (about 56 px, no box) sits at the left end of the bar above the creature list, the bar being taller for it and the list starting just below; in the list view the red back arrow and the crumb follow it, with Cards and List on the right, all centred in the bar; hover shows "Your Wild Gambit deck"; click opens the Wild Gambit window on your deck, **right after a fresh login, before Wild Gambit has been opened once** (that was the case that did nothing), and also with the window already open or closed; the crumb text next to it still fits and is cut rather than overlapping.

- [ ] **Welcome guide, "Already built in"** (`/aa welcome`, then `/reload`): eight pages (dots and "n / 8"); page 3 shows twelve features in two columns with icons and one line each, hovering a row tints it, nothing cut off or overlapping at the guide's size; clicking one closes the guide and opens that Settings page (Navigation arrow and Quest Targeter: Quest Targeter; bags: Bags and bank; Auction prices; Crafting; Item tooltips; Disenchanting; Talent Planner; Flights; Gathering; Spell Ranks; Group tools: Group Settings); `/aa features` opens the guide on page 3. Page 7 (Helpers) has two more boxes, the flight-times and auction-sales sharing ones; page 8 (In a group) shows the keyword invite and the two join-invite boxes (friends, guild) as they're set in Settings, and ticking/unticking them changes the Settings page too. Page 8 text still fits above the Done row (a Healer class has one more row: check a Priest or Paladin). Settings > General > Slash commands lists /aa features.

- [ ] **Item tooltips, level and Journal** (full game restart: new file): hover a green-or-better weapon or armour piece: an "Item level" line appears once only (not twice if the game shows its own); hover a bag, a potion, a quest item: no Item level line; hover an item you've looted: "Journal  looted from <creature>" (or bought/crafted/received); link an uncommon item you've never had in chat and hover it: "Journal  not in your journal yet" in grey; white/grey items you haven't had: no Journal line; Auction/Vendor/Disenchant/bag-count lines still all show; Settings > Economy > Item tooltips: each box turns its line off at once; no Lua errors on hover in the bank, the auction house, the merchant window, and on chat links.

- [ ] **The deck wears the Winter Veil card back:** with `/aa season winterveil`, open the Wild
      Gambit table and look at the deck painted on the top left corner of the felt. It should be
      the teal stag card, not the Almanac compass. Three things to watch, because the Winter Veil
      card is a cut-out laid over a card that is part of the painting:
      - no rim of the old red card showing round any edge, especially the lower right;
      - the shadow it casts on the felt still looks like the card's own shadow;
      - point at it: it should still light up, lift and settle, and the sweep of light across it
        should follow the card's shape and not run off its edge.
      Then `/aa season off` - out of season it must be the compass again.
- [ ] **Murloc Tac Toe's champion tooltip:** hover the arrows beside the champion. The tooltip
      should appear to the right of the window, clear of the two champion cards.
- [ ] **Snow on the elite gold dragon** (full game restart: new texture
      `Media/Season_Emblem_Snow.tga`): with `/aa season winterveil`, look at the corner emblem of
      Wild Gambit, Murloc Tac Toe and Gem Match. The snow should sit **on the dragon** - along its
      neck, over its head, on the top edge of its wing, with icicles under the jaw and off the
      wing - and not float beside or above it. What to look for if it is out: snow overhanging the
      wing on the right, or a gap of bare gold along the back. It is cut to the ring's own box, so
      being out at all would mean the box is wrong rather than the picture; say which way and by
      roughly how much. Then `/aa season off` - it must come off cleanly and leave the dragon as
      it was.
- [ ] **Wild Gambit's Winter Veil board:** with `/aa season winterveil`, the three things that
      were wrong before: every one of the nine cards should sit on bare stone with none of the
      yeti's horns, the stags' antlers or the carved rings under it; the painted frame should stop
      clear of both hand columns, neither covering nor cropping them; and the bottom edge of the
      board should be the painting's own edge, not a cut. The medallions are meant to look tucked
      behind the stone slab - say if that reads as wrong rather than deliberate.

- [ ] **`/aa season winterveil`:** everything that dresses for Winter Veil changes at once, with
  the three windows open - Wild Gambit's board, card back (deal a hand; one already face down
  keeps the back it was dealt) and table; Murloc Tac Toe's board, garland, presents, snow motes
  and the two new champions; Gem Match's board once it is painted. Then `/aa season hallowsend`:
  everything changes over cleanly with nothing of the winter one left behind. `/aa season plain`:
  all three go back to their ordinary dress. `/aa season off`: the calendar again (nothing, in
  October). `/aa season` on its own says which is in force. A `/reload` clears it.

- [ ] **Gem Match's Winter Veil board:** with `/aa season winterveil`, every gem sits squarely in
  a painted ice socket - look along the outside rows and columns especially, where a grid that was
  slightly out would show first. The lantern in the lower right sits behind the gems rather than
  blocking any. The board's outer frame is cropped a little at the texture's edge (the painting
  had to be enlarged to meet the grid); say if that reads badly.

- [ ] **Not yet painted:** `GemMatch_Board_WinterVeil`, `CardBack_WinterVeil` and
  `Window_WinterVeil` are wired up but have no art yet. Until they do, picking "Feast of Winter
  Veil" under Settings > Wild Gambit > Card back or Table shows nothing - expected, not a bug.
  Check the two pickers list the new entry and that choosing another one still works.
- [ ] **Wild Gambit, the holiday dresses the whole table:** with art in and the holiday on (or the
  date faked), the board, the card back and the table all change together, and turning "Holiday
  boards" off puts all three back to what you picked. Turning it on again changes all three.

- [ ] **Murloc Tac Toe, the Winter Veil champions:** `/aa mtt season winterveil`, then open the
  window and the champion picker. The Tiny Snowman and the Winter Reindeer are both offered and
  both show a model rather than a blank face or a fallback icon. **Watch the two sizes**: the
  reindeer's model is drawn small (scale 0.3) and the snowman's is a half-scale variant, so either
  may sit too low, too high or too small in a cell or on the champion card - say which and roughly
  how far out. Place a piece as each: the reindeer grunts, the snowman gives an icy snap.
  Win and lose as the reindeer (its bellow, then its death). The snowman has no win or lose sound
  yet, so silence there is expected, not a fault.
- [ ] **Murloc Tac Toe, the Winter Veil table:** with `/aa mtt season winterveil` the board is the
  frozen one, the garland runs between the two players' panels, the pile of presents stands beside
  the table and the drifting motes are white snow rather than green fireflies. Then
  `/aa mtt season hallowsend`: it changes over cleanly to pumpkins and embers with nothing of the
  winter one left behind. `/aa mtt season` off: the plain mossy board, the plain divider, no pile.
  - The garland sits on the side panel's three rules without crowding the text above or below it;
    it is drawn 206 x 38, the same band as the Hallow's End divider, but it is a chunkier ornament,
    so say if it reads too heavy.
  - The pile stands in the snow at the foot of the panel with its drift complete, not cut off.
  - **The board's left and right edges**: the holly and fir there run off the edge of the painting
    and show a flat cut edge. Say how badly it reads against the panel - the prompt is fixed and a
    re-roll is cheap, but it may not be worth one.
  - The nine ice panes are dark enough that a champion standing on one still reads clearly, and
    the lantern's glow in the lower left doesn't wash out the pane above it.
- [ ] **Murloc Tac Toe, out of season:** with the season switch off and no holiday on, no seasonal
  champion is offered, and an opponent playing one is still drawn properly on your screen.

## 1.3.0 (**full game restart**: the new texture `Media/Deck_Card.tga`. The rest is `/reload`)

- [ ] **Wild Gambit, the hint's ornament:** start a deal. "Shuffling the deck..." is in the large
  heading font with the gold rule and diamond clear of the lettering at both ends - nothing
  crossing the words. Check the longer online messages too ("Waiting for ... to answer...") and
  "Who will you play?", which switch between the heading and the small plain font.

- [ ] **Wild Gambit, choosing a card:** click a card on the pick screen. Gold sparkles rise off it
  and twinkle out over about a second, **in front of the close look that comes up under the
  mouse** (they are drawn over everything; if they are hidden behind the enlarged card, say so),
  and the card keeps its lift and pulsing glow. They should be sized to the enlarged card rather
  than looking like a few small specks on it. Clicking another card bursts over that one instead;
  clicking the same card again deselects it with no burst. Let fate decide, which picks for you,
  should not set any card sparkling.

- [ ] **Wild Gambit, the deck (needs the full restart):** on the pick table and in the lobby -
  - at rest a streak of light sweeps over the deck every few seconds, **inside the card's own
    edges**, with no light falling on the felt around it and no rectangle showing. If the sweep
    spills outside the card, say so: the mask didn't take on this client.
  - pointing at it: the card lifts and grows slightly, and **the painted card underneath stays
    covered** - look for a second card's edge, a dark line or a double shadow peeking out at the
    bottom, which is the thing most likely to go wrong.
  - holding the mouse down dips it, releasing lifts it again, and it opens the collection.
  - moving away: it settles back exactly onto the painting with no seam or ghost edge.
  - the gold outline still breathes at rest and brightens under the mouse, and nothing is left
    lit over the board once a match starts.

- [ ] **Wild Gambit, Execute (warrior):** with cards of yours on the board, cast Execute. Every
  enemy card with fewer spikes than your biggest can be clicked, wherever it stands; one the same
  size or bigger is refused ("Not there: ..."), and the hint names your biggest card's spikes.
  Your biggest card lunges at the victim from across the board and the card falls - the lunge is
  aimed at the right square, not off at an angle - and its owner is dealt a new card. With nothing
  of yours on the board the spell card is dim and can't be cast.

- [ ] **Wild Gambit, Mind Control (priest):** an enemy card of exactly 10 spikes can be taken, one
  of 11 or more can't, and the spell card and its tooltip say 10.

- [ ] **Wild Gambit, a capture:** when a card changes hands a white burst flashes over it (bigger
  for a capture by 3 or more). It reads as white, with no red left in it, it doesn't hide the card
  turning colour, and - cast Execute straight afterwards - **Execute's own effect is still red**:
  the effects share one pool of textures, so a white one leaking into the next is the thing to
  watch for. Same for Banish, Polymorph and the rest.

- [ ] **Wild Gambit, Blackfathom Deeps:** the Rising Tide event floods the board in one wave
  instead of three columns of bubbles; the water covers the board's width without spilling outside
  it, and the cards still float up and slide down as before.

- [ ] **Wild Gambit, the three new sounds** (the point of the pass - listen with game sounds on,
  then again with Wild Gambit's sound setting off, when nothing should play):
  - choosing a card on the pick screen is a short whoosh, not the rogue's Stealth hiss;
  - a capture is the forge's bright chime, not Entangling Roots' rustle (a capture by three or
    more still plays Thorns, unchanged);
  - "Let fate decide" is a dice roll, the same one every time rather than one of three.
  **If you hear the old sound instead, the client hasn't got the new file** - each new sound falls
  back to the one it replaced rather than going silent. Say which ones fell back and I'll find
  files this client has.

- [ ] **Wild Gambit against a 1.2.0 copy** (protocol 13): the match starts normally, and in it
  Execute only reaches a card next to a bigger card of yours and Mind Control stops at 8 spikes -
  the older copy's rules, since both screens must agree. Nothing is cancelled mid-match.

## 1.2.0 (full game restart: new fonts and Data/TalentText; dev/AzerothAlmanac_Pseudo is separate)

- [ ] **A non-English client** (the point of the release). On a German or French client: gathering
  tooltips name the skill and your own rank, the Gathering page fills in, node sparkles still find
  herbs and veins, quest targeting counts objectives ("%s getötet: %d/%d"), class trainers are
  recognised, zone exploration totals are found, and Heal Assist builds its spell list. Nothing
  shows raw English where the client would use its own words.

- [ ] **Pseudo-localization** (developers): copy `dev/AzerothAlmanac_Pseudo` into AddOns and enable
  it. Every translatable string comes out accented and a third longer; walk the pages looking for
  text that did not change (untranslated) and for anything that overflows its box.

- [ ] **Fonts in other alphabets:** on a Russian, Korean or Chinese client the window titles and
  card names are readable - they fall back to the game's own fonts, since Morpheus and Friz Quadrata
  have no Cyrillic or CJK letters.

- [ ] **Secret strings:** play Murloc Tac Toe against someone who logs out mid-game, and use the
  one-key auction poster, without "attempt to index local 'text' (a secret string value)" appearing.

- [ ] **Talent Planner:** open the Planner tab on each class. The trees match talentsforever.com
  (Warrior Fury and Protection, Shaman Elemental, Mage Fire and Arcane, Priest Shadow, Warlock
  Affliction and Druid Feral changed most); saved builds from before either still load or say
  plainly that they cannot.

- [ ] **The version other players see:** `/aa` prints 1.2.0, and another Almanac player's tooltip
  shows the same (it was hardcoded and reported the previous number).

## 1.1.0 (full game restart: new files Libs/LibStub, Libs/LibRangeCheck-3.0, QoL/NameplateDistance.lua)

- [ ] **Distance on nameplates:** Settings > Group Settings > Distance on nameplates, on. A number
  appears under enemy plates and counts down as you walk towards one, up as you back away, and
  settles rather than drifting when you stand still. It does not jump about wildly, and it is gone
  when the plate goes. Try each of the three choices (everything / enemies only / my target), and
  turn "count smoothly" off to see the raw steps. In a camp of several mobs there is no stutter.
  If no number appears at all, `/aa debug` then `/aa rangeprobe` and check what GetRange gives.

- [ ] **Gathering tooltip:** hover a herb you can gather: "Herbalism 1" on the left, "you 52" on the
  right, coloured by difficulty, then the rank row with its badge and "N gathers", then "N more to
  <rank>". Hover one you cannot gather yet (red), one of a profession you have not learnt, a fishing
  pool and a chest - the chest and pool have no skill line and should still show the rank row. Hover
  a node you have only sighted: no rank row. Settings > Gathering > Tooltips set to "nothing" and to
  "my skill only" each do what they say. The lines do not flicker or double up while hovering.

- [ ] **The Journey:** the time frame drop-down offers only Today, Yesterday and Week. A quiet week
  plays in well under a minute; a busy one is longer but never runs away. Scrubbing and 1x/2x/4x/8x
  still work, and the same day watched under Today and under Week takes about the same time.

- [ ] **The welcome guide** (`/aa welcome`): leather behind the pages, readable lettering on all
  seven, the watermarks faint enough not to fight the text (logo, tier badge, Wild Gambit logo, your
  current zone's painting, your class crest), nothing overlapping the tick boxes on pages 5-7.

- [ ] **Wild Gambit:** start a match from the table - nothing is left lit in the board's top left
  corner, and the deck's outline is back when you return to the table.

## 1.0.0 (full game restart: new files QoL/WildGambitDeck.lua, UI/UnitMenu.lua and new textures Deck_Glow, Result_Glow, Badge_Ribbon, Board_DarkPortal, WW_Wing)

- [ ] **Wild Gambit, the deck button:** at the pick table and in the lobby the painted deck breathes a gold outline on its own, brightens under the mouse, and the outline follows the card's edge with no seam and nothing lit inside the card's face. The whole card is clickable and nothing beside it is. Starting a match, the outline goes with the table: nothing is left lit in the board's top left corner, and it comes back when you return to the table.

- [ ] **Wild Gambit, Your deck:** clicking the deck opens the collection over the table. Only one Back arrow; no player nameplates, Begin button, shuffle lettering or stray card glow showing through; the panel's top clears the window's portrait and dragon, and its left margin matches its right. Cards are five to a row, scroll smoothly, and the inset border is the quest log's. Search, each sort, each tier and "starred only" all filter. Back returns to the table with the header, Begin and the deck's outline all restored. Closing the whole window with the collection open and reopening it is clean.

- [ ] **Wild Gambit, starring from the collection:** clicking a card stars it (heart on the card, the count rises); a sixth is refused with the message naming the cap; unstarring works; starred cards sort first; the stars match the Creatures page both ways. With "starred only" and nothing to show, the screen says so rather than going blank.

- [ ] **Wild Gambit, dead stars:** opening the collection with a favourite you no longer hold a card for prints "unstarred <names> - you no longer hold that card" once and frees the slot; opening it again says nothing.

- [ ] **Wild Gambit, the empty seat:** before an opponent is chosen the other portrait shows a wisp turning slowly on a dark plate, with no square icon edges and nothing of the world behind it. Choosing an opponent replaces it with their face; going back to the lobby brings the wisp back.

- [ ] **Wild Gambit, result banners:** win, lose and draw each show their banner with the light behind it fading out into the scene rather than stopping at a visible edge, and no magenta anywhere. Check a stalemate too.

- [ ] **Holiday dress follows the calendar:** before 18 October the Murloc Tac Toe board and the Wild Gambit boards are the ordinary ones and the seasonal champions are not offered; `/aa mtt season` turns them on all year and says so; during Hallow's End itself the dress comes on by itself. (Asia: check your board is the plain one.)

- [ ] **Ask how far to their next level:** right-click another Almanac player's portrait: the XP entry sits above Murloc Tac Toe and Play Wild Gambit with its icon; they get the prompt, "Allow once" answers, "Always allow" answers without asking again; the reply prints the exact amount and percentage. Someone not running the Almanac has no entry.

- [ ] **Tab counts:** the "new" numbers sit on their red ribbon, legible on every tab, at every window size.

- [ ] **Places:** a zone with no sub-places offers no fold arrow; one with them opens onto its cards.

- [ ] **Back arrows:** the table's and the collection's red arrows are the smaller size, and the table's stays that size after hovering it (it used to settle larger).

- [ ] Recipes, one card per profession (`/reload`): there is no "Blacksmith" or "Miner" card; those recipes are under "Blacksmithing" and "Mining" with their pictures and the counts added together; a profession trainer's recipes (their title may name the worker) land with the same profession's; your skill bar and the profession's page still match.

- [ ] **People page, their card:** open someone you've beaten at Wild Gambit: their card (model, spikes, tier frame) where the logo was, "Their card: <tier>" and "Yours: won N games" to its right, under the Wild Gambit logo (not stretched; hover brightens it, click opens Wild Gambit); hover grows it, drag turns the model. Open someone you haven't beaten (Bena Winterhoof): the same kind of card faded, "Not earned yet" and the note beside it; the win bar below as before. Switching between people updates the card.

- [ ] **Quests page, chain and faces:** open a quest that's part of a chain (e.g. The Hunter's Way's follow-up from Melor Stonehoof): a Quest Chain section with "Step N of M", the quests in order with status icons (done tick, in-log, available) and levels, this one in gold; not-yet-found quests greyed with their real names ("(not found yet)"); a branching quest has a -/+ that folds its branches; hovering a row lists your characters' statuses; clicking a found quest opens it. A quest with no chain: no section, no Your Characters. Quest Givers: Melor Stonehoof's / Cairne Bloodhoof's slot shows their face (may take a moment the first time; certain after talking to them once); Places: Mulgore and the other zones have their paintings (full game restart for the new art).

- [ ] **NPC titles on nameplates:** with friendly nameplates on, in a city: vendors and trainers show a white "<Title>" just under their nameplate (Naal Mistrunner: <Cooking Supplier>), centred and not covering the bar; guards and other NPCs without a title show nothing; players, pets and hostile mobs nothing; walking away and back, the title comes back with the plate; turning the setting off removes them at once; no errors or "blocked" messages in combat near friendly NPCs.

- [ ] **Wild Gambit, Banish capped:** as a Warlock (or picking Banish) in practice: the spell card reads "Remove an enemy card of 10 spikes or fewer"; only enemy cards with 10 spikes or fewer in total glow red as targets, a bigger one can't be clicked; banishing one still deals its owner a new card. Against a player on an older Almanac the game still starts (Banish takes any card there).

- [ ] **Druid mana in forms:** on a druid, bear form: a thin blue mana bar under the rage bar, its whole width in a dark slot with a thin grey edge like the rage bar's (also when not full), the same look as the caster mana bar, with "100%" and the number like the others; it drains when you cast in caster form and refills; back to caster form: it goes (the mana is the main bar again); travel and aquatic form: none; change form in and out of combat several times: no "the game blocked ..." lines and no Lua errors (the first version caused both); `/aa manacheck` in bear form ends with "Almanac druid mana bar: shown; number ok, percent ok, range ok, value ok" (send it if anything says failed or the bar is empty); the setting off (out of combat): it stops showing in bear form. Cat form once learned (level 20): same under the energy bar.

- [ ] **`/aa manacheck` (druid):** run it in caster form, bear form and cat form; send the chat lines (a screenshot is fine). Look for: "mana read in this form" numbers (not "hidden") in bear and cat; any named bar like PlayerFrameAlternateManaBar or AlternatePowerBar; the bar lines.

- [ ] **Gathering tooltips, your skill:** hover an herb and an ore vein: "Requires Herbalism (N)  (you: X)" with X your skill (one you can gather, e.g. Silverleaf: "Herbalism  (needs 1, you: X)"), coloured (red when too low, grey when far above); a node needing nothing extra still has its normal tooltip; on a character without Mining, an ore vein says "(you: not learned)"; a locked chest on a rogue shows the Lockpicking skill, on others nothing extra; the tooltip is wide enough for the longer line; hovering again doesn't add it twice; keep the mouse on a node for 10 seconds: the "(you: X)" stays (no flicking back to the game's plain line, Shannon's report). On the world map / minimap gathering pins the skill line also has "(you: X)".

- [ ] **Beast Lore on the creature card (hunter):** target a beast, cast Beast Lore; open Creatures and that beast's card: a Beast Lore section under General with the same lines the tooltip shows (diet, tameable, etc.; "Label: value" lines as rows) and "From <name>'s Beast Lore, <date>"; none of the usual tooltip lines (name, level, Skinnable, quest lines). `/aa lore` prints the lines read. If the section is missing or wrong, send me the `/aa lore` output and a screenshot of the beast's tooltip.

- [ ] **Healer Assist, no pet out:** on a hunter or warlock with the pet dismissed (solo, out of combat and in combat), the Healer Assist box doesn't appear; summon the pet: its row or icons come back (once it's hurt, as before); dismiss it again: they go; Call Pet still works from the game's own bar.

- [ ] **Quests page, shift-click to chat:** open the chat box (Enter), shift-click a quest: its yellow [Quest name] link goes into the message and works when clicked by others; a quest not in your log links too; with the chat box closed, shift-click still toggles the tracker.
- [ ] **Quests page, in your quest log:** the tick box on each quest matches the game's tracker; ticking adds it to the objective tracker, unticking removes it; shift-click on a quest row does the same (and doesn't open it); at the tracker's limit a chat line says it's full. Select a quest: Abandon beside Share brings up the game's "Abandon quest?" (with items if it gave you any); accepting removes it and the list drops it within a moment. Accept a quest, finish an objective, turn one in: the list updates without reopening the page. Quests not in your log show no tick box.

- [ ] **Healer Assist aggro on the pet:** with a pet tanking (or taking hits), no red rectangle round the pet frame; a skull badge with the count shows beside its icons instead; the player and party portraits still get their red glow; raid-style party frames still get the outline.

- [ ] **Auction tooltip, sells a day:** after one full scan, hovering any item with an auction price shows "Sells a day: needs a few more scans"; after scans over an hour or more apart (up to 6 hours between two), a number like "~3 (2h watched)" or "under 1"; crafted items show it once (no second "Sells about" line); the SavedVariables file doesn't balloon after several scans.

- [ ] **Wings & Whispers ring:** no dark rectangle inside the ring and no square edges of the creature past the round window, also at Panel opacity 40% (only the text box fades); the medallion shows just the number.

- [ ] **Wings & Whispers, the quiet touches (full game restart: new texture WW_Feather):** on take-off two feathers drift down past the ring (gryphon whitish, wind rider tan, hippogryph lilac; none for a bat), they look like feathers at that size; a small glint circles the gold ring every ~10 s; the gold hairline under the name bar fills over the flight (tooltip: from, to, time left; dragging from it still moves the panel); on landing the creature waves or bows, then the quip slides away; Settings: Panel size changes the open panel at once, Panel opacity makes the text box fainter.

- [ ] **Wings & Whispers, closing and the count:** no down arrow; clicking the panel after the words are done, or right-clicking it, leaves it open; the "x" slides it away.

- [ ] **Wings & Whispers, card and menu:** the Fun Fact appears on its own bordered card once the main words are typed; a destination in a line ("... to Menethil Harbor") is gold and never shows stray "|c" codes while typing; the "..." on the name bar opens the menu: "Don't show these again" turns it off (and says how to turn it back on), the chirps tick toggles, Reset panel position, Settings opens the Wings & Whispers page; no checkbox at the bottom; the ring (bigger) and the plate look balanced.

- [ ] **Wings & Whispers panel (full game restart: new textures WW_PortraitRing, WW_PortraitBack, WW_Badge):** `/aa wings` or take a flight. The creature shows inside the gold ring with no square corners poking out (check gryphon, wind rider, hippogryph, bat, and a rare if you can: framing and zoom); the ride number in the little medallion (tooltip "Ride #n together"); the plate slides out to the right, then the words type with soft chirps; clicking shows them all, the arrow bobs, clicking again slides it away; right-click closes; dragging still moves it (and doesn't count as a click). The creature sways, tilts on "?", exclaims on "!". Talon "Two-Ales" McGrath: tipsy sway and bubbles. Landing quip: slides away by itself. Settings: "Soft chirps as the words type out" off silences the chirps.

- [ ] **Journey, flights and slow walks:** Zaphenat's Today (Stormwind to Menethil Harbor): the flight shows as a dotted arc on the Eastern Kingdoms map with the gryphon under the head from take-off to landing (no solid line through Elwynn, Burning Steppes, Searing Gorge, Dun Morogh); then the Wetlands walk keeps the glowing tail behind the head the whole way. Take a new flight across zones and check the next day's Journey the same way.

- [ ] **Journey trail, no discovery effects:** while playing, the glow right behind the head is clearly brighter and whiter, fading to the old faint tail; passing discoveries (quests, subzones, items, levels) shows no ring, bloom, icon or chime; a newly discovered zone still shows its name.

- [ ] **Journey time lapse (Characters > Journey, Play; Week is best):** the head glides smoothly with the line growing behind it, no hopping; long rests and log-outs pass quickly with "zzz" over the head; zone changes crossfade (no black blink); a flight between zones shows the continent with a bowed dotted arc and a gryphon under the head, dust where it lands, then the landing zone; small puffs behind a walk; the head squashes and bounces on hearth / landing; the map turns blue around midnight and warm at dawn/dusk; the end: gold sparkles and the summary pops in. Settings: effects off removes puffs, tint, zzz; light mode thins them. Watch the frame rate on a busy Month at 8x.

- [ ] **Upgrade arrows, armor type:** on a hunter (or rogue / druid) a cloth piece with better stats shows no green or gold arrow; a better leather piece does; cloaks still compare. On a level 40+ hunter in mail, leather pieces show nothing; on a priest / mage, cloth works as before.

- [ ] **Wild Gambit dealer:** on the prep screen, click the goblin: deals a new hand. Click the "Deal a new hand" plank under him (including its ends past the ring): deals too. Hovering the plank lights the goblin and shows the tooltip.

- [ ] **Gem Match icon (full game restart: new texture Media/Icon_GemMatch.tga):** the pouch's gem side shows (not a green box) in the Gem Match title bar and corner emblem, the flight "Wings & Whispers" prompt, the minimap button's menu and Settings > Fun > Gem Match.

- [ ] **Quest Targeter, unmet droppers (full game restart: new file Data/QuestMobs.lua):** Isha Awak (Heart of Isha Awak) and A New Ore Sample (Unrefined Ore Sample: Gravelsnout Surveyors / Diggers) get target buttons before you've met them; near them the count and targeting work. The Creatures page still doesn't list them until met.

- [ ] **Quest Targeter, named owners:** Betrayal from Within (or any "<Name>'s Skull/Head" quest) with the mob not met yet: the objective gets a target button; near Nak it counts and targets him; once met and looted, it still works (his record takes over).

- [ ] **Author:** the game's AddOns list (character screen > AddOns, hover Azeroth Almanac) shows the author as Olaris (needs a full game restart: the .toc is read at start-up).

- [ ] **Restless Thanes (full game restart: new textures FX_ThaneGhost, FX_HauntMist):** a practice game, `/aa debug`, then `/aa wgdungeon thanes`: the Hall of Thanes card shows "Restless Thanes" and its text, goes to the board's corner, a ghost rises and a pale mist lies over the board. Place a card beside an enemy card whose touching side is higher: a ghost appears by that enemy card (facing yours), it strikes, your card changes colour, the chat says the spirits took it back. A tie: nothing. Your card's own captures that turn stay yours. After both players have played two cards: "The Thanes rest again.", the mist and the corner card fade, and no more counters. Hogger avoids squares where he'd be struck back. The ghost: the whole bust shows (horns and beard wisps not cut off), it faces the card it takes (mirrored when that card is to its left), size beside the card looks right; the mist: faint, no hard edges, the board still easy to read. Dungeons page: Hall of Thanes' tooltip says Restless Thanes and "Lasts for each player's next 2 cards."

- [ ] **Window focus:** open the Almanac, then your bags and the character window over it: clicking a bag or the character window brings it in front; clicking the Almanac brings it back in front. Same with Settings, Wild Gambit, Gem Match and Murloc Tac Toe. Healer Assist's icons (beside the party frames, and on its own panel) stay visible over their frames but go under the Auction House, bags and other windows; aggro glow and skull too. The Almanac still covers the action bars and the minimap; its drop-downs, tooltips and the card zoom still show on top.

- [ ] People cards (`/reload`): the People tab opens on a "Show all" banner and sections of small cards (Class trainers, Profession trainers, Other trainers, Services, Vendors, Other), two to a row, only for kinds you have met someone of; class trainers show the class crest and the class colour, the others the game's icon (some painted); the count and a green +N are right; a card opens a flat list of just those people with a back arrow and the card's name over it, and the arrow returns to the cards; Cards / List switch; typing in the search opens the full list; Flight paths and Quest givers have cards; opening a merchant or quest giver from another page shows their card's list with them picked; a person's page on the right still works (portrait, Show on map, Set waypoint); Show all lists everyone grouped as before; the section headings are small grey capitals with a grey - (like the Creatures and Items pages, not gold boxes), fold, and stay pinned while scrolling; the list of people (Show all, a card's list) has the same plain style.
- [ ] Places: zone pictures and battlegrounds (full game restart: 58 new `Zone_*.tga`): every zone you have found shows its painting on its card (name readable over the darker left side, no black border or dark smudge at the edges, no stray bright squares in the sky), all looking like one set (the same softness, no card much more cartoon-like than the others); a zone with no picture (a new one) shows the default card; Stonetalon Mountains has its picture (burnt vale, tents in the pines, goblin machinery); the continents, the "Uncharted Lands" card (the group for zones on no continent, such as Zephras Isle: its aerial painting, a sky-blue rail down its zones, "1 zone") and the Dungeons card have theirs; zones whose game name differs slightly from ours still find their picture ("The Barrens", "Un'Goro Crater", "Shen'dralas": check the cards of any you have); the battlegrounds (Warsong Gulch, Arathi Basin, Alterac Valley, the Battle for the Darkspear Islands) appear under a "Battlegrounds" card at the end of the list, not under a continent, with a blue and a red flag and "Battleground · <type>" on each card; folding the Battlegrounds card hides them; the page still scrolls smoothly with the extra cards.
## 0.70.0 (full game restart: new files UI/Welcome.lua, UI/NavArrow.lua, Data/CreatureVoices.lua)

- [ ] **Arrow on the game's markers:** Focus a quest whose creatures you've never seen (e.g. a new Forever quest): the arrow points at its area on the map and says "<quest>: around here" once you're in it. Complete it: the arrow turns to the turn-in marker (named when you've met them, else "Turn in") and says Arrived beside the NPC. A quest whose mobs you've killed still points at your nearest kill spot first.
- [ ] **`/aa navprobe`:** Focus a quest in progress whose area shows on the map, `/aa navprobe`, screenshot the chat; then a complete quest (turn-in shown on the map), again. Send both.
- [ ] **Bug hunt, Healer Assist:** Settings > Healer Assist > Danger level 50: a member under 50% throbs red (it was always 30). After a fight with "game hides debuffs", the missing-buff and cure icons are right again within a second of combat ending. Someone with aggro leaves the group: their glow and skull go.
- [ ] **Bug hunt, Wild Gambit:** win against a creature until its card is earned: a chat line "you've earned ...'s card". /reload mid-game and resume: the moves land quietly (no burst of sounds and voices). Win, /reload straight away before the end screen: the win counts once (Settings or the record shows +1).
- [ ] **Bug hunt, Journey:** pick one character in the Journey: their line is gold. Die and wait at the spirit healer a minute, run back: the Journey shows one ghost point there, then the run.
- [ ] **Bug hunt, vendor:** with many greys, open a vendor and close it after one or two sell: the chat line names only what sold.
- [ ] **Bug hunt, Quest Targeter:** counts still update as before (quest mobs appear within a moment out of combat; in combat as before); with `/qt` off nothing changes on nameplates.
- [ ] **Bug hunt, everything else:** the follow button's glow still pulses while following; the Dungeons page's portal still glows on the dungeon you're in; Townsfolk pins appear when you open the map; Wild Gambit's "Looking..." clock still ticks.
- [ ] **Bag to auction from any tab:** open the Auction House (it opens on Buy), Alt+Right-click a bag item: it switches to Sell and the item goes in, priced; same from the Auctions tab. Plain right-click on Buy behaves as before; Alt+Right-click with the Auction House closed does nothing.
- [ ] **Bag to auction, no more "Internal auction error":** post ten or so items in a row with Alt+Right-click and Enter (some cheap ones under 1 silver, some that others list): no "Internal auction error"; every price shows whole silver and matches the lowest listed (nothing for less than 1 silver); pressing Enter twice quickly posts once. If the error still comes: `/aa ahpost` straight after and send the "last refused" line.
- [ ] **Welcome guide, new character:** make a new character (or delete the Almanac's record of one): about 4 s after login the guide opens on page 1. Back / Next / Skip work, the dots and "n / 7" follow, Done closes it; it doesn't come back on /reload or the next login. Nothing overlaps the border or runs off the bottom (page 4 is the fullest).
- [ ] **Welcome guide, existing character:** log in on a character the Almanac already knew: no guide. `/aa welcome` and Settings > General > "Show the welcome guide" open it on page 1.
- [ ] **Welcome guide pages:** 2 lists the ten pages with their icons in the tab order; 3 shows the six tier badges with kills under them; 7 shows Healer Assist only on a priest, paladin, druid or shaman. Hovering a tick row shows Settings' own explanation.
- [ ] **Welcome guide ticks:** a box ticked in the guide is ticked in Settings and works (e.g. Sell grey items at a merchant). On a brand-new install (no AzerothAlmanac saved variables) the helper boxes start unticked; the minimap button, alerts, card toasts, creature tooltip line and quest givers' tooltips stay on. Opened in combat: it says it opens after combat, and does.
- [ ] **Settings > Progression:** the Creatures ladder says "No card" for Sighted and "Earns its Wild Gambit card" at Fought; the level 30 row has five cards from Fought; "Your companion" line; new "People and Wild Gambit" ladder (1, 3, 5, 10, 20 wins) with Friendly / Neutral / Enemies / Head starts lines. Nothing overlaps.
- [ ] **Navigation arrow (full restart: new file):** Focus a quest (right-click it in the tracker > Focus): the gold pointer at the top centre turns toward the nearest place you've killed its creature (or a creature dropping its item), name, yards and time under it; it turns smoothly as you turn and glows when you face it. Complete the quest: it points at the turn-in NPC. Set a waypoint (People > Set waypoint, or on the world map): the pin wins; walk there: "Arrived" (no sound), the pin disappears from the map (check no "Interface action failed" message). A quest you've seen nothing of: "…: not found yet." and no arrow. Standing where you fought its creature before: "<creature>: around here" in gold, no arrow, not "Arrived". In a dungeon: "No position here". Shift-drag moves it (stays after /reload); right-click menu works; Settings > Quest Targeter: off hides it, size changes it.
- [ ] **Quest Targeter `/qt why`:** with a quest mob far off showing a nameplate but not counted, type `/qt why` and screenshot the chat: it shows its name, ID, and whether it counts as someone else's.
- [ ] **Quest Targeter first sight:** a quest mob far off with its small nameplate showing is counted within about a second, without targeting it.
- [ ] **Quest Targeter off camera:** look at a quest mob (counted), turn so it's beside or behind you: still counted; kill it: the number drops; walk away about 60 yards or wait a minute without seeing it again: it drops.
- [ ] **Quest Targeter without a click:** out of combat, walk toward quest mobs without touching the sword: their nameplates appear, the sword's number counts them as they come into range, and one click marks them all. `/dump GetCVar("nameplateShowAll")` and `GetCVar("nameplateShowEnemies")` = 1 while the buttons are on; `/qt` off puts both back as they were.
- [ ] **Quest Targeter pack:** pull the camera onto a pack of 5+ quest mobs: the count jumps to the full number at once, no stutter.
- [ ] **Quest Targeter range:** with the quest buttons on, `/dump GetCVar("nameplateMaxDistance")`: it reads 45 (Forever's limit); enemy nameplates and the sword's nearby count reach that far on camera, and a mob you turned away from stays counted for a minute; the sword targets a quest mob ~35 yards away out of combat. `/qt` off: back to your old value. Logging in while in combat: it changes once combat ends.
- [ ] **Wild Gambit card voices (full restart: new data file):** play a game: each card played (yours and the opponent's) speaks: a human, dwarf, orc ... NPC says a greeting, a beast or elemental roars; never more than about 3 s; a quick second card cuts the first short; your hero card is silent; the right volume next to the place sound (SFX channel). Settings > Wild Gambit > "Card voices" off: silent; game sounds off: silent. `/aa gambit voice` with a creature targeted, `/aa gambit voice 68` (Stormwind City Guard), `/aa gambit voice Timber Wolf`. Judge the quality: Shannon may revert.
- [ ] **Dungeons tooltip:** hover a dungeon card on the Dungeons page: under the entries, the Wild Gambit icon and the event's name, what it does, how long it lasts (at once / next card / rest of the match) and when it can be drawn. A dungeon with no event (if any) shows no Wild Gambit part.

## 0.69.0 test build (/reload; the zone pictures, cobwebs and name plates are new textures: full game restart)

- [ ] Places zone pictures (full game restart): Ashenvale, Azshara, Darkshore, Felwood, Moonglade, Teldrassil, Burning Steppes, Dun Morogh, Duskwood, Ironforge, Orgrimmar, Searing Gorge, Stranglethorn Vale, The Barrens and Thunder Bluff show their paintings on their cards (the name readable over the darker left side, no dark smudge at the card's edges), matching the look of Elwynn Forest, Stormwind City and Westfall; a zone with no picture yet still shows the default card; the game's names match ("The Barrens", "Orgrimmar").
- [ ] **Bag to auction, several stacks:** (full game restart: four new Journey textures.) Alt+Right-click a stack of something others list: it goes in at their lowest price, not under it. Post it, then a second stack: the same price.
- [ ] **Card toast spot:** a new card's toast sits about 100 px right of where it was, fully on screen.
- [ ] **Maps follow you:** Quests > a quest in your current zone: walk and turn; the arrow on its map moves and turns with you. Places > your zone: the same. Walk into another zone: the arrow hides on the old map. No stutter.
- [ ] **Wild Gambit after combat:** in a game, pull a mob: the table tucks away; kill it: the bar says "Paused: back in 3... 2... 1", then the table comes back. Pull again during the countdown: stays paused. Tuck it away yourself (the "-" button, now visible top right beside X) before a fight: it stays tucked away after. The bar shows the Wild Gambit icon.
- [ ] **Windows in front:** with the Almanac open, open Wild Gambit (and Gem Match, Murloc Tac Toe): it opens in front; click the Almanac: it comes in front.
- [ ] **Find a match:** press it: "Stop looking"; press again: stops (chat: stopped looking). While a found player is being asked ("Found X, asking them to play..."): still "Stop looking", and it stops without "looking again" later. No "No player named 'Zipporah ...'" lines for your own characters.
- [ ] **Journey controls:** Journal / Characters > Journey: opens on Today, not playing, the whole day drawn, Play glowing. Play: plays (Pause icon); Pause; close and reopen: back where you paused (that zone). Slower / Faster: the speed text pops bigger and reads 1x .. 8x. The time frame drop-down: Today / Week / Month / All. Icons readable (gold on, grey off).
- [ ] **Journey, second pass:** (full game restart: two more textures, Journey_Larger / Journey_Smaller.) Top right of the pane: whose journey (your name) and the time frame (Today); the title doesn't run under them. Time frame lists Today, Yesterday, Week, Month, All; Yesterday shows only yesterday. Whose journey: tick boxes for each character in class colours, Everyone ticks all (menu stays open while ticking); tick two: both lines and the legend; reopen: just you again. Playback buttons centred under the map; Larger / Smaller picture at the bottom right swaps when enlarged. Westfall into Duskwood: one line across the border, no purple swirls; a hearth or portal still shows its mark.
- [ ] **Characters crests:** the Characters list shows each character's painted class crest in its class-coloured ring (as on the Journal's First to find), yours too, with the faction banner; nothing cut off or square at the corners.
- [ ] **Dungeon name plates:** (full game restart: the name sheet changed.) Dungeons page cards and header: names in capitals, gold fading darker at the foot, worn and chipped, inside the plate's corners; two lines for long names. Raids (Molten Core, Onyxia's Lair, Blackwing Lair, Zul'Gurub, both Ahn'Qiraj, Naxxramas) and Upper Blackrock Spire in deep orange. Readable at card size.
- [ ] **Characters Story tab:** three medallions (level number in gold ring, class crest in class colour with race and class under it, faction banner with "joined ..." under it); four chips under them (slain, quests done, zones, dungeons) with paintings; cards of what they found first ("263 found first"), no heading; click one: the Journal for that character and kind. No Realm, Last played, Last seen in, Levels.
- [ ] **Character plate crest:** Characters, pick anyone (yourself too): the big round portrait at the top shows their class crest, as in the list, ring in class colour, faction banner bottom right.
- [ ] **Creatures text size:** scroll the Creatures cards up and down: Beast, Critter, Humanoid ... always the same large size; the mastery cards' names the same small size.
- [ ] **Back arrow:** Creatures: Show all, or the List button: "Creatures › All creatures" with the red back arrow, which returns to the cards. Items and Recipes List buttons: "Items › All items", "Recipes › All recipes". On the Creatures cards, no spyglass, paw or dragon floating in the gaps between sections after switching from the list.
- [ ] **Cards each session:** switch Creatures, Items and Recipes to List, /reload: each opens on Cards again.
- [ ] **Heal Assist:** no "secret number value" error at HealAssist.lua:1449 with Heal Assist on (player frame icons still sit right).
- [ ] **Cobwebs (full restart: new textures):** Dungeons page and Wild Gambit dungeon cards: 1 to 3 webs per card, in different corners of the doorway (top ones tucked under the arch), each a different size and slight turn, under the stone; different cards differ; the same card looks the same each time it opens. No webs left halfway down the sides (the old baked-in ones).
- [ ] **Name plates fit:** every dungeon / raid name stays inside its plate, clear of the corner ornaments (long names on two lines: Shadowfang Keep, Razorfen Downs, Upper Blackrock Spire ...).
- [ ] **Items "On my characters":** each character's card shows its class crest (no square rim showing).
- [ ] **People, a trainer you've learned from** (e.g. Therum Deepforge): open their training window once, then on People the list includes what you've learned, grey with a green tick on the icon's corner; the legend shows the tick by "grey learned".
- [ ] **People, Wild Gambit first:** any person: the Wild Gambit logo heads the page, with Their card, the wins bar and the note under it, then Training / merchant / quests. A person with nothing else recorded still says "Nothing more recorded".
- [ ] **Gem Match byline:** "Azeroth Almanac" in the window's bottom-left corner (as on Wild Gambit and Murloc Tac Toe), not under the title; readable, not hidden behind the board's frame.
- [ ] **Journey 12-hour times:** the label over the map while it plays and a dot's tooltip read like "Oct 10 9:05 PM" (12:xx AM after midnight, 12:xx PM at noon).
- [ ] **Page order:** the window's tab strip and the minimap button's menu both read Journal, Characters, Places, Dungeons, Quests, People, Creatures, Items, Gathering, Recipes; each tab opens its own page; the window still opens on the page you last had.
- [ ] **Gambit Tutor's face:** start the tutorial: the Tutor's portrait (header and the clasp on its cards) is a wisp's face, not the die or a blank / question mark.
- [ ] **Clean-up (0.69.0):** `/aa maptest`, `/aa seeddungeons`, `/aa wgdebug` answer as unknown commands; no errors at login; the Dungeons page shows only dungeons you really found (any seeded test dungeons gone); `/aa art` still works with debug on.
- [ ] **Herbs never treasure:** Gathering: Earthroot is under Herbalism (Kind: Herb), not Treasure; Treasure holds only chests and lockboxes. Its page's "Where" row shows the painted Places picture (also a creature's "Where" on Creatures).
- [ ] **Recipes professions:** no blank card at the top: Cooking's card (cooking painting) includes Charred Wolf Meat, Herb Baked Egg, Basic Campfire; no "Junior Skinning" card: Skinning (its recipe under Apprentice). Open the cooking window once: nothing new goes blank. Your characters' Cooking bars show real skill, not 0 / 0.
- [ ] **Upgrades for plain gear:** wearing Novice's Pants (or any white piece), look at a white piece with more armor (Frayed Pants): the green arrow in your bags and "Upgrade for you (<tree>): +2 Armor" on its tooltip. One with less armor: no arrow. A green item with real stats still shows a percentage.
- [x] **Gem Match scores across versions (#59 part 1):** scores shared and read with Asia (passed 2026-10-09).
- [ ] **Wild Gambit menu icon:** right-click a creature's or player's portrait: "Play Wild Gambit" has the Wild Gambit logo in front, sized like the text, not cut off. Hunter / warlock: the pet portrait's "Add to Wild Gambit deck" (or "Discard its Wild Gambit card") too.
- [ ] **Journey zone by zone:** open the Journey (Journal pane, or Characters > Journey) on a day you crossed zones. Play: it starts on your first zone's map; as the line crosses into the next zone, that map fades in with its name over it and the line continues; at the end it pulls back to the continent (a slower fade) with the whole line, ripples and summary. Drag the slider back and forth: the map follows the zone at that moment; at the far right, the continent. Everyone mode with two characters in different zones: the map doesn't flicker (it switches at most every 1.5 s). Dungeons: their own map if the client draws it.
- [ ] **Companion card toast:** a hunter or warlock with a pet not yet in the deck: right-click its portrait > Add to Wild Gambit deck: the card toast shows "Companion joins your deck" and your pet's card (its model, your hero's quality) turning over, then dropping into the bag. Add it again: no toast, only the chat line. Card toasts off in Settings: the normal alert instead. In combat: the toast waits until the fight ends.
- [ ] **Sighted tooltip:** hover a creature you've seen but never killed: "Almanac: Sighted", then a gold line with the Wild Gambit icon: "Defeat <the creature's name> to earn their Wild Gambit card." (a long name wraps instead of widening the tooltip) No "(1 to Fought)". After one kill: "Almanac: <sword badge> 1 slain, 4 to Hunted <next badge>", no Wild Gambit line. A Master Hunter creature: "… slain, n to Epic Hunter"; a Legendary one: "… slain, Legendary Hunter".
- [ ] **Companion card quality:** a hunter or warlock: open Wild Gambit's pick table: your pet's card has the same frame / quality as your hero card; its skull shows the kills made together (hidden at 0) and goes up by one per kill with the pet out. Right-click the pet > add again: the chat line says "... like yours, ... kills together".
- [ ] **Gathering card pictures:** (full game restart: six new textures.) Every card shows its painting: Herbalism (forest clearing with basket), Mining (mine mouth with cart), Treasure (chests in ruins), Fishing (dock at twilight), Skinning (hunter's camp), Too high for you yet (flower on a far ledge); name, count and skill readable over the dark left side; the picture fills the card without stretching.
- [ ] **Gathering page (DESIGN 88):** a 4 : 1 card per profession (Herbalism, Mining, Treasure, Fishing, Skinning) in its colour with its icon, count, +N and your skill ("Mining 87"); all folded at first. Open Mining: each vein A to Z with its zone ("Elwynn Forest +1"), "Mining 65" in skill colours, rank badge, times (no smelting lines). Gather something: the gold "This session" strip appears at the top and the number pulses; with auction scans, a value on the right. "Too high for you yet" lists only nodes over your skill (red). Characters > a profession card and Journal research cards open with only that card open. Fishing: each fish once (Raw Rainbow Fin Albacore, Oily Blackmouth ...) with times caught, no zone names; its page lists the waters. A rogue: lockpicking levels on treasure, lockboxes in Treasure. Pins setting reads "Treasure".
- [ ] **Recipe profession banners:** (full game restart: eight new textures.) On the Recipes cards, each profession is a full-width painted banner (lab, forge, arcane study, workshop, tanner, tailor's loft, kitchen, medic's tent) with its name, count, new and best skill readable on the dark left; clicking the banner or its ">" box opens that profession's list. The For <you> cards stay as small pair cards.
- [ ] **Recipes page (DESIGN 90):** opens on cards: Show all, a card per profession (count, your best skill), For <you> (Can learn now / Not yet / Learned, only your own professions). A card opens the list under "Recipes › Alchemy" with the back arrow; List shows every profession. Inside: Apprentice / Journeyman / Expert / Artisan headings by required skill. Badges on icons (tick / plus / lock: check the three textures show on this client). Open your profession window once, then the page: learned recipes' names take orange / yellow / green / grey like the window. Nothing selected: the summary (can learn now with cost and nearest trainer, learned lately, recipe items you carry). A known recipe's page: "Can make now" matches your bags and bank; with scans, Costs to make / Sells for; a recipe from a vendor shows "Sold by".
- [ ] **Winged gold dragon on elites:** Creatures page, an elite or a boss: the face beside the name sits in the winged gold dragon (as the Wild Gambit window's emblem), centred, the name clear of the wings, nothing hidden behind the card box. A rare or rare elite: the silver one. In the list, elite rows have a small winged dragon round the face and the name starts clear of it; rows don't overlap. If the dragon is too big or too small: say so (one number, `W.DRAGON_SCALE`, 1.6 now).
- [ ] **Models stay put:** on the Creatures page with creatures around you (a town or a busy zone), the card's creature and the iron ring's model hold still and keep turning smoothly instead of snapping back; a kill that changes the card's tier still updates it.
- [ ] **View buttons and card names:** (full game restart: two new textures, View_Cards and View_List.) Creatures and Items: top right of the list, two small square buttons (four tiles, three lines); the one for the view you're in is gold with a gold edge, the other grey; hover brightens and names it. Creatures' Show all card shows the Creatures tab picture. On the Mastery cards "Legendary Hunter" reads in full on two lines, with its count still inside the card.
- [ ] **Iron ring filled (#54):** (full game restart: two new textures.) A creature you've seen but not killed: its model fills the ring, centred; nothing of it shows outside the ring (no square corners); the ring sits over the model. Try a big one (a giant, a dragonkin) and a small one (a critter). If the framing's off: `/aa debug`, then `/aa ringzoom 0.7` (closer) or `1.1` (further) while the page is open; tell me the number that looks best and it becomes the default. Any dark corners that don't match the panel behind: say so.
- [ ] **Class-only items (#55):** an item with "Classes: ..." on its tooltip (a class quest reward, a Tier 0 piece): on the Items page, red "Can't use" on any other class; no green or gold arrow for a character of another class.
- [ ] **Upgrade arrows after the gear fix (#55):** /reload on Johnny (saves the worn items' full links): the Green Linen Bracers no longer say "Upgrade for you … an empty slot" (no line at all). Spend or check talents, /reload: the tooltip names the tree you have most points in (e.g. Frost from your points, not just the default). Log in once on each other character so their gear links and talents are saved too.
- [ ] **Upgrade arrows in bags (#55):** open the combined backpack: an item better for you shows the green arrow at the bottom right of its icon; one better for an alt (BoE, not soulbound) the gold one; wearing it or switching arrows off in Settings clears it. The Green Linen Bracers against your worn Ivycloth Bracelets of the Whale: no "empty slot" line any more (and no arrow: the Whale ones are better).
- [ ] **Sticky headings (#62):** Creatures cards: scroll down through Zones: the continent's name stays pinned at the top in its colour with "-"; click it: the continent folds. Items, List: open Armor and scroll: "Armor" stays pinned; at the very top of the list nothing is pinned. The bar never hides the Collapse all line.
- [ ] **Upgrade arrows (#55):** (full game restart: a new texture and new files.) Log in on each character once (saves their gear and talents). Items page: an item better than what you wear has the green arrow; its tooltip says "Upgrade for you (<your tree>): +N% · rough guide"; its page has an "Upgrade for" line. A BoE item better for an alt (same realm and faction) that sits in your bags or bank (not soulbound): gold arrow, "Upgrade for <alt> … in your bank". A soulbound one: no gold arrow, grey "Also better for … (binds when picked up)". Something for a higher level: "Upgrade at NN". Rings and trinkets compare with the weaker of your two. Settings > Bags and bank > Upgrade arrows: switch a character's tree (e.g. Arcane) and see the arrows change; untick "Show upgrade arrows": all gone. Check the arrows look right (a code-drawn arrow, tinted green or gold; Asia may want to paint one).
- [ ] **Items cards and tree (#55):** Items opens on cards (Show all; By kind with each kind's best item as its icon; By quality, only qualities you've found, coloured; On my characters, one per character). Click Weapons: "Items › Weapons" with the back arrow, the Weapons branch open, split by type. List: the whole tree, all folded; open Armor › Mail › Chest. Collapse all / Expand all. Grey items under Junk at the bottom. Type in search: the tree, matching branches open. Your character: mail before 40 / plate / an untrained weapon type tinted red with "Can't use"; something above your level "Level NN". A recipe you've seen on Recipes opens there. A link to an item from another page (a creature's loot) opens its branch with the item selected. Quick with thousands of items (folded branches).
- [ ] **Wild Gambit across /reload (#50):** practice: play a few moves, /reload: the game is back as it was (board, hands, spell used or not), "back to your game" in chat, and plays on. Player match with Asia (both on this build): one of you /reloads mid-match while the other makes a move: after the reload the boards match and the match finishes normally. Turn the reload into a full logout for more than five minutes: nothing comes back. Asia on an older build: a /reload on your side ends her game at once ("stopped waiting" / cancelled) instead of after five minutes.
- [ ] **Bag to auction (#60):** at the Auction House, **Sell** tab: Alt+Right-click a stack in the combined backpack. It goes into Post Auctions, Quantity = that stack, and within a second or two the Unit Price is the lowest listed (no undercut) (a chat line says the price and where it came from). Alt+Right-click it again: posted (no Create Auction click needed). Another item: press Enter instead: posted (Enter still opens chat when nothing is waiting). An item nobody lists: your last scan's price, or a chat line asking you to set a price. Buy tab: Alt+Right-click switches to Sell (see above). Plain right-click behaves as before. If anything's off: `/aa ahpost` and send its lines.
- [ ] **Earned cards (#54):** a creature you've only seen has no card (not on Wild Gambit's pick table); on its Creatures page the iron ring shows its 3D model inside the ring (not spilling out), tooltip "Slay this creature to earn its card", no heart. Kill it: the card toast shows that creature's card turning over, no separate "Fought" alert; its Creatures page now shows the card.
- [ ] **Starters (#54):** on a brand-new character (or with "Almanac shows: this character" and nothing killed), the pick table holds the five meadow critters as white Fought cards.
- [ ] **Card for a win (#54):** right-click a friendly NPC's portrait (an innkeeper), Play Wild Gambit, win: chat says you've earned their card and the card toast shows it; their People page shows "Their card: Fought" and "1 / 3 · 2 wins to Hunted". Lose a game: the count doesn't move. A guard: the first win gives Hunted.
- [ ] **Card toast placement (#54):** the card shows bottom right above the backpack button, clear of the second and third action bars, fully on screen (title and "+N more cards" above it); after about 4.5 seconds it shrinks along a small arc into the backpack, a glint flashes on the bag and the bag sound plays. The creature's model fades as the card starts to shrink (no oversized model left behind). With the bag bar hidden by another addon: it shows in the bottom right corner and drops there. Settings > Discovery alerts > "Move card toasts": a stand-in card appears; drag it, right-click it; `/aa cardtoast new` shows there (and still drops into the bag); /reload keeps the place; "Reset card toasts" (and "Reset window positions") brings it back above the bag.
- [ ] **Card toast (#54):** kill several new creatures in one fight: nothing during the fight, then one toast with "+N more cards" after it. Click through the toast (it doesn't block). Five kills of one creature: the upgrade shakes and bursts into Hunted. Settings > Discovery alerts: "Show a test card"; untick "Card toasts": the normal alert comes back. With `/aa debug` on: `/aa cardtoast` plays a new card, an upgrade and a stack one after another; `/aa cardtoast new`, `upgrade`, `stack` each on its own.
- [ ] **Wild Gambit desync guard (#59 part 2):** play a full player match with Asia (both on this build), spells included: it plays to the end with no "boards no longer match" message. Then one with a copy from before this build: it still plays through.
- [ ] **Back:** click from Journal to the Creatures side tab: Back is grey. In the Journal, click a creature entry: Creatures opens on it and Back is lit; Back returns to the Journal where you were. Dungeons' own step back (a dungeon to the collection) still works.
- [ ] **Creatures cards, no doubles:** each Mastery and Type card shows its icon / painting, name and count once (an earlier build drew them twice).
- [ ] **Creatures cards, font:** Type, continent and zone names in the same gold lettering as the Places cards (no Morpheus anywhere on the cards).
- [ ] **Creatures, nothing open:** after a /reload the right side reopens on the creature you last read. With no creature read yet (or after `/aa reset`): a summary with Newest finds, Nearly there (kills to the next tier) and Around <your zone>; clicking one opens it.
- [ ] **Counts with one:** somewhere with a single creature / zone / kill / entry the count reads "1 creature" (not "1 creatures"): a zone card with one creature, a continent with one zone, the Journal filter with one entry, a dungeon creature with one kill.
- [ ] **Creatures cards, names:** Mastery names in the plain gold-white font (not Morpheus), "Master Hunter", "Epic Hunter" and "Legendary Hunter" whole, not cut. No "Eastern Kingdoms" (or "Kalimdor") card among the zones.

- [ ] **Creatures cards (#52):** Creatures opens on cards: Show all; Creature Mastery (tier icons fading into the names, counts, +N new); Creature Types (painted scenes, gold names, cut cleanly, no stretching); Zones (banners by continent, your zone first with "You are here", Elwynn / Westfall / Stormwind with Asia's paintings, others the plain oak card, dungeons last). Fold a continent and a section; Collapse all / Expand all at the top. Click a card: the list under "Creatures › <card>" with the back arrow; Back returns. Type in search on the cards: the full list. Cards / List buttons swap; reopening the Almanac keeps your choice. From the Journal's Hunted / Master Hunter card: the list of that tier with the arrow. A creature link from another page opens the list on it.

- [ ] **Journey tab (#46):** Characters > Journey (or `/aa journey`): the map fills the page and the time lapse plays. Pick another character on the left: it switches and plays theirs. Everyone: all characters, each in its class colour; One character: back. Click a discovery dot: the Journal opens on it.
- [ ] **Scrub and speed (#47):** drag the slider: the heads jump, the line follows, a faint tick; no effects while dragging. Play from the middle: it carries on from there. 1x / 2x / 4x / 8x: the button cycles (1x: about 80 s in the Journal pane, 200 s / 300 s on the tab), playback speeds up. Each head shows date, time and zone.
- [ ] **Legend (#48):** Everyone mode with two or more characters: names in class colours at the top right of the map (Journal pane too). Click one: their line goes, name greys; click again: back. Still so after /reload.
- [ ] **Lines and pins (#49):** a flight: dotted line between the gryphon pins; a boat: dashed line, anchor pins at both docks; a zeppelin (ride one first): dashed, zeppelin pins; a ghost run pale blue; an ankh where you came back. Pins are round, no square corners.
- [ ] **Heads (#49):** your current character's head is your live face in the ring; an alt's is its class icon. Trail of fading dots behind. Grey face when dead or a ghost; bobbing on a boat.
- [ ] **Zoom and resting state:** Week or Month over several zones: the map is zoomed onto the area you travelled (not the whole continent), the route centred, no empty edges. After the run: the line, small specks for discoveries (bigger under the mouse), pins only for flights, boats, hearths, dungeons and deaths (no swirls), one small head per character on their last spot. No blobs of overlapping pins. No straight lines between places you teleported or hearthed between; earlier days' line dimmer than today's.
- [ ] **Effects (#49):** take-off glow, landing dust, hearth pillar, portal swirl, death ripple and shake, a light at resurrection; discovery rings in alert colours, a big zone name over the map on a new zone, extra burst for epic finds, a gold column for level 60. The end: three gold ripples and the summary line. Settings: effects off = none; lighter = no small rings, no shake.
- [ ] **Sounds (#49):** on the Journey tab only (the Journal stays quiet); not more than one every 0.4 s; at 4x only the big ones. `/aa journey sounds` plays them all with their names; pick better ones with `/aa journey sound flight <file ID>` and tell me which IDs you like.
- [ ] **Version marks (#59)** (needs Asia on this version too, or two accounts): after a minute in the same guild / group, open Wild Gambit > Challenge and type her name (or target her): a green dot and "same version". Her challenge pop-up on your screen shows the same. With someone on an older copy (no mark known): no line, as before.
- [ ] **Version clash messages (#59):** (only testable with an older copy, e.g. the zip from before 0.69) challenge them in Wild Gambit: you are told they have an older Wild Gambit and need to update; in Murloc Tac Toe too. Nothing else changes in a normal game: play one Wild Gambit match and one Murloc Tac Toe game with Asia start to finish.

- [ ] **Quest givers' tooltips (#57):** hover a quest giver you've been offered quests by: each quest you can still take shows as "! Name" (name in the quest's difficulty colour), one in your log as grey "? Name (in your log)", one above your level as grey "! Name (level N)". Done quests don't show. On an alt, quests seen on another character show too. Turn the setting off in Settings > General: the lines go.

- [ ] **Follow button (#56):** target a party member or a friendly player: the footsteps show (grey when far away). Target an NPC, an enemy, yourself, a corpse, nothing: no button, and clicking where it would be selects / right-clicks the target frame as normal. In combat, switch from a player to an NPC: the button disappears (clicks there may still go to it until combat ends).
- [ ] **Healer Assist beside frames (#56):** the first icon's top is level with the top of the health bar (player frame and party frames); with aggro on someone, the skull badge and count sit in the gap between the frame and the icons, clear of the health numbers. Pets' icons still line up under their owner's.
- [ ] **Healer Assist greying (#56):** a cure with nothing to cure, a buff they already have, a resurrection on someone alive: grey. Out of mana, out of range, a spell on cooldown (not just the global cooldown): grey. Usable heals keep their normal look and flashing.
- [ ] **Dungeons boss tabs (#56):** open a dungeon, pick a boss, go to Loot, pick another boss: still on Loot. Same for Other. From Overview, picking a boss opens Abilities.
- [ ] **Shift+J (#56):** on first login after this update (no key set for "Open or close the Almanac"), one chat line says Shift+J opens it, and Shift+J does. The minimap tooltip shows "Open: Shift-J", as does Settings > General > Key bindings. Unbind it in Key Bindings and /reload: it is not set again. (Only once per account: `db.openKeyDone`.)

- [ ] **Detail pane keeps its place (#53):** on Creatures, open a creature with a long page (loot, abilities), scroll down and wait while its loot names load (a creature you haven't opened this session, or after `/reload`): the pane stays where you scrolled. Same on Quests (rewards), Dungeons (a boss's Loot tab), Trainers (recipes) and Items. Picking a different entry still starts at the top.
- [ ] Recipes tab (full game restart: Icon_Mask and Icon_Ring are new textures): pick a spell or recipe: its icon at the top of the page has only a thin gold edge, no black square round it, slightly rounded corners (the picture and its edge both, no square corners peeking out), and sits well with the name beside it; picking a group (a class or profession) shows no icon and no edge.
- [ ] Items tab (full game restart): pick an item: its icon at the top has slightly rounded corners and only a thin gold edge, no black square, the mouse-over highlight rounded too, still shows the game's tooltip on hover, links with Shift-click and tries on with Ctrl-click, and the name beside it isn't crowded; the icon's edge takes the item's quality (a green, blue, purple or orange item gets a thicker edge in that colour, a grey or white one the thin gold) and changes when you pick another item.
- [ ] Places page, continents: Eastern Kingdoms and Kalimdor are tall cards with their paintings (full game restart; without a picture a default card tinted amber or teal) with "N zones" and "M explored"; a + / - box in front of the name folds the continent's zones away and back (also clicking the card); their zones are smaller cards a little further in, with a thin rail in the continent's colour down the left of the zones and places, ending with the last one; "Collapse all" / "Expand all" still reach the continents; a continent with nothing matching a search disappears.
- [ ] Places page, zone banners (full game restart: the zone pictures are new textures): every zone is a wide card: Elwynn Forest, Stormwind City and Westfall show their paintings (the right half bright, the left darkened under the name), every other zone the default dark-oak card with the zone icon at the right; the name (gold, large) and "done / total explored" (green when complete) or "N places" read cleanly on both; on opening the page every zone is folded: the cards show and none of the areas; each zone card has a small gold-edged box with a + in front of its name that unfolds the areas under it (then a -; hover: "Show areas (N)" / "Hide areas"), and the box works without selecting the zone; clicking a zone shows it on the right, clicking it again folds its places away; "Collapse all" / "Expand all" still work; typing in the search opens the zones that hold a match; a zone opened from elsewhere (a creature's "Where", a map pin) shows unfolded; zones with no areas have no button; the places under a zone are the same list rows as before; the Dungeons and raids card (its own painting, the portal on the right, the name over the dark left side; a > box in front of its name) takes you to the Dungeons tab from the card and from the box, and is never left marked as picked; a picked zone has a gold edge, the mouse over a zone a faint wash; scrolling is smooth with the taller rows and the scroll bar fits; the continent headings, the "New" group and the Dungeons and raids list look as before; search still filters.
- [ ] Journal overview cards (`/reload`): Discoveries, Research and Milestones cards show a large icon, solid at the left and fading out to the right, with the title and the count (green "+N" for new) over the faded part and no box behind; a gold rule along each card's foot; mouse-over adds a faint gold wash, the picked card (All discoveries, a kind, Every milestone) a stronger one and a gold name; the icons of all kinds (painted and spell icons) look right when faded, names don't clash with the icon, two cards to a row; the lists of items, abilities and characters elsewhere (Creatures, Quests, Characters, "First to discover") look exactly as before.
- [ ] "New" (#38, full game restart: new file). Open the Almanac, look at Creatures, then close it; kill or meet a new creature; reopen: the Creatures tab has a gold coin with 1 (tab tooltip "1 new since you last looked"), the minimap menu says "Creatures (1)". On the page: "New since you last looked (1)" at the top with the creature glowing and tagged New, then "All creatures (n)"; the creature isn't also in the alphabetical list. Click it: the glow stops (still listed under New). Switch tab and back: the New group is gone, the coin too.
- [ ] The same on Items, Quests (its own collapsible group), Gathering (nodes and fishing waters; skinning never), Places (a new place leaves its zone's list for the New group; the zone row shows the zone it's in), People (someone met before in another role isn't new; new flight paths too), Recipes (class spells never count). Dungeons: a new dungeon's card is first with the gold "New" ribbon.
- [ ] Settings > General > "Glow on new entries" off: no glow, the New group and the coins stay.
- [ ] Character mode (Settings > Almanac shows: this character): New counts what this character found.
- [ ] Recipes (#41): the side tab and minimap menu say Recipes; only professions are listed (no class, weapon or riding groups); recipes sorted by skill; a profession's Overview shows the blue skills bar for each of your characters who has it (rank / max). `/aa spells` opens People, `/aa recipes` Recipes.
- [ ] A class spell link (a Journal entry, an item's "made by" list) opens its trainer's page in People; a recipe opens in Recipes.
- [ ] People (#42), a trainer (e.g. your class trainer): name plate "<Warrior Trainer>" and their other roles on one line, the place, no coordinates; the faction crest on the portrait's ring (none for neutral people); hovering the portrait lists First met, Also met by, Serves.
- [ ] Training: every spell they showed you, two to a row, name and rank, "Level 16   1s 80c" (coin art), green / red / grey right for the character you're on; hover shows the game's spell tooltip; Shift-click links it in chat. A profession trainer: "Skill 35   50c", click opens the recipe in Recipes. The old "What they teach" slot is gone.
- [ ] A merchant (an innkeeper): For sale heading with "Honored · 8 visits · stock checked 4 days ago" under it, the stock as before; the portrait's tooltip also shows standing, visits, stock checked. Someone who trains and sells shows Training first.
- [ ] Someone with nothing recorded (a banker): a short line says what will appear; no empty headings.
- [ ] Dungeon cards, abandoned (full game restart): the names look worn (darker patches, chips, scratches) but still read; cracks and grime on the stone, moss on a few ledges, cobwebs in both upper corners of the doorway (the picture shows through them); stains and scorch spots on the parchment edge. Wild Gambit's event card the same.
- [x] (retired: the tool was removed in 0.69.0) Hall of Thanes: one card only, "The Hall of Thanes", with "levels 13-20" and the word-art name. (`/aa seeddungeons clear` with /aa debug on removes the seeded records for good.)
- [ ] Dungeon cards, edges (full game restart): no tan strip between the parchment border and the stone on any side; the border's outer edge is ragged and darker at the very edge, the page showing through its nicks; a soft shadow down and right of each card, following its shape (not a box); hovering still grows the card with its shadow. Wild Gambit's event card the same.
- [ ] Dungeon cards (#31 to #33, full game restart): Dungeons > Collection: each card has the worn parchment edge (like a creature card's), the plaque is dark with a bronze rim, the name in gold word art (long names on two lines; raids redder); nothing cut off, no pink. A dungeon's page: the name at the top in word art (a boss's tab: the plain boss name). Wild Gambit (/aa wgdungeon in a practice game): the event card's plaque shows the dungeon's word-art name; the event's name sits under the card, above its rules; the small corner card still shows the name.
- [ ] In the Hall of Thanes: its card swirls without hovering; `/aa where` prints the game's instance info, zone and map, and "Cards that swirl: Hall of Thanes". Outside any dungeon: "none".
- [ ] Portal swirl (#45, /reload): Dungeons > Collection: hover a card: the swirl fades in inside the arch (framed by the stone, not over it), turning and pulsing; leave: it fades out. Inside a dungeon: its card swirls without hovering (brighter); its page's header has the swirl behind the name (not on a boss's tab); leave the dungeon: it stops. Both Blackrock Spire cards if they share the instance. Settings > General > "Portal swirl on dungeons" off: none anywhere.
- [ ] Toast text (/reload): `/aa toast`: no toast ends in "..."; "New zone discovered" whole with "Eastern Kingdoms" under "Westfall"; the place toast's long name (The Dagger Hills of Westbrook Garrison) whole, on two lines if needed, "Westfall" under it.
- [ ] `/aa toast` (/reload): six toasts, among them "New flight path" (Sentinel Hill: the painted gryphon on an Alliance character, the wind rider on a Horde one). Wild Gambit (`/aa gambit`): the corner emblem in its gold frame shows the painted three cards and coin.
- [ ] "Mark all seen" (/reload): with something new on Creatures, the New header shows "Mark all seen" at its right (no count there; it's in the header text); hover: tooltip; click: the New group goes, the tab's gold coin goes. The same on Items, Quests, Gathering, Places, People, Recipes. Other headers have no link.
- [ ] Journal: a herb or vein entry shows its item (Peacebloom, Copper Ore), in the list and in its details; a chest with mixed loot shows the Gathering painting.
- [ ] Journey recorder (full game restart): walk around for a few minutes, open the Journal: the line follows the roads you took (not straight between discoveries); stand still a while: nothing new. Take a flight: a gryphon at the flight master and one where you landed, no line between. Hearth: a hearthstone where you arrived. Enter and leave a dungeon: the swirl at the door. Die and run back: a skull, the ghost run faint. A boat: the crossing drawn fainter. Settings > General > "Record my journey" off: nothing more recorded. `/reload` keeps everything (saved per character per day).
- [ ] Another Almanac user's tooltip (/reload): the logo and "Fellow Almanac Adventurer" in red. Journal Research: Fish caught shows the painted rod and creel. Journal (account view, two or more characters with finds): First to find shows each character's class crest in a class-coloured ring, its faction banner on the bottom right; other slots (Milestones, Research) unchanged.
- [ ] Folding headings (/reload): hover a zone heading on Places, Quests, Gathering ...: a yellow glow over its box, the name white, the - / + gold; off again on leaving. Click it: it folds and stays lit while the mouse is on it. Entries keep their own hover. "Collapse all": its - / + turns gold with the words.
- [ ] Wild Gambit: Forfeit centred under the right-hand card tray. Start a match with creatures you've never targeted: as the cards turn over, the type icon gives way to the creature within a few seconds; nothing shows through a face-down card. The same creature next match: the creature at once.
- [ ] Wild Gambit pick screen: the candle glow centred on the flame; the Back arrow above the board's top-left corner, clear of it.
- [ ] Pick Pocket (play as Rogue): click the spell: your hand cards with a trade glow (not your hidden one). Click one: it stays lit and the opponent's cards up to 2 spikes bigger glow (never their face-down hidden card). Click one of those: coins on both, the cards change hands, the note names both. A card too big, or their hidden card: a note, nothing traded. Click your chosen card again: choose another. Against a Rogue practice gambler: it takes one of yours (not your hidden card) when it gains a spike or two. PvP: both screens end with the same hands.
- [ ] Freezing Trap against a Hunter practice gambler: its spell card fades in its hand, no glide to the board; no mark anywhere; a card of yours played there freezes as before. Your own trap: the card glides to your square and its mark shows to you.
- [ ] Chat (/reload): `/aa where` (or any /aa message): each line starts with the small crimson logo, then "Azeroth Almanac:" in red, then the text in white. A Wings & Whispers flight message: logo, red "Azeroth Almanac:", blue "Wings & Whispers:".
- [ ] Journal Research cards (/reload): Veins mined: Gathering with only Ore and stone open, at the top (Herbs picked: Herbs; Fish caught: Fishing; Skinned: Skinning). Hunted: Creatures on the Hunted tier, type and zone filters reset; Master Hunter: that tier; Defeated: every tier. Quests done: Quests on "Done by this character", every zone open. Back returns to the Journal.
- [ ] Journal, rearranged (/reload): left: the overview, cards two to a row with the painted icons (the gryphon on Flight paths for Alliance), counts and +n; All discoveries highlighted gold. Click Creatures: the list shows only creature entries (header count "Creature: n entries"), the card gold; click it again: everything. Hover an entry: tooltip (name, kind, who and when, zone and coordinates, first discovered / seen / also found by, "Click to open in ..."); an item shows its item tooltip with the journal lines under it; the Journey turns to its zone and rings the spot, and goes back when the mouse leaves the list. Click: the page opens on it (Back returns to the Journal). A level entry opens Characters; a milestone does nothing but its tooltip. Every milestone (and a milestone card) filters the list to milestones. No Overview button, no Kind dropdown; search, character and zone filters still work. Larger still gives the Journey the right side.
- [ ] Journal (#35, full game restart: new file): the list is narrower (300 px); top right the Journey pane, the Overview under it. Opening the Journal plays today's line in gold over about 8 s, a glowing head running along it, then it stays drawn; Play replays, Pause stops (all shown). Week / Month / All widen it (the map turns to the continent when the line leaves the zone). Everyone: all your characters in class colours; again: Only me. Header filter on one character: their line, no Everyone button. Hover a dot: entry, character, time; click: that entry opens below and is selected in the list. Click an entry in the list: the map turns to its zone with a gold halo on its dot. Larger: the Journey fills the right side (the details hide); Smaller brings them back. A character with no places today: the "No journey here yet" line.
- [ ] Toasts (#34): `/aa toast`: the place, zone and level toasts show the painted Places / Characters art, whole (not cropped), in the quality-coloured frame, with the journal seal; the tier toast keeps its tier stone and the milestone its icon. In play: a new creature shows the Creatures painting, a new quest Quests, a herb Gathering, a merchant or trainer People, a dungeon Dungeons, a flight path Places; a rare item still shows the item.
- [ ] Journal (#39): entries show the same paintings (items and milestones keep theirs), the seal still on the corner; clicking an entry shows the painting in its details; the Overview's Discoveries slots use them too.
- [ ] Characters > Professions (#40): hover a card: a soft gold highlight and "Open in Gathering" / "Open in Recipes" (Riding: nothing). Click Herbalism: Gathering opens with only Herbs open, every kind shown, at the top; Mining: Ore and stone; Skinning; Fishing. Click Tailoring (or Cooking, First Aid): Recipes opens with only Tailoring open and its overview shown. Back returns to Characters.
- [ ] Skill needed (#36): Gathering rows for herbs and veins show "Herbalism 50" / "Mining 125" on the right, coloured for you (a Peacebloom at Herbalism 60: green; a node above your skill: red; no Herbalism: white); the node's page has "Needs"; its map pin's tooltip has the same line. Fishing has none. Mouse over a node in the world whose tooltip names a level: if it differs, the Almanac's line changes to the game's.
- [ ] Locks (#37), on a rogue: Gathering has a Locks group (footlockers, iron bound chests; lockboxes you've met) with "Lockpicking 70" coloured by your skill; Characters > Professions has a Lockpicking card ("Class skill") that opens Gathering on Locks. Pick a chest: its page shows "Lock picked 1x, skill 80"; five picks: a "Journeyman Lockpick" toast. Try one above your skill: "Too hard: for <you> at 60" until you pick it. A lockbox's item page: "Pick the lock: Lockpicking 70".
- [ ] Locks on a non-rogue: account mode with a rogue on the account: the Locks group shows, each line saying "<rogue> can open this" or "too hard for <rogue> yet"; character mode: no Locks group, locked chests stay in Chests and objects, no lock lines anywhere.
- [ ] Gathering (#44): every herb row has an icon: gathered herbs their herb, herbs only seen their herb too (from the database); the Herbs header and the herb Apprentice badge show the flower icon, not a blank; ore, chests, fishing and skinning unchanged. Map pins for herbs unchanged.
- [ ] Follow button, footsteps (full game restart): target a friendly player: a pair of gold footprints at the target frame's top right, no glow until you click: then the game prints "Following <name>.", a gold aura glows and breathes behind the prints and stays lit the whole time you follow, and the tooltip says "Following <name>"; move (or stop another way) and the game prints "You stop following <name>." and the aura goes out; target someone else while following: the aura stays (you are still following) and the tooltip names who you follow; it clears when you zone; clicking right on the prints follows (and shows the tooltip), a click just outside them (about a sixth of their size) does too, and the portrait next to them still targets as usual (the margin is FB.HIT_GROW, 0.15); windows opened over the button (Almanac, a mini game, the bags) still cover it; the mouse-over highlight is the prints' shape; a far-off or enemy target greys them; Settings > Follow button > Icon shows "Footsteps" while the prints are on the button (also after a /reload), and picking Winged boot sticks across a /reload; Footsteps, Winged boot and Running cat all work and switch back and forth cleanly (the framed ones get their frame back), Size changes the footsteps too; Reset position works.
- [ ] Follow button: target a friendly player, then open the Almanac, a mini game or your bags over the target frame: the window covers the button (it doesn't float on top); with the windows closed it still shows, greys out and follows as before, also in combat.
- [ ] Murloc Tac Toe's new icon (/reload): the window's corner (round, in the gold frame, the face centred), the minimap menu, Settings' Murloc Tac Toe tab and the flight prompt's game button (whole, not cropped); no pink round the fireflies or in the bubbles.
- [ ] Minimap button menu: Wild Gambit shows the new painted icon (three cards, coin, vines), crisp, with no pink fringe (/reload).

## 0.68.9 (full game restart: new textures)

- [ ] AddOns list: the crimson journal logo beside Azeroth Almanac.
- [ ] Minimap button: the whole logo inside the ring; right-click menu: the logo on the title row, the open journal on the Journal row.
- [ ] Window: the Journal page's portrait is the open journal; Settings > General's tab shows the logo.
- [ ] `/aa toast`: the four journal toasts wear the open-journal seal over the top right corner, its page glowing as each arrives; the old red "Almanac" tag is gone. A creature tier up (Master Hunter) has no seal.
- [ ] Journal page: each entry's icon has a small seal on its corner; day headers have none.
- [ ] Another Almanac user's tooltip: the logo beside the red "Almanac".

## 0.68.8 (/reload)

- [ ] Creatures page on a seeded boss: no error; no "Pin last kill" button (seeded kills have no spot). A creature you killed yourself still has it.

## 0.68.7 (/reload)

- [ ] The Stockade: the pins and the boss header read Targorr the Dread, Bruegal Ironknuckle and so on, not "Boss #...".

## 0.68.6 (/reload)

- [ ] Dungeon cards: the arch's keystone nearly touches the card's top edge; sides and foot keep their rim.

## 0.68.5 (/reload)

- [ ] Dungeon cards: the arch fills the card with a thin, even parchment rim; the name on the plaque; nothing else on the card.
- [ ] Under each card: the size in colour (5-man green, 10-man blue, 20-man purple, 40-man orange) · levels, then bosses killed.

## 0.68.4 (/reload)

- [ ] Dungeon cards: parchment card with shadow and edge, the arch smaller inside, "5-man · levels 13-20" on the parchment under it; hover still grows it; torches still flicker.
- [ ] Raids read 40-man (Molten Core), 20-man (Zul'Gurub); Blackrock Spire 10-man. Enter a dungeon: its size is the game's own afterwards.
- [ ] The dungeon header and Overview show the group size; a boss's Where shows it beside the dungeon.

## 0.68.3 (full game restart: new file)

- [ ] Dungeon maps end at the picture's edge, no black band under it; portraits in the same spots.
- [x] (retired: the tool was removed in 0.69.0) `/aa seeddungeons` again: bosses have their names (Kresh, Deviate Faerie Dragon), and a boss's Abilities, Loot and Other tabs are full (health, defenses, drops with counts, money, skinning where it applies).
- [ ] A boss's Where (Other tab, or the Creatures page) shows its dungeon; clicking it opens the dungeon.

## 0.68.2 (/reload)

- [ ] Dungeons page, Ragefire Chasm: the floor map shows (the cave, not a blank or green square), with Taragaman and Jergosh as round portraits at their spots.
- [ ] A dungeon with floors (The Deadmines, Scarlet Monastery, Blackrock Depths): the arrows turn the floors and the name changes; clicking a boss under "On other floors" turns to its floor with its portrait larger.
- [ ] Zul'Farrak (tiles numbered without a floor) and Upper Blackrock Spire (floor 7 of Blackrock Spire's art) draw their maps.
- [ ] Hall of Thanes and Ruins of Lordaeron: journal art with the boss list, no empty map.
- [ ] Boss portraits sit roughly where the bosses are (12 spots in the data are known to be approximate: note any that are far off).

## 0.68.1 (/reload)

- [ ] Dungeon cards: the scene fills the arch, no dark band at its foot (also on Wild Gambit's event cards).
- [ ] In a dungeon, Back returns to the collection; from the collection, Back works as before.
- [ ] Bosses listed once (left); Overview shows Met / Defeated / Mastered; a boss's subtitle reads "Level 20 Boss Beast · Mastered · 3 kills".

## 0.68.0 (full game restart: new files)

- [x] (retired: the tool was removed in 0.69.0) `/aa debug`, `/aa seeddungeons`: the Dungeons page's Collection shows every dungeon and raid as cards, four to a row; hover grows one; captions show levels and bosses killed; the header says found of 29.
- [ ] Click a card: the dungeon tab opens on it; its floors with boss portraits (or its journal art when no floor draws); click a portrait: Abilities, Loot, Other fill (bosses at 0, 1, 3, 10, 40 kills show different amounts); Overview goes back to the dungeon.
- [x] (retired: the tool was removed in 0.69.0) Your own records (Ragefire Chasm, Oggleflint) unchanged; `/aa seeddungeons clear` removes the test data and the page shows only what you really found.

## 0.67.4 (/reload)

- [ ] Trainers page: your professions show their skill bars (rank / max); a gathering node shows whether your skill is high enough.
- [ ] Set a waypoint from any page: the pin appears, and no "Interface action failed because of an AddOn" message.
- [ ] Creatures and townsfolk seen only on nameplates (never targeted) still get recorded; the interact nameplate hiding still works.

## 0.67.3 (/reload)

- [ ] Maraudon's card (and the others): the scene is rich, not pale; where a picture fades, it fades to dark, not parchment.

## 0.67.2 (/reload)

- [ ] The dungeon card has parchment behind its frame (in the plaque, round the arch); the event name reads in dark ink; the scene fills the arch, larger.
- [ ] The card holds about 2.5 s, steps aside, and only then the event plays, slower (Molten Core, Onyxia, Earthquake read clearly); the opponent still waits.

## 0.67.1 (full game restart: a new file)

- [x] (retired: the tool was removed in 0.69.0) `/aa debug`, then `/aa wgdebug` (or the Dungeons button at the table's top right): the panel opens and can be dragged; Escape closes it.
- [ ] In a practice game, each button fires its event; buttons grey out while the board is busy or the event would do nothing; the status line names the fired event.

## 0.67.0 (full game restart: new files and textures)

- [ ] `/aa debug`, start a practice game, `/aa wgdungeon list`; then fire a few with `/aa wgdungeon <name>`: the card rises over the board on the portal, journal art in the arch, event name on the plaque, rules and "Triggered by <you>" under it, torches flickering (never in step).
- [ ] Big ones look right: Molten Core (fire wall, meteors, board wiped, new hands of 5), Onyxia (fire across one row), Naxxramas (frost breath, ice square stays), Shadowfang Keep (dome, both spell cards fade, spells unusable), Gnomeregan (later cards sometimes explode with smoke; you get a new card and go again), Rising Tide (bubbles, top row floats off, rows rise), Earthquake / Uppercut (dust and shake, cards slide), Uldaman (stone over the cards; they can't be captured).
- [ ] Nightmare Sleep: a card in each hand shows the sleep icon, can't be played on that player's next turn, then wakes.
- [ ] A lasting event's card sits small at the board's top-left corner; hovering it shows the rules; it goes when the match ends.
- [ ] Without the command, events happen rarely on their own (about 4 matches in 10), only for dungeons you've entered; never in player matches.
- [ ] No Lua errors; the opponent waits while an event plays out; the game always ends.

## 0.66.4 (/reload)

- [ ] Murloc Tac Toe in Hallow's End (`/aa mtt season` before 18 Oct): the Bombay Cat is among the champions (arrows and the Champions block), with its 3D model.
- [ ] The line under each card ("Plagued Cockroaches   Mudfin", "Excitable Slimes   Practice") is centred and stays inside the card.
- [ ] The green "Your turn" ribbon no longer covers that line, and doesn't cover the board's top edge.

## 0.66.3 (/reload; the Murloc Tac Toe items marked "full game restart" need one)

- [ ] Murloc Tac Toe, new look (`/reload`): the dark window background; the wooden buttons (text fits: "Challenge", "My target", "Practice game", "Resign", "Sound: on"); the corner icon in the gold dragon frame with a murloc head, not a black circle, and the byline beside it; the VS shield.
- [ ] Murloc Tac Toe board (full game restart): the nine sockets under the nine cells (a piece sits in the middle of its socket, faces not cut off or overlapping the rim), the cards as wide as the board, the carved side panel with nothing overlapping (heading, name box, three buttons, titles, eight rival rows, Resign and Sound at the bottom), the waiting and game-over pop-ups inside their panels with the buttons fitting, the winning line and bursts still lined up with the cells, the window on your screen (837 x 687).
- [ ] A win to remember (`/reload`): win a game: the line draws, then fireflies burst up from the three squares and across the board (lots on a win, a few when you lose, none on a draw), your card (or theirs, if they won) glows gold for a few seconds, nothing stays after the next game starts; not too busy over the pieces.
- [ ] Wooden button click (`/reload`): every wooden button in Wild Gambit, Gem Match and Murloc Tac Toe makes the same soft click, and it is silent when that game's Sound is off (Wild Gambit: its Sound setting; Gem Match and Murloc Tac Toe: the Sound button); no double clicks on a button that also plays its own sound.
- [ ] Murloc Tac Toe, whole creatures (`/reload`): on the cards every champion shows from feet to head (none cut off at the top) with the feet on the stump, and not so small that it looks lost; the same for the pieces in the sockets and the half see-through one under the mouse; a champion that is still wrong: `/aa mtt cam <champion> <card zoom> [piece zoom]` (bigger shows more; send me the numbers you settle on); the heads don't run into the title bar; the byline is bottom left.
- [ ] Cut-out art edges (full game restart): the rope dividers in Gem Match and Murloc Tac Toe have no magenta in their loops; the gems in the Gem Match game-over scatter, the pause cover and the empty best-scores list still have their highlights (no dark holes in the purple gems); the pouch, plaque, ribbons, arrows, icon and stump have no pink fringe.
- [ ] Murloc Tac Toe, choosing after a game (`/reload`): finish a game, then change your champion with the arrows (beside your creature, or in the Champions block): the card changes at once, you hear the new champion's sound (silent if it has none), and the next game or rematch plays as it; the same for the computer's pick after a practice game (Random picks one).
- [ ] Murloc Tac Toe music (`/reload`): opening the window starts one of the three jungle tracks (if your game's music is on) and the zone music stops; the next track follows when one ends (no gap, no overlap; the long one is about 99 s), never the same twice running; closing the window (or Music: off, or `/aa mtt music`) stops it and the game's zone music comes back; the Sound and Music buttons side by side fit their text.
- [ ] Murloc Tac Toe stumps and pickers (full game restart for the stump): each creature stands on its stump with its feet on the top and the nameplate over the stump's foot (the model's feet line up with the top; any creature that sinks or floats), no hard rectangle of water round the stump; the Champions block: the You row and the Computer row change the champions (arrows only between games; in a game the rows show who is playing), Random for the computer picks a different one each practice game, the opponent card shows the computer's pick before a game; every name fits between the arrows ("Plagued Cockroaches" is the longest); the side panel has no overlaps (Rivals shows 5 rows now); the window fits your screen (723 high).
- [ ] Murloc Tac Toe, champions as pieces (`/reload`): each placed piece is the champion's model standing in its socket (size right for the socket, not cut off at the top, facing in; try each champion: the slime, the Sprite Darter, the cat and the cockroach are very different sizes, and `SetCamDistanceScale` is `camScale` on a champion if one needs adjusting), it acts when placed, a half see-through copy follows the mouse over empty sockets on your turn, the winner's pieces cheer and the loser's slump, nothing left standing after a new game; nine models and two cards: any slowdown? Nameplates: the creature stands behind the carved plate, name fits on it (long names), the champion's name and the record under it, the gem lights on whoever's turn it is (and nowhere after the game); voices: `/aa mtt sound <id>` plays, `/aa mtt voice <champion> place <ids>` then place a piece; ambience: `/aa mtt ambient add <ids>` and wait up to a minute.
- [ ] Murloc Tac Toe, the Hallow's End champions (the Sinister Squashling, the Bombay Cat and the Plagued Cockroach): `/aa mtt champions` lists them as "[Hallow's End only]" with what it found (the Squashling and the roach are found by their creature IDs, 23909 and 271913, a few seconds after login; the Bombay cat from the pet among your companions, which you must own: if it doesn't appear, target a Bombay cat and `/aa mtt champion bombay`); `/aa mtt season` makes them choosable out of season (toggle back afterwards); they join the arrows only in season (18 Oct - 1 Nov) or with that toggle; a game against someone playing one shows it for you too whatever the date; Wild Gambit's Hallow's End board still switches on the same dates (the calendar check moved to `WindowUtil.lua`).
- [ ] Murloc Tac Toe, no repeats: placing many pieces as a champion with several sounds (murloc, gnoll, slime, Sprite Darter, Bombay, Squashling) never plays the same one twice running; the cockroach, with one sound, can't help it;
- [ ] Murloc Tac Toe, the Plagued Cockroach's sound: playing as it, every piece, win and loss makes the same crunch; say if it gets tiresome and we can drop it for placing pieces;
- [ ] Murloc Tac Toe, the Sinister Squashling's sounds: playing as it, each piece, a win and a loss squelch (four place sounds, two win, two lose); they are ambient decay noises, so say if any is too quiet, long or odd;
- [ ] Murloc Tac Toe, the Bombay Cat's sounds: playing as the cat, each piece, a win and a loss meow (the three place sounds, then 04, then 10); if one sounds wrong for its moment, swap it with `/aa mtt voice`;
- [ ] Murloc Tac Toe, the Hallow's End look: with `/aa mtt season` on (or 18 Oct - 1 Nov) the board is the dark pumpkin one, its nine cells line up with the pieces exactly as on the swamp board, the dividers in the side panel are bat-and-pumpkin ones, the pumpkin heap sits under the Sound / Music buttons without touching them and the drifting lights are orange; toggling it off puts the swamp look back at once;
- [ ] Murloc Tac Toe polish (`/reload`): the status ribbon (text fits on it, also the long notices, and it hides when there is no text); the cards, the VS shield and the arrows no longer overlap; the idle "Mrgl mrgl!" ribbon with the button under it; fireflies drifting behind the pieces (not too bright); the carved rings round the pieces and the small faces in their tints; a win: the glowing line draws across, a light leads it and stays pulsing at the end, the winning cells glow softly; the hover glow on an empty cell.
- [ ] Murloc Tac Toe art (full game restart): the murloc badge sits centred in the gold dragon frame (not cut off, no square corners showing); the swamp ribbon on the game-over panel with the result readable in gold on it ("Mrglglglgl!" and the others), the champion-coloured line under it, the buttons below; the two mossy arrows beside your creature (size, the glow on hover, a dim press, hidden during a game).
- [ ] Murloc Tac Toe champions: the two arrows beside your creature (only while no game is on) change the creature and the name under it; after login (a few seconds) a message says the Excitable Slimes and the Sprite Darters are ready, and both join the cycle (if one doesn't, `/aa mtt champions` says why; the Sprite Darter's model has been confirmed in game); a challenge between two of you shows each other's champion; a game against someone on the old version still works (murloc against gnoll); the practice game plays a different champion; a rematch keeps both champions; the round faces (are they still black? say so).
- [ ] Wild Gambit: click your spell card (one that needs a target): the cursor gets a blue glow with drifting sparkles, also when it leaves the window; it goes when the spell lands, when you click the card again to put it back, and when the game ends or the window closes. A spell with no target (cast at once) shows no glow. Spell chosen, then click a card in your hand: the spell is put back (glow gone, its card no longer aimed) and that card is the held one, ready for a square. The glow sits above every window and never blocks clicks.

## 0.66.1 (/reload)

- [ ] Outside after updating: the Molten Elemental journal line now shows Ragefire Chasm (not Orgrimmar).
- [ ] Loot a new dungeon creature, leave: its journal line shows the dungeon and the spot of the corpse.

## 0.66.0 (/reload)

- [ ] In RFC, loot a trash mob you've never recorded: it appears in Creatures as "Unknown creature #ID" with 1 kill and its loot. No alert yet.
- [ ] Leave the dungeon: within a few seconds each unknown creature gets its name, a journal line and a discovery alert.
- [ ] Loot Oggleflint (or another boss), then leave: one Oggleflint record (not two) with the right kills, and the Dungeons page opens it. Killing and looting a boss counts one kill, not two.
- [ ] Grouped with another 0.66.0 Almanac: a corpse they loot inside counts as a kill for you, and the creature appears for you as well.

## 0.65.4 (/reload)

- [ ] After login: Oggleflint (and any other boss killed inside a dungeon) shows on the Creatures page with your kills, and its row on the Dungeons page opens it in Creatures.
- [ ] Kill a dungeon boss: its Creatures record appears (or its kills go up), with no duplicate boss row on the Dungeons page and no Lua error.
- [ ] Party pet frames on: the pet's Healer Assist icons line up under its owner's icons, and there's no green paw. With pet frames off, the indented line under the owner still has its paw.

## 0.65.3 (/reload)

- [ ] Healer Assist "Beside the portraits: right": the icons' top lines up with the bottom of the name plate (party and your own frame).
- [ ] With "Group members' pets" on: a party member's pet gets an indented line under its owner's icons; your own pet's icons stay on your pet frame.

## 0.65.2 (/reload)

- [ ] In a party, Healer Assist "Beside the portraits": each party member's icons sit under (or right of) their party portrait, not in the window. `/aa heal debug` shows a frame for each member.

## 0.65.1 (/reload)

- [ ] In combat with enemy nameplates showing, open Wild Gambit from the minimap menu: no Lua error; the lobby offers a creature (from your Almanac if none nearby can be read).

## 0.65.0 (full game restart: new Gem Match textures)

- [ ] Gem Match: the painted board, side panel, game-over panel, hint, shards and group/friend scores (the full list is under "Gem Match" in `STATUS.md`, "Needs checking in game first").
- [ ] Wild Gambit's buttons, headings and corner icon look exactly as before (their code now lives in `WindowUtil.lua`).

## 0.64.2 (/reload)

- [ ] Minimap button right-click: "Mini Games" plate, then Wild Gambit, Murloc Tac Toe, Gem Match, a thin rule, Settings. The plate isn't clickable; other dropdown menus look as before.

## 0.64.1 (/reload)

- [ ] Friendly nameplates off in the game's options: walk up to a vendor or quest giver: no name or health bar over them. The gathering highlight still sparkles on herbs and ore.
- [ ] Friendly nameplates on: NPC plates as normal. The new checkbox (Gathering > Game display) shows them even with friendly nameplates off.

## 0.64.0 batch (/reload)

- [ ] Wild Gambit looks the same as before: board, card frames, scenes, the ankh by the portrait after Reincarnation.
- [ ] A card of a creature you haven't killed: no skull strip.
- [ ] Press Escape mid-game: the Wild Gambit bar appears; clicking it brings the game back.
- [ ] Lobby after a game: no "Your card plays at full strength..." line.
- [ ] Minimap button right-click: every page listed, each opens.
- [ ] Places: a trainer opens their People page. Zone "visits" count arrivals only.
- [ ] Settings > General > Reset window positions also moves the alerts and the gathering button back.
- [ ] `/aa whatis` without debug says it's a developer command; after `/aa debug` it works.
- [ ] Minimap gathering pins still show and follow you; Healer Assist in a raid still keeps up.

## 0.63.0 batch (/reload)

- [ ] "This character only": on an alt, meet a creature your main already knows: alert and journal line for the alt. Gathering pins and people on the map show only the alt's finds.
- [ ] Milestones on an alt in "This character only": the journal's list is the alt's; reaching one says "(this character)".
- [ ] Settings profiles: switch profile, check a few choices changed and Wild Gambit's tutorial isn't offered again; Copy from... keeps the Healer Assist window where it was.
- [ ] A brand-new character: Almanac and helper windows open in their default spots.
- [ ] Healer Assist in a group fight: with "Flash the screen edges red" on, the edges glow when someone under attack drops below the danger level; buttons out of range grey out in combat; the red throb starts at your Danger level.
- [ ] Healer Assist panel with pets on and few rows: the most urgent people stay; a pet's line only joins its own master.
- [ ] Threat: "Pulling aggro at %" stops at 100 and warns.
- [ ] Gathering > Search direction "The game's own": still selected after /reload.
- [ ] `/aa help`, `/aa gathering`, `/aa people check` (talking to an NPC), `/aa foo` (says unknown, then the list).

## 0.62.0 batch (/reload)

- [ ] Pick note reads "...unless the hands would end too uneven: then it may be downgraded."
- [ ] Practice: start a game, then `/aa gambit new` (or Play Wild Gambit on a creature): the forfeit question appears; Yes goes to the lobby with no result banner left over; No keeps the game.
- [ ] Tutorial: tuck the window away (combat or "-") mid-script, bring it back: the coach carries on. Skip still works. After finishing, the button reads "Play for real" and opens the pick screen against a creature.
- [ ] Play the last card and press Escape at once: the game still ends and counts (record in the lobby).
- [ ] Player match (both 0.62.0): plays through as before; no chat spam; a pick downgraded on one screen shows the same on the other.
- [ ] Player match: one player goes offline mid-game: after a minute the other sees the "Nothing from ..." note; End shows "Cancelled · Not counted"; the record doesn't change.
- [ ] Challenge a player on 0.61.x: you're told their version; they're told yours.
- [ ] Start a practice game in combat: it's paused until combat ends.
- [ ] Merchant: buy something with the window open: the merchant's "seen" count doesn't go up per purchase.
- [ ] Settings > reset the Almanac: your settings profile is still selected after the reload.
- [ ] Quest Targeter off: no change in frame rate with many nameplates (and counts still right when on).

## 0.61.0 batch (/reload)

- [ ] Pick a Legendary with many spikes: in the match it keeps its tier and spikes; weakened supporting cards show the red down arrow.
- [ ] Pick note under "Choose a card" once a card is picked (not with Let fate decide).
- [ ] Player match (both 0.61.0): both picks at full strength; the arrows match on both screens.
- [ ] Places: outline stronger; hovering places in the list outlines each on the map, leaving restores the selected one.

## 0.60.0 batch (/reload)

- [ ] Toasts: "Almanac" in red with the small icon at the top right, readable over the rim, not covering the title.
- [ ] Kill strip on all six tiers (Poor .. Legendary): skull + number centred on the strip between art and panel; a Sighted card shows 0; big numbers as 1.2k.
- [ ] Readable on hand cards, board, pick table, the close look and the Creatures page card; hidden on the hero, a sheep and face-down cards.
- [ ] Player match (both on 0.60.0): the opponent's cards show their kill counts.

## 0.59.0 batch (/reload)

- [ ] Settings > General > Settings profile shows Shared; picking This character asks, reloads, and keeps the same settings (a copy).
- [ ] Change something (e.g. Healer Assist off) on one character; log another character on Shared: it's unchanged there.
- [ ] Window positions (Almanac, settings, Healer Assist, threat meter, flight bar, minimap button) are per character.
- [ ] New profile..., Copy from..., Delete this profile work; deleting returns to Shared.
- [ ] Nothing recorded (creatures, prices, flight times, bags) changes when switching.

## 0.58.0 batch (/reload is enough)

- [ ] Settings > General > Almanac shows: switching to This character only filters Creatures, Items, Quests, Places, People, Gathering, Journal; the title shows the character; switching back restores everything.
- [ ] Character mode: creature tiers and kills count only this character's kills since 0.58.0; Wild Gambit pick table and cards follow.
- [ ] Minimap gathering pins smaller; the size stepper goes to 4.

## 0.57.0 batch — full game restart (new textures)

- [ ] Places: zones indented under continents, places further in.
- [ ] Zone rows show "done/total"; zone page Exploration section lists areas still to find (needs the client's exploration achievements; if they're missing, rows show the place count as before).
- [ ] "Fully explored" alert when the last area of a zone is found.
- [ ] Creature abilities: "x - y per hit" / "n over t sec" from tooltips; melee per hit after a kill; per-fight total in the tooltip.
- [ ] Minimap button menu icons: Places art, your portrait, murloc chihuahua, Wild Gambit cards.
- [ ] Highlight colours: herbs green, ore white, chests red, quests gold.
- [ ] With Find Herbs on, herb pins on the minimap are hollow rings and the game's dot shows inside; turning tracking off restores them (within a second).

## 0.56.0 batch — full game restart (new mesh texture)

- [ ] Healer Assist window: mesh background and gold border; Window opacity changes it; "Beside the portraits" still places buttons by the party frames.
- [ ] Buttons: faint when not needed, full + yellow throb when recommended, red throb under 30% (test with /aa heal test, and in combat).
- [ ] Pets indented under their master in the window, with the joining line.
- [ ] Threat meter and flight bar in the mesh box; their opacity settings work.
- [ ] People: a merchant shows "As a merchant" with standing and stock; no Merchants tab; links from Items / Places / Journal open People; Spells & Recipes tab name.
- [ ] Places: continents fold; zones and places nested; a place's page shows the zone map with the place outlined in gold (e.g. Mirror Lake in Elwynn), else a pin.

## 0.55.0 batch — full game restart (new icon textures)

- [ ] Side tabs show the eight painted icons, crisp at tab size; Characters no longer shows your portrait.
- [ ] Creatures page: card grows 30% on hover (over the page, not clipped), shrinks back; no tooltip; drag to turn still works.
- [ ] Faction crest on a guard / faction NPC (portrait bottom right, list row, card art) after seeing it again.
- [ ] Tier rings thinner (list rows, detail badge, filter button, Progression page).
- [ ] Quests opens on "In your quest log"; ! opens the game's quest log at the quest; Share works in a group, greyed solo.
- [ ] Settings > Records > Print: summary lines only; Clear blocked log works.
- [ ] Quest Targeter skips mobs fighting other players and tagged mobs; still targets your own in combat.
- [ ] Gathering settings show the new defaults; direction dropdown reads whole.

## Pick screen rework (0.54.0, Asia's branch) — needs a full game restart (new textures)

- [ ] Goblin dealer button: bottom right over Begin, clear of the last card; hover glow, press dip, rocking and pulse while dealing; "Deal a new hand" / "Dealing..." caption plank fits.
- [ ] Dealer voice lines (550816 / 550811 / 550810): right lines, audible against the card sounds, never the same twice running, silent with sound off. They now also play on the opening deal: check that isn't too much.
- [ ] The opening shuffle (riffle animation) runs at the dealer's new spot: the two halves split and merge inside the felt, cards deal out cleanly.
- [ ] Begin: size, lettering, breathing glow, light streak inside the plank, sparkles not too busy.
- [ ] Back arrow: painted, ringless, larger; hover and press; goes back to the opponent screen.
- [ ] Coin tray under each hand: ends not distorted, cards sit inside it.
- [ ] "Choose a card" / "Choose your class" headings: lettering, rules and diamonds; class heading centred over the rings; long online messages still fit.
- [ ] Your spell card: sits on the felt, enlarges on hover, tooltip beside it.
- [ ] Corner icon in the gold dragon ring: centred, nothing cut off.
- [ ] Aquatic creatures (murlocs, School of Fish, sharks, turtles) on the underwater scene.

## Progression page (0.53.0) ✅ confirmed in game 0.53.1

- [x] `/aa settings progression` opens the page (sidebar: Progression); `/aa settings tiers` still works.
- [x] Creatures and Gathering ladders: badges in their coloured rings, the joining line shades between tiers, no text overlapping between rows, numbers right.
- [x] Mini cards show the tier frames with the spike numbers readable.
- [x] Wild Gambit formula boxes and the six level-30 cards fit the width; tier names under the cards don't overlap.
- [x] Your progress: the counts match the Creatures and Gathering pages; hovering a badge names the tier; the hero line is right.

## 69. Wild Gambit, a creature card game (design agreed 2026-10-05; prototype 0.25.0)

- [ ] 0.24.2: /aa atlascheck tests ~400 candidate atlases and texture files (quality card borders, vine / covenant frames, class and forest paintings, herb / nature icons, Darkmoon card icons) and saves AzerothAlmanacDB.atlascheck. Run in game: 127 of 465 atlases, 60 of 64 files (quality borders loottoast/auctionhouse/bags-glow in all colours, all nine talent-background-<class> and UI-Character-Info-<Class>-BG paintings, Profession-background-card-Herbalism/Skinning/Leatherworking/Alchemy, covenant sanctum borders, Boss-Gold-Winged / Rare-Silver dragons, gryphon and wyvern, classicon-* for all nine, talents-arrow-head/line yellow; no vine frames).
- [ ] 0.25.0 prototype (practice only): QoL/WildGambitLogic.lua (card spikes, hands and spike budget, captures, the practice bot; tested offline: totals always match, symmetric shapes stay symmetric, bot beats a sloppier bot ~72%) and QoL/WildGambit.lua (the table). Cards: profession card face by creature type, 3D creature (or type icon), name banner, tier tag, tier frame (stroke -> quest-log frame + filigree -> diamond corners -> metal corners + sparkles -> gold winged dragon + shine sweep), bags-glow in the tier colour, gold arrowhead spikes on the edges, class-coloured gems (round = you, diamond = opponent). Board: the druid talent painting cropped and dimmed, bark-and-moss roots, four herb blossoms, mossy slots, fireflies, forest ambience. Pick screen (your 10 best, or let fate choose); practice opponent from your own collection at 80% of your best-5 budget; hover a hand card to enlarge it; Gambit won / lost / stalemate with a practice record. /aa gambit, minimap menu, Settings > Fun > Wild Gambit. Not yet: class abilities, playing other Almanac players.
- [ ] 0.25.1 from the first screenshots: board cards were zoomed onto the creature's chest (a model's camera doesn't follow a scale change): models now show the whole creature and are refitted after every move between hand, board and hover; the tier glow was a big coloured block bleeding over the roots: tighter (9 px) and fainter; round gems are now masked round (diamonds stay turned squares); the fireflies were square (bags-glow-white): soft round dots; the turn line overlapped the opponent's score: moved under the board; spikes 12 px (were 10) with a 28 px gap between slots.
- [ ] 0.25.2: the pick screen showed two blank white circles in the header (no game yet): now your emblem and name, and "An empty seat" with a question mark across the table.
- [ ] 0.26.0: spikes 50% bigger (18 px), 42 px between slots, 30 px board margin; the window on the Almanac's dark panel (LIST_BG); the header like the player frame: round portrait (yours; the gambler wears one of its deck's creatures) in the follower portrait ring, the round's class emblem round in a class-coloured ring at its bottom right, name and cards owned; the tier name on each card is now the tier's icon (the Creatures page icons; beast upgrade stones for Epic / Legendary) in a tier-coloured ring; more ornament by tier: covenant sanctum borders round the name plate (Kyrian Mastered, Night Fae Epic, Venthyr Legendary) and gryphons at a Legendary's foot; captures play out: the new card lunges at the loser (attack animation), the loser is knocked back and squashed with a shake (flinch animation), flashes and turns colour at the hit, one capture after another; card tooltips (level, tier, spikes per side).
- [ ] 0.27.0 class abilities: "Play as" row of the nine class emblems on the pick screen (your class by default, remembered); the round's spell as a button in your header (the opponent's shown too), once per match, not using up the turn: Charge (next card wins ties), Divine Shield (a card can't be taken or touched; gold bubble + icon), Freezing Trap (hidden square; the next enemy card there is frozen and yours; only the trapper sees the mark), Pick Pocket (random hand swap), Polymorph (an enemy card becomes a sheep 1/1/1/1, sheep model), Drain Soul (up to 3 spikes from an enemy card to your neighbouring card's facing side, takes it if stronger), Mind Control (an enemy card of 8 spikes or fewer), Chain Lightning (next card's captures chain on), Shapeshift (a quarter turn, takes what it now beats). Targeting mode with hints; the practice gambler uses its spell when it pays. Rules in WildGambitLogic (WL.ABILITIES, CanTarget, Use, BotAbility; traps / shields / chains in Place); tested offline for every class.
- [ ] 0.27.0 player against player: pick a card (click to choose) then Practice, or Challenge (name box / My target / "/aa gambit Name"). Prefix AzAlmWG: challenge popup, accept, both send best-five spikes + class + half the dice; budget = the lower best; each builds a hand and sends its five cards; every card checked (spikes = level base + tier bonus, side caps, level against the creature data) and the hand against the budget, else the game is cancelled; the dice decide who starts and Pick Pocket identically on both screens; numbered moves and spells, out of step = cancelled; Leave button; records per opponent. Two simulated clients played full games with every class pairing and ended on the same board.
- [ ] 0.28.0 Find a match: a "Find a match" button on the pick screen (Stop looking to cancel; a running clock). Q|-|best goes to the guild, the group, the Almanac players met this week (whispers, from Peers:Recent) and, only while looking, a hidden realm channel AzAlmGambit (joined and left automatically, kept out of every chat tab, its notices filtered; Settings > Wild Gambit "Find a match across the realm" to turn it off). Two lookers pair up: the name that sorts first sends C|gid|q, the other accepts by itself, both set up with the card and class already chosen. Simulated pairing tested.
- [ ] 0.28.0 card frames: a gold hairline inside the stroke from Studied; comets (sparks with a trail) running round the edge: one Mastered, two Epic, three Legendary, in the tier colour; the tier glow breathes; Epic gets the shine sweep (violet), Legendary's is faster and gold, and embers rise off Legendary cards; pick-screen cards animate too.
- [ ] 0.28.0 polish: the turn's portrait glows; the hand that isn't playing dims; a spell's valid targets glow (cards and empty squares); the result panel is slimmer and sits low on the board so the final board shows; dead code removed; class list from the rules module.
- [ ] 0.28.1: "Find a match" overlapped "My target" on the pick screen: it now sits above Practice (same width), clear of the challenge row.
- [ ] 0.40.0 class abilities reworked into removal / protection / swap (see the rules line above). Targets glow by kind (red removal, gold protection, purple swap; Pick Pocket: your card, then theirs). A removed card shrinks and fades (Polymorph: it turns into the sheep and trots off; Execute: your card strikes first); its owner is dealt the reserve closest in spikes (lowered a tier or more if that's closer), face down with the page-turn flip; a sixth hand card closes the gaps up. Removal frees a square, so the board still ends at nine. Each spell plays its class sound (Banish: Dimensional Rift, Polymorph: the sheep, Execute, Divine Shield, Barkskin, Grounding: wind cast, Mind Control: shadow whisper, Pick Pocket: coins, Freezing Trap: trap set; the trap's snap on the catch). PvP protocol 4: three reserves travel as K 6..8 and are checked like the hand; U carries Pick Pocket's second square; a target the other screen's rules don't allow cancels the game. Tested offline: rules per spell, practice with every class, two clients ending on the same board for every pairing (including two removals).
- [ ] 0.40.1 the chosen card is hidden: the opponent's stays face down in their hand (no glow, no hover) until played, turning over as it lands (or at the end if never played); yours carries a stealth mark. The practice gambler hides its strongest card the same way and no longer counts yours when it plans. No protocol change (the chosen card already travels first).
- [ ] 0.41.0 hero and companion cards. Hero: your character (name, level, race), Fought, then Hunted / Master Hunter / Epic / Legendary at 10 / 25 / 50 / 100 creatures at Master Hunter or above (WL.HeroTier); shape by class (Warrior, Paladin: front and back; Rogue, Hunter: flanks; casters even), leaning toward the race's capital; only ever the chosen card (its own slot on the pick screen, "You"); your screen shows your character's model, the opponent's their class medallion. Companions (Hunter, Warlock): right-click the pet's portrait > Add to Wild Gambit deck (or /aa gambit pet; /aa gambit pet remove Name), kept per character with its species, level and face; Fought, then by kills with it out (5 / 15 / 50 / 200, WL.PetTier); in your deck like any card (the practice gambler doesn't draw them). PvP protocol 5: heroes travel as class "hero:CLASS:Race", companions "pet:Kind"; both skip the wild-level check but keep the spike rules. Art hooks: HERO_ART (crest, capital scenes, class crests, paw badge).
- [ ] 0.41.1 hero art in (crest, six capital scenes, nine class medallions, paw badge). 0.41.2 the Skyborne (WoW Forever's new race: Windshaper Horde, High Order Alliance, starting on Zephras Isle): recognised by race name, their spikes lean toward Zephras Isle (its map found by name and remembered) and their scene is Scene_Hero_ZephrasIsle once painted; heroes now travel with their home scene ("hero:CLASS:Home").
- [ ] 0.42.0 pick table of ten: your hero card first, then your favourites, your companions, then your strongest (no separate hero slot). Favourites: a star on the Creatures page card box (top right); up to 5 (WG.FAV_MAX), a sixth asks which to replace; starred creatures show a gold star on their card and in the Creatures list, are always on the pick table, and are three times as likely (WL.FAV_WEIGHT) to be among the four cards drawn with yours (your own hand only; the practice gambler draws evenly). Kept account-wide (wildGambit.favorites).
- [ ] 0.43.0 spell cards: each player's class spell is a sixth card at the end of their hand (Frame_Spell, Gem_Spell tinted by kind, Spell_<Name> painting, name and rules in the panel), face up for both; click it to cast (targeting as before), it fades from the hand once used; hover for a large view; the header spell box is gone. Shaman: Reincarnation replaces Grounding Totem (the next card of yours taken by a capture, trap, Mind Control or Pick Pocket, or removed by Banish / Polymorph / Execute, stays yours; one use; ankh by the portrait while waiting). Effects: FX_* paintings grow, turn and fade over the target (Banish, Execute, Polymorph, Divine Shield, Mind Control, frost on a trap, coins on Pick Pocket, spirits on Reincarnation); Divine Shield's bubble and Barkskin's mark painted. PvP protocol 6.
- [ ] 0.43.1 practice opponents: a random creature near you (nameplates, target, mouseover, focus; not dead, not your pet), else one from your Almanac by rank (dungeon boss > named / rare > elite > any); its name and portrait in the seat (the unit's own portrait while in sight, its appearance learnt and kept). Right-click any portrait (target, focus, party, raid, boss, players, friends): "Play Wild Gambit": a creature becomes the next practice opponent (shown in the empty seat on the pick table), a player is challenged.
- [ ] 0.43.2 cards fly from the hand to their square (0.42 s, eased arc, growing from hand size to board size with a little extra mid-flight, then a 0.18 s settle); the place sound, captures, traps and Reincarnation follow the landing; the opponent's hidden card turns over in the air; clicks wait while a card is in the air. A cast spell card glides toward its target as it fades. Spell rules text (and a long name) shrinks to fit the card's panel.
- [ ] 0.43.3 an opponent who wanders out of sight keeps its face: its appearance is learnt from the unit while in sight, else from its creature ID (SetCreature), kept on the creature's record, and shown in the seat and owner tabs once the live portrait is gone (a few retries if it isn't known yet).
- [ ] 0.44.0 habitat scenes (Media\Scene_Habitat_Underwater / Shore / Desert / Snow / Swamp / Cave): a card's scene follows where the creature lives before its type: words at the start of a word in its name or family (shark, crab, murloc, naga, makrura -> Underwater; pirate, privateer, crocolisk -> Shore; frost, yeti -> Snow; sand, scorpid, silithid -> Desert; kobold, trogg, tunnel -> Cave; bog, mire, ooze -> Swamp), else its home zone (Tanaris, Silithus, Desolace, Badlands, Thousand Needles desert; Winterspring, Dun Morogh, Alterac snow; Swamp of Sorrows, Dustwallow, Wetlands swamp); else the type scene as before. Companions by species; heroes keep their capital.
- [ ] 0.44.2 end-of-match sounds: quest complete (win), quest failed (loss), quest accepted (draw), stopped by 2.8 s. Forfeit button (bottom right, practice and against players; confirm first): a loss for you; your opponent sees "X forfeits the match" and the win is theirs.
- [ ] 0.44.3 favourites wear a ruby heart (Media\Badge_Favorite) on the Creatures page button, in the creature list and on the card. Settings: a search box over the page list; every page is built the first time you search, and every heading, option and its tip is indexed; results (option and page) replace the list, and clicking one opens its page scrolled to it with the row flashing gold.
- [ ] 0.44.4 fix: spell effects (frost on a trap, Banish, Execute ...) were drawn on the window itself, under the card frames, so they never showed; they're on their own layer above the cards now. Creatures page tier filter wide enough for "Legendary Hunter".
- [ ] 0.45.0 Freezing Trap rule: the card played onto a trap is frozen solid: nobody's card, takes nothing, can't be taken or targeted, its square out of the game (8 cards count, so 4-4 draws can happen); Reincarnation still saves it. Look: frost over the card (Media\FX_FrozenCard, added as light), ice round the creature's feet (Media\Mark_IceShackles), the model paused and lit cold blue, ice-blue owner tab with no face or gems. The practice gambler hides its trap beside its own cards. PvP protocol 7.
- [ ] 0.45.1 spell cards carry a short rules line (WL.ABILITIES[..].short); the full rules show in a tooltip beside the close look and on the class picker. The shrink-to-fit now measures with a set width (it measured before layout and didn't shrink).
- [ ] 0.42.2 companion cards: the pet that's out is drawn from the unit itself (model), and its appearance is learnt (a near-invisible on-screen model read back while it loads, or the card's own model) and kept for when it's dismissed and for the other player's screen; its level follows UNIT_LEVEL / UNIT_PET; right-click the pet again: "Discard its Wild Gambit card" (confirm; kills together are lost). Levels: the hero card is rebuilt from your level and Master Hunter count every time the pick table opens; a companion's level and kills update as it levels and fights.
- [ ] 0.45.4 flights offer a game, not just Gem Match: Wild Gambit (its logo as the button), Murloc Tac Toe and Gem Match side by side, one recommended each flight (a different one from last time, glowing gold, named in the prompt). In the prompt at the top of the screen and on its own line in the talking-portrait panel.
- [ ] 0.46.0 a three-step flow. 1) Who will you play? (the lobby on the felt): Practice (the creature near you, or the best your Almanac knows; "Someone else" picks again), Challenge a player (name box, My target), Find a match (search clock on the tile); what you played last glows; your practice and player records; a first-time tip (three lines, Got it). 2) Prepare: the opponent already in the seat; the ten cards with "...or let fate decide" under them; Play as with your spell shown as its card (hover: full rules); Back, and Begin / Ready (greyed until a card is picked or fate chosen); against a player the line says waiting / accepted / they're ready. 3) The match; the result offers Play again (same opponent: back to step 2, or a new challenge) and New opponent (step 1). Challengers and match-made players now press Ready when they've chosen (no more sending the card the moment the other side accepts). Portrait "Play Wild Gambit" and accepting a challenge go straight to step 2. Creatures page: the favourite heart moved to the top left of the card box.
- [ ] 0.46.2 practice difficulty: Easy (misses the best move about half the time, ignores what your hand could do, uses its spell less, and its two strongest cards play a tier lower), Normal (the default, a little gentler than before) and Hard (the old near-perfect play). Set on the Practice tile (Difficulty: X >) or in Settings, Wild Gambit, Practice difficulty. The hidden chosen card now looks stealthed instead of the Shadowmeld icon: the model shimmers half-seen under a drifting haze over the art window (spikes stay readable); uses Media\FX_Stealth when that art arrives, a tinted glow until then.
- [ ] 0.46.3 prepare screen: the Play as row and "...or let fate decide" moved down clear of the lower cards; a hovered pick card grows less (1.7x, was 2.4x); the elite/rare plate dragons no longer show on the painted frames (they read as stray rings on the narrow name panel).
- [ ] 0.46.4 lobby: the Challenge and Find a match icons (and Practice's question mark) zoomed in so their square edges stay inside the round frames.
- [ ] 0.46.5 the hidden card is unmistakable: a pulsing violet stealth outline round the whole card, its frame cloaked a dark violet (spikes and number stay bright), and a hooded-eye badge at the bottom left of the art (an eye icon until Media\Badge_Hidden is painted), on top of the shimmer and haze. The haze now always uses the placeholder until FX_Stealth arrives (a missing file would have drawn nothing).
- [ ] 0.46.6 the close look at a hovered card in a match is 35% smaller (1.56x, was 2.4x).
- [ ] 0.46.7 hidden card art: Media\Badge_Hidden (the hooded figure with violet eyes, replacing the eye icon) and Media\FX_Stealth (violet smoke on black) in two layers that rise and fade in turn across the art window; choosing a card on the Prepare screen plays the rogue Stealth sound.
- [ ] 0.46.8 the blocked-action record keeps the latest 30 (it had filled with the old map-pin blocks of 0.17.6 and stopped recording), so a new "blocked from an action" popup can be traced from SavedVariables.
- [ ] 0.46.9 hands size themselves: each card is as big as its row allows with its spikes clear of its neighbours (six in hand about 0.69, five 0.83), never wider, spikes and all, than the plank (0.88 at most); as cards leave, the rest spread out and grow; the flight to the board starts from the card's current size. The hidden card's hooded badge moved down onto the band under the art.
- [ ] 0.46.10 the hidden card loses its violet outline (the cloaked frame, badge, smoke and shimmer stay).
- [ ] 0.47.0 How to play: a guided match against The Gambit Tutor (15 steps on a parchment note over the board's bottom row, a gold glow on what it talks about). Your hand, spikes, your hidden card, your spell; the Tutor plays first (scripted), you capture its card (6 against 1), it takes yours back (7 against 2), you win it back (5 against 3); only the asked-for card and square work until then, and your spell waits. Then "Play on": the rest of the match against an easy Tutor that casts no spell. Not counted in your record ("Tutorial complete!"). Offered once in the lobby (Play the tutorial / Got it, for everyone, old players included), then a How to play button under the record; /aa gambit tutorial. Skip the tutorial any time.
- [ ] 0.47.1 the close look at your hidden card keeps its stealth look (smoke, shimmer, frame tint, hooded badge).
- [ ] 0.48.0 the players' header dressed: a carved nameplate (Media\Header_Nameplate, mirrored for the opponent) from each portrait towards the vs, the name along it over an inlay of the class colour, the score on a bronze coin (Header_ScoreCoin) in its round end, and a gold arrow (Header_TurnGem) at its far end nudging towards the board on that player's turn.
- [ ] 0.48.2 the hidden card's badge moved left to the frame's edge.
- [ ] 0.48.3 the turn arrow points back along the nameplate at the name whose turn it is (it pointed away).
- [ ] 0.49.0 holiday boards: Hallow's End (Media\Board_HallowsEnd: pumpkins, skull, bat and cat, ember runes) and the Feast of Winter Veil (Board_WinterVeil: yetis, reindeer, holly, frost runes), in the Board picker; with "Holiday boards" on (the default) the board dresses for the season by itself during Hallow's End (18 Oct - 1 Nov) and Winter Veil (16 Dec - 2 Jan), whichever board you picked.
- [ ] 0.49.1 fix: "AzerothAlmanac has been blocked from an action" (SpellStopCasting / SpellStopTargeting, on Escape and logout). Cause: QoL/WildGambit.lua reassigned the game's StaticPopupDialogs table ("StaticPopupDialogs = StaticPopupDialogs or {}", added in 0.42.2 and 0.44.2), which taints it; the game menu then refuses its own protected calls. Both lines removed; only our keys are added to the table. Traced from the blocked-action log (db.diag).
- [ ] 0.50.0 player matches (first real 1v1 test), protocol 8 (both players need 0.50.0):
  - The opponent's portrait is never a card any more (it was their first card: their hidden one). Their live portrait when they're in sight (target, focus, group, nameplate), else their race's portrait (race and sex now travel with the setup message). Same on the cards' owner clasp.
  - Whose turn: a warm glow round that player's nameplate (with the arrow). Nameplates taller; the score on a bigger bronze coin over the frames, outlined.
  - A card taking several lunges clearly at each in turn (bigger lunge, a little slower).
  - Pick Pocket: the hint says "click one of your cards on the board" (a click in the hand no longer selects a hand card while choosing a target); the status line is short enough not to be cut off.
  - In combat the game pauses for both players (P|gid|1/0); the practice gambler waits too. The window tucks into a small bar (Settings, Wild Gambit, In combat: dock top / left / right, float, or leave open) and comes back when combat ends. A "-" button on the window tucks it away by hand (floating, movable); click the bar to come back.
  - The "forfeits" at Ready: a game the other screen called off (a card it rejected, or out of step) now says so on both screens and isn't counted. The creature level check against the database is gone (WoW Forever's levels don't always match it; it rejected cards on one screen only). A first move that arrives before this screen has begun is kept and played.
  - Grey (Poor) cards keep their scene in colour.
  - Settings: the practice difficulty, table, board, holiday boards and card back pickers now change the Wild Gambit settings (they were writing to the Gem Match settings).
- [ ] 0.51.0 Wild Gambit:
  - Opponent in combat: a note over the board (they're in combat, the game waits) with "Tuck it away" (into the bar, docked as set) or "Wait here"; when they're back, the table returns if it was tucked away for them, with a ready-check chime and a line in chat.
  - Shuffle on the pick screen (above the first card): the cards are swept into the deck, riffled and dealt again one by one, turning over as they land (paper and page sounds). You and your companions always come back; the rest are drawn at random (favourites a little likelier). The picked card stays picked if it comes back.
  - Let fate decide is a die between Back and Begin (Interface\Icons\INV_Misc_Dice_01 in a gold ring): it glows on hover, pulses and rocks while fate has the choice, with a dice sound. Fate now picks your class too (the class picker and spell card grey out; a class or card clicked takes the choice back).
- [ ] 0.51.1 the turn glow round the nameplate is twice as strong (two glow layers) and reaches twice as far.
- [ ] 0.52.0 header: the score coin sits inside the nameplate's round end (smaller, font 19) and the spell and portrait move out 6, so the plate starts clear of the portrait frame.
- [ ] 0.52.0 shuffle: the pick table always opens face down and shuffles in front of you (gathered, riffled twice in two halves, dealt one by one face up); "Shuffling the deck..." and a glow under the deck while it runs; Begin waits for the deal. Refreshes while open don't reshuffle.

## 2. Discovery recorder

- [ ] Events to verify on this client: `COMBAT_LOG_EVENT_UNFILTERED`, `UNIT_SPELLCAST_*`, `NAME_PLATE_UNIT_ADDED`, `PLAYER_TARGET_CHANGED`, `UPDATE_MOUSEOVER_UNIT`, `LOOT_READY`/`LOOT_OPENED`, `CHAT_MSG_LOOT`, `BAG_UPDATE_DELAYED`, `QUEST_DETAIL`/`QUEST_ACCEPTED`/`QUEST_TURNED_IN`, `GOSSIP_SHOW`, `MERCHANT_SHOW`/`MERCHANT_UPDATE`, `TRAINER_SHOW`/`TRAINER_UPDATE`, `TRADE_SKILL_SHOW`, `TAXIMAP_OPENED`, `ZONE_CHANGED*`, `ENCOUNTER_START`/`ENCOUNTER_END`, `PLAYER_ENTERING_WORLD`. Read every value through `ns.Readable`.

## 4. Items (phase 4 built 2026-10-04, version 0.4.0)

- [ ] Verify in game.

## 5. Merchants (phase 4 built 2026-10-04, version 0.4.0)

- [ ] Verify in game.

## 6. Quests (phase 5 built 2026-10-04, version 0.5.0)

- [ ] Recorder `Modules\Quests.lua`: offered (`QUEST_DETAIL`: title, description, objectives, rewards, choices, money, XP, giver NPC / object / item with position), progress (`QUEST_PROGRESS`: text, items to bring, ender), completion (`QUEST_COMPLETE`: text, ender), handed in (`QUEST_TURNED_IN`: done, times, level, journal "Completed: ..."). Quest log scan (heading, level, objectives; description of quests taken before install by briefly selecting them). Abandoned = gone from the log and not flagged completed for 3 s.
- [ ] Quests each character finished before install (`C_QuestLog.GetAllCompletedQuestIDs`), titles from the game (`GetTitleForQuestID`, `RequestLoadQuestByID` + `QUEST_DATA_LOAD_RESULT`), quiet, marked "done before the Almanac began".
- [ ] Per character: `chars[key].q[questID] = { s = o/a/d/x, t, c, lv }`. Quest givers and enders kept quietly as `found.npc` / `found.object` (groundwork for section 10).
- [ ] Chains: a quest offered within 60 s of a turn-in is linked when the database says it follows; for quests the database doesn't know (Forever's own), when the same NPC offers it within 20 s.
- [ ] Hidden database `Data\Quests.lua` (tools\build_quests.py, VMaNGOS, 4,433 quests, 240 KB): level, min level, zone, starters, enders, follow-ups, creatures / objects / items asked for, race and class masks. No text. Reveals: the ender's name once a character has taken it and you've met them; creatures it asks for that are in your Bestiary (others counted); follow-ups only after a character completes it (count + "X may have more for you" when you've met the giver), filtered to the playing character's race and class.
- [ ] Quests page: list by quest log heading (collapsible), status icons (done check, ?, !, abandoned), difficulty colours, filter (all / in log / done by this character / not done / offered / abandoned), search (title, objectives, giver). Parchment detail like the quest log: objectives, description, rewards (reward slots), progress and completion text, quest givers (click = waypoint), what it asks for (click = Bestiary / Items), the story (before / after), your characters.
- [ ] Cross-links: Bestiary "Wanted for quests", Items "Quest rewards" as clickable slots + "Wanted for quests", Characters "Quests done". Toast "New quest found" (option).

## 7. Zones and exploration (phase 6 built 2026-10-04, version 0.6.0)

- [ ] Exploration: the game's "Discovered X: N experience gained" message (`ERR_ZONE_EXPLORED_XP` / `ERR_ZONE_EXPLORED`) records the place for that character (`chars[key].explored[id] = { t, xp }`), creating the place if the message comes first. Map areas uncovered kept per character (`chars[key].mapAreas[map]`).
- [ ] Zone page: the zone's own map drawn from the game's map art (`C_Map.GetMapArtLayers` / `GetMapArtLayerTextures` base tiles + `C_MapExplorationInfo.GetExploredMapTextures` overlays for the character you're playing, laid out like the world map's exploration pins), pins for merchants (vendor icon, click = Merchants) and quest givers (!) met there, and an arrow where you stand. Then General (continent, creature levels met, first discovered, visits), places found (with "explored, N experience"), creatures (click = Bestiary), merchants, quests, and each character's exploration.
- [ ] Place page: explored by (date, experience), merchants and quests offered there.
- [ ] Bestiary "Where" zones are slots that open the zone in Places. Detail panes keep their scroll position when the page refreshes.

## 8. Dungeons and raids (phase 8 built 2026-10-04, version 0.9.0)

- [ ] Recorder `Modules\Dungeons.lua`: runs per character (entering to leaving: visits, time inside, last visit; journal "Deadmines: 4 bosses in 38 min"; quickest run with a kill), the floors' maps (uiMapID + name), bosses from the game's `ENCOUNTER_START` / `ENCOUNTER_END` (kills, wipes, NPC from boss1, where met) and, for bosses without encounters, from the Bestiary's kills of NPCs the records list as that dungeon's bosses (`ns:Fire("KILL")`, new). Dungeon floors no longer recorded as zones.
- [ ] Hidden database `Data\Dungeons.lua` (tools\build_dungeons.py, from Plus Everything's AtlasLoot Revival data, MIT, `Licenses\AtlasLootRevival-LICENSE.txt`; Forever's new dungeons by boss name): map ID, levels, entrance zone, raid, bosses (NPC, kind, loot with chances). Wowhead-derived BossData not used.
- [ ] Dungeons page (replaces the empty Lore tab; lore will come into the Journal): dungeons and raids entered, by level; floors on the game's map art with a skull where each boss was met; General (kind, entrance, levels, first entered, visits, quickest run); bosses met (kills, wipes, tier; click = Bestiary) and a count of the rest; loot you've had from them and a count of what they carry; your characters' visits, boss kills, time inside. Places' dungeon entries open it.

## 9. Trainers: spells and recipes (phase 7 built 2026-10-04, version 0.7.0)

- [ ] `TRAINER_SHOW`: every service the trainer lists, with the filters cleared and put back (spell ID from `C_TooltipInfo.GetTrainerService`), name, rank, required level, required skill, cost, item made; "used" marks it learned for this character. Trainer recorded like a merchant (name, title, position, group, what it teaches); journal line and "New trainer met" toast. Groups: `class:<CLASS>`, `skill:<Profession>`, `other:<title>` (weapon masters, riding).
- [ ] Profession window (`TRADE_SKILL_SHOW` / `LIST_UPDATE` / `NEW_RECIPE_LEARNED`): learned recipes with reagents, item made, category, and the profession's skill level. Skills list (`GetSkillLineInfo`) keeps every character's profession levels. `LEARNED_SPELL_IN_TAB` marks new spells learned.
- [ ] Trainers page (one page for spells and recipes, to keep the side tabs fitting): groups by class and profession (yours first), an Overview per group (each character's profession skill bar in that profession's own bar art, or level and spells learned; trainers met; recipe items found in Items, by the item's recipe kind), then spells / recipes coloured as a trainer colours them for the character you're playing (green now, red not yet, grey learned). Spell page: requirements, cost (coins), makes, reagents (click = Items), taught by (click = waypoint), your characters' status.
- [ ] Rank details (0.7.1): each spell's own tooltip lines (mana, cast time, cooldown, range, description with its amounts) from `C_TooltipInfo.GetTrainerService` at the trainer (kept) or `GetSpellByID` (live); "All ranks" lists every rank trainers have shown, with level, cost and what each does.
- [ ] Items: "Made by" and "Reagent for" from recipes you've seen. Places: trainers in the zone (list and map pins).

## 10. NPCs and flight paths (built 2026-10-04, version 0.13.0)

- [ ] Townsfolk page (`UI\Pages\Townsfolk.lua`, side tab after Trainers): everyone met - townsfolk records, merchants, trainers and quest givers merged by NPC ID - listed under their Townsfolk group (Innkeepers, Flight masters, Warrior trainers ... Quest givers), with faces. Filter: everyone / trainers / services / vendors / quest givers / flight paths; search by name, title or place. Page: portrait, title, where (talked-to spot, else their database spawn near where you met them), who they serve, first met / also met by, links to their stock (Merchants), their training (Trainers), their flight path, quests they give and take in. Show on map (Places with their face pinned; Places:ShowZone takes a generic pin now) and Set waypoint.
- [ ] Flight paths (`Modules\Flights.lua`): every node on the flight map when it opens, per character (`known[char]`); the node you stand at gets your exact position and its flight master; others get their zone from the node name and a position converted from the flight map where the client can. New node learned = journal entry and a "New flight path" alert. Node page: zone, known by, flight master, flights timed from and to it (the travel helper's times).

## 11. Hidden database (build tools) (phase 3, creatures built 2026-10-04, version 0.3.0)

- [ ] Verify in game: tier reveals on the Bestiary page, the 1.8 MB file's load time.

## 12. Overview: the adventurer's journal (built 2026-10-04, version 0.14.0)

- [ ] Overview: the Journal page's home (right pane, Overview button in the header) rather than a new tab - each catalogue's count with "+n this session", research (creatures studied / mastered, kills, quests completed, gathering), the latest milestones, recent discoveries, and (account view) who was first to find things, per character.
- [ ] Journal: timeline grouped by day (Today / Yesterday / date, collapsible), filters by character, kind and zone, search.
- [ ] Milestones (`Modules\Milestones.lua`): firsts (first elite, rare, boss slain, mastery, dungeon, flight path, epic, catch, herb, vein, pelt, second character) and count series (creatures, mastered, kills, zones, places, dungeons, items, rare items, quests done, merchants, trainers, townsfolk, flight paths, herbs, veins, catches, pelts, characters). Earned once per account with character and date; a toast (orange, loot-toast style) and a journal entry. Milestones already met on first run are recorded quietly ("before milestones").
- [ ] Per character view versus account view: the character filter switches the overview, milestones and timeline.

## 13. Gathering and fishing (built 2026-10-04, version 0.14.0)

- [ ] Nodes (`Modules\Gathering.lua`): herbs, veins, chests and other objects by name (object ID from the loot source GUID, named from the hidden item database), kind from the gathering cast, where (zone counts and spots), your skill when gathered, what came out (times and quantity).
- [ ] Fishing per zone: catches, your fishing skill, pools fished (pool name from the loot source).
- [ ] Research tiers by times gathered: Studied (5) reveals everything a node can hold from the Classic records (greyed until found), Mastered (15) adds the Classic chances. Tier-up toasts.
- [ ] Gathering page (`UI\Pages\Gathering.lua`, side tab after Places): Herbs, Ore and stone, Chests and objects, Fishing, Skinning; Show on map pins every spot in Places (Places pins take a list of spots now).
- [ ] 0.40.1 ranks: Sighted (seen, never gathered), Apprentice 1, Journeyman 5 (everything it can hold), Expert 15 (how likely each is), Artisan 50, Master 200; the creature tiers' colours and badges (Apprentice wears the profession's icon); the blue skills bar like a creature's ("9 / 15 · 6 to Expert", rolling on past Master); toasts "Expert Miner", "Journeyman Herbalist", "Artisan Angler" (chests: the rank alone). Tier counts for creatures and gathering are fixed in code (Bestiary.TIER_KILLS, Gathering.AT); Settings > Research tiers only lists them, and old saved tier settings are dropped (Store migration 4).

## 20. World events (added 2026-10-03)

- [ ] How to read the active event on this client (calendar API) – to check.

## 22. Probe 0.3 – world checks (2026-10-03)

- [ ] Gossip text and options, quest text (offer / progress / completion), books (`ITEM_TEXT_READY`).
- [ ] Merchant stock (price, limited quantity, alternate costs) and trainer services (name, rank, level, cost).
- [ ] Profession window recipes, flight map nodes, zone and subzone changes with map exploration functions.
- [ ] Factions list, interaction windows (inn, bank, mailbox, spirit healer ...), level-ups, deaths (and the damage meter's Deaths view).
- [ ] Loot sources by kind: creatures, objects (herbs, ore, chests), items (containers), fishing; item set IDs.
- [ ] Creature 3D model by NPC ID with the creature present (`/aap model`) and gone (`/aap model2 <id>`).
- [ ] A real interrupt (Kick / Pummel / Earth Shock) in the damage meter's Interrupts view.

## 23. Quality-of-life helpers and the settings window (built 2026-10-04, version 0.10.0)

- [ ] Works in game as described in this section of `docs/DESIGN.md`.

## 24. My Characters look across the Almanac (built 2026-10-04, version 0.10.1)

- [ ] Works in game as described in this section of `docs/DESIGN.md`.

## 25. Townsfolk on the world map (built 2026-10-04, version 0.11.0)

- [ ] Works in game as described in this section of `docs/DESIGN.md`.

## 26. Toast tiers (built 2026-10-04, version 0.15.0)

- [ ] Every alert has a tier in the item-quality colours: Common (white) routine finds (places, creatures, merchants, quests, nodes, fishing waters); Uncommon (green) zones, trainers, flight paths, elites, Studied, level-ups; Rare (blue) dungeons, rare creatures, bosses met, Mastered, every 10th level; Epic (purple) rare elites, "first" milestones; Legendary (orange) level 60, world bosses. Milestone series climb from Uncommon (first step) to Legendary (last step). Items keep their own quality.
- [ ] The tier sets the icon border and name colour, the frame (LootToast-LessAwesome below Rare), the flash strength, the sound (none / chime / quest complete / epic fanfare / legendary) and time on screen (3 s to 6 s).
- [ ] Common finds within 1.5 s merge into one alert ("Goldshire and 5 more").
- [ ] Settings (Discovery alerts): show alerts for (everything ... legendary only; below it the journal only), sound for (tier). /aa toast and the Test button show one of each tier.

## 27. Gathering nodes on the maps (built 2026-10-04, version 0.16.0)

- [ ] Sighted nodes: the soft interact target (what the gathering highlight sparkles) is recorded as sighted with your position, even when you can't gather it; quest objects and non-nodes left out.
- [ ] `Modules\NodePins.lua`: every gathered and sighted spot on the world map (map canvas provider, herb button left of the townsfolk spyglass: left-click show / hide, right-click settings) and on the minimap (placed from your world position; zoom, indoors / outdoors and rotating minimap). Pins: the node's main item in a rim by kind (green herb, copper ore, gold chest); sighted-only dimmer and greyed. Hover: node, times gathered / sighted; click: waypoint; shift-click: Gathering page.
- [ ] Settings (Gathering page): world map, minimap, herbs / ore / chests, sighted spots, pin sizes.

## 29. Spell ranks (2026-10-04, version 0.17.0)

- [ ] Plus Everything's Spell Ranker ported (`QoL\SpellRanker.lua`): action buttons (spells and macros) on an older rank than the highest known glow gold with a green arrow; tooltip line "Rank n available". "Check action bars" button at the top of the spellbook (modern PlayerSpellsFrame or classic SpellBookFrame; shift-click also updates); checks on opening the book and after learning a new rank. /aa ranks, /aa rankignore <spell>.
- [ ] New: training a new rank replaces the older rank on your bars (spell buttons only, macros left alone; out of combat, waits for combat to end; waits while something is on the cursor). Settings page Spell Ranks (Characters): auto-replace, check after learning, check on opening, Check now / Update all now.

## 30. Gathering toggle on the minimap (2026-10-04, version 0.17.1)

- [ ] Herb button on the minimap's rim, styled like the Almanac's minimap button (tracking border, Trade_Herbalism icon, greyed when off). Left-click shows / hides gathering pins on the minimap, right-click opens the Gathering settings, drag moves it around the edge (`nodes.mmPos`). Tooltip shows how many pins are nearby. Setting "Herb button on the minimap" (`nodes.mmButton`); `/aa nodes` toggles the minimap pins. Both map buttons stay in sync with the settings.
- [ ] 0.17.2: in game the button was not visible; at a fixed 225° it sat under the Almanac's button (moved to ~235°). Now first placed 55° clockwise of wherever the Almanac button is, drawn one level above it, `/aa nodes button` resets it, and a failure to build it prints in chat.

## 32. Dressing room on Ctrl-click (2026-10-04, version 0.17.3)

- [ ] Shared helpers in `UI\Widgets.lua`: `W.ItemModifiedClick(item)` (the game's DRESSUP binding, Ctrl by default: `DressUpItemLink` for wearable items; CHATLINK / Shift: chat link, only swallowing the click when a chat box took it), `W.IsDressable(item)`, `W.ItemCursor(frame, getItem)` (the inspect magnifier while Ctrl is held over a wearable, follows `MODIFIER_STATE_CHANGED`).
- [ ] Used by every item slot (loot, rewards, merchant stock, gathering, trainers, journal blocks ...; runs before the slot's own click, so Ctrl-click no longer opens the Items page), the Items list rows and detail icon, Journal item entries, and lists via `W.List{ itemOf = fn }`. My Characters, bag / bank and the vendor window already use the game's `HandleModifiedItemClick`.

## 33. My Characters profession bars (2026-10-04, version 0.17.4)

- [ ] The gold bars on the Professions tab (and the generic row bar) replaced with the character sheet Skills window's rank bar: `common-stat-bar-BG` frame cut into left / middle / right from the atlas coordinates (10 source px caps), `common-stat-bar-blue` fill inset a sixth of the height and cropped by tex coords to the rank (not squashed), count in white GameFontHighlight centred. Fallback: dark box + blue status bar. Helper `SkillBar(parent, height)` in `QoL\InventoryWindow.lua`.

## 35. World map pins not showing (2026-10-04, version 0.17.5 → 0.17.6) (verified in game 2026-10-04)

- [ ] Likely cause: the XML pin templates name `AzerothAlmanacNodePinMixin` / `AzerothAlmanacTownsfolkPinMixin`, which were only created at login, after the XML loaded. Both mixins now exist from file load and get the map's pin methods mixed in later. Townsfolk pins (never confirmed in game) use the same fix.
- [ ] **0.17.7:** with pins drawing, combat spammed "the game blocked Frame:SetPassThroughButtons()": the map canvas sets mouse pass-through on each pin it places, which is protected in combat. Both pin mixins now override `SetPassThroughButtons` / `SetPropagateMouseClicks` / `SetPropagateMouseMotion` with no-ops (the HandyNotes / TomTom fix; our pins hand the mouse to a child button). The blocked-action warning now prints once per function per session (still recorded in `AzerothAlmanacDB.diag`).
- [x] (retired: the tool was removed in 0.69.0) The node provider's refresh is now caught: errors are kept and shown by `/aa maptest` with the spot / pin counts for the open map (records, asked for, actually on the map) and the townsfolk pin count.

## 36. Chest icon (2026-10-04, version 0.17.8)

- [ ] Chests and objects use icon file 132594 (picked in game with `/aa whatis` from the macro icon picker) for the Gathering category, its list rows and portrait, and map / minimap pins with no loot icon yet (INV_Box_02 kept as fallback).
- [ ] 0.17.9: Battered Chest showed Ice Cold Milk (its most common drop). Chests and objects that give more than one kind of item now always use the chest icon (page portrait, list row, Show on map pin, world map / minimap pins); one-item objects (Farm Chicken Egg) still show their item.

## 37. My Characters merged into Characters (2026-10-04, version 0.18.0)

- [ ] The separate My Characters window is gone; the Almanac's Characters page holds both.
  - **List:** 50 px rows: portrait (yours from the game's 2D portrait, the others' class emblem) in a class-coloured ring with the Alliance / Horde banner, name and level ("(you)"), race / class / zone, gold, last played, rested %. Right-click: hide / show, remove saved data (removes the Almanac record too). "Show hidden characters" under the list.
  - **Page header:** search across every character's items (bags, bank, gear, mail, auctions) and account gold.
  - **Name plate:** My Characters' header (live 3D model for you, class emblem for others, faction banner; name, class line; chips in two rows: gold + rest, last location (click: world map there) + hearthstone; data freshness top right; XP / rested bar along the bottom with the login checks on hover). Average item level under the freshness on the Gear tab.
  - **Tabs** in a strip between the plate and the body, the Settings panel's tab art (`Options_Tab_*` / `Options_Tab_Active_*`) with a game icon each: Story (the page's old content: general, first to discover, levels), Gear, Bags, Bank, Auctions (count), Professions. Mail left out as asked (still recorded, and found by search).
- [ ] 0.18.1: error on first open ("attempt to index upvalue 'invScroll'"): the search box fired a change while the page was still being built, so Refresh ran before the tabs and inventory scroll existed. Refresh now waits for Build to finish, and the search only redraws when its text really changes.
- [ ] 0.18.2: the page still came up empty: Build stopped at the tab strip because `W.Detail` never exposed its scroll frame (`detail.scroll` was nil). Now `holder.scroll` is set.

## 38. Dark panel background (2026-10-04, version 0.18.3)

- [ ] Every plain dark panel (`W.Inset`, and the QoL windows' `ns.NativeInset`) is filled with the profession window's recipe list background (`Professions-background-summarylist`, falling back to the auction house's `auctionhouse-background-summarylist`, else the inset's own). Panels with a painting show it on top. If the art doesn't appear, hover the recipe list background in the profession window and run `/aa whatis` for its real name.

## 39. Best vendor reward at quest turn-in (2026-10-04, version 0.18.4)

- [ ] At a quest turn-in with two or more reward choices, the choice that sells to a vendor for the most (sell price x count) gets a gold coin (`Coin-Gold`, else the money frame's gold icon) in the bottom right of its icon; ties all get one. Item info still loading: checks again a moment later. Cleared when the quest frame moves on or closes, and never left on the map's quest details (same buttons). Part of the Merchant helper (`QoL\Merchant.lua`), setting Merchants > Quest turn-ins (`merchant.bestReward`, on by default).

## 40. Gathering icon (2026-10-04, version 0.18.5)

- [ ] Gathering uses icon file 237271 (picked with `/aa whatis` in the macro icon picker): the Gathering side tab and page portrait, its Settings page, gathering discoveries in the journal and toasts, and the herb buttons on the world map and minimap. The Herbs category itself keeps Trade_Herbalism.

## 41. Items icon (2026-10-04, version 0.18.6)

- [ ] Items use icon file 515958 (picked with `/aa whatis` on the macro window's selected icon): the Items side tab and page portrait, and item discoveries in the journal, toasts and wherever the item kind icon shows.

## 42. Dungeons icon (2026-10-04, version 0.18.7)

- [ ] Dungeons use icon file 655958 (picked with `/aa whatis`): the Dungeons side tab and page portrait (the page takes the dungeon kind's icon), dungeon discoveries in the journal and toasts.

## 43. Bestiary icon (2026-10-04, version 0.18.8)

- [ ] The Bestiary uses icon file 656556 (picked with `/aa whatis`): its side tab and page portrait (the page takes the creature kind's icon), creature discoveries in the journal and toasts, and the stand-in face for a creature the game can't draw.

## 44. Quests icon (2026-10-04, version 0.18.9)

- [ ] Quests use icon file 979575 (picked with `/aa whatis`): the Quests side tab and page portrait, quest discoveries in the journal and toasts.

## 45. Characters tab shows your portrait (2026-10-04, version 0.19.0)

- [ ] The Characters side tab and the window portrait on that page show the character you're playing (the game's own portrait, `SetPortraitTexture`), kept current on `UNIT_PORTRAIT_UPDATE` and after loading screens. Any page can ask for this with `portraitUnit` in its definition. The character kind icon stays as it was for the journal and toasts.

## 46. Chest icon, second pick (2026-10-04, version 0.19.1)

- [ ] Chests and objects now use icon file 1450989 (picked with `/aa whatis`) instead of 132594, everywhere section 36 / 0.17.9 put the chest icon (Gathering category, list rows, portrait, Show on map pin, world map / minimap pins). 132594 and INV_Box_02 stay as fallbacks.

## 47. Mastered icon (2026-10-04, version 0.19.2)

- [ ] The Mastered research tier uses icon file 4238797 (picked with `/aa whatis`; the old 4622480 stays as fallback): tier badges, tier filter buttons and bar marks in the Bestiary and Gathering, tooltip lines, tier toasts.

## 48. Places icon (2026-10-04, version 0.19.3)

- [ ] Places use icon file 4624629 (picked with `/aa whatis`): the Places side tab and page portrait (the page takes the zone kind's icon), zone rows and zone discoveries in the journal, toasts and the minimap menu.

## 49. Townsfolk icon (2026-10-04, version 0.19.4)

- [ ] Townsfolk use icon file 8197123 (picked with `/aa whatis`): the Townsfolk side tab and page portrait, its Settings page, the button at the top right of the world map, townsfolk discoveries in the journal and toasts, and townsfolk milestones.

## 50. Skinning by what you skinned (2026-10-04, version 0.19.5)

- [ ] The Gathering page's Skinning group lists the skinned items (leather, hides, scraps: item icon, quality colour, how many skins gave it) instead of creatures. Search also finds an item by a creature it came from.
- [ ] An item's page: kind, times skinned, how many creatures, first found (from the item record); **Came from**: each creature with its research tier, "n of m skins" and, once that creature is Mastered, its Classic chance; click opens it in the Bestiary. **Where**: zones where those creatures were killed (creature names listed); click / Show on map pins every kill spot in Places, each named for its creature. Link to the item in Items.

## 51. Page order, Townsfolk renamed People (2026-10-04, version 0.19.6)

- [ ] Side tabs in this order: Journal, Characters, Bestiary, Items, Quests, Gathering, Places, Dungeons (not in the list given; placed after Places), People, Trainers, Merchants.
- [ ] Townsfolk is called **People** everywhere the player sees it (page and tab, settings page, world map button and its menu, journal filter and links, milestones "Met 25 people", chat help). Internal keys stay `townsfolk` so saved data and settings carry over; `/aa people` works alongside `/aa townsfolk` / `/aa tf`.

## 52. Recipe-list row highlights (2026-10-04, version 0.19.7)

- [ ] Every list row (all page lists via `W.List`, and the Settings sidebar) uses the profession window's recipe list look: grey glow under the mouse (`Professions_Recipe_Hover`, captured with `/aa whatis`, file 4417031) and the gold bar on the selected entry (`Professions_Recipe_Active`, name expected, not captured; flat gold fill if missing). Headings show no row glow. Helpers `W.RowHover`, `W.RowSelected`.

## 53. Quests list in the quest log's look (2026-10-04, version 0.19.8)

- [ ] The Quests page list now draws its own rows (`QuestRow` in `UI\Pages\Quests.lua`): headings in the quest log's gold-edged box (`common-button-list-collapseExpand`, 3-sliced by the new `W.Slice3` so the ends don't stretch) with large light text, a gold - / + and the count; quests as "[18] Reading Room" in the difficulty colour, quest log title font (GameFontNormalMed2), the log's yellow glow (`QuestLog-quest-glow-yellow`, captured) under the mouse and on the quest being read. Rows 30 px.
- [ ] 0.19.9 polish from a side-by-side with the quest log: headings were blank (the heading box frame drew over the row's text; now box, then words on a layer above); everything scaled down (quest titles GameFontNormal, headings GameFontHighlightMedium, rows 24 px, no spacer rows before headings: `W.List{ spacers = false }`); icons on the log's round button `UI-QuestPoi-QuestNumber` (captured) with "?" when ready to turn in (C_QuestLog.IsComplete), "..." in progress, the log's yellow tick `QuestLog-icon-checkmark-yellow` for done, "!" offered, red cross abandoned.

## 54. Quest log look on more lists (2026-10-04, version 0.20.0)

- [ ] `W.List{ style = "log" }` gives any list the Quests page's Map & Quest Log look (shared in `DefaultRow`): gold-edged heading boxes (3-sliced `common-button-list-collapseExpand`) with light GameFontHighlightMedium text as written and a gold - / +, entries in the quest titles' font, `QuestLog-quest-glow-yellow` on hover (soft) and selection (full), no spacer rows, the box on its own layer under the row's words and icons. Used by Merchants, Trainers, People, Places, Dungeons and Gathering (rows 24 px). Other lists keep the recipe-list look (section 52).

## 55. Almanac and Journal icon (2026-10-04, version 0.20.1)

- [ ] The Almanac's own icon is now file 133742 (picked with `/aa whatis`): `ns.ICON` (minimap button, its menu title, the addon compartment, the window portrait fallback, toasts without their own icon), the AddOns list (`## IconTexture`), the Journal side tab / portrait, the Journal entry in the minimap menu, the General settings page.

## 56. Taller window (2026-10-04, version 0.20.2)

- [ ] The Almanac window is 680 px tall (was 580), so the Characters page's Gear tab (paper doll rows tightened to SLOT + 5, about 400 px) and Professions tab fit without a scroll bar (body area about 420 px). The side tabs still shrink to fit if there are many. The window stays clamped to the screen and follows the Scale setting.

## 57. Gear tab: class emblem for other characters (2026-10-04, version 0.20.3)

- [ ] The middle of the Characters page's Gear tab shows the class emblem (round, 160 px, as on their portraits) for characters you're not playing, instead of the race portrait / custom-race model. Your own character keeps the live 3D model.

## 58. Item tooltip card on the Items page (2026-10-04, version 0.20.4)

- [ ] An item's page opens with its own tooltip card (a separate GameTooltip, `AzerothAlmanacItemCard`, so the mouse-over tooltip is untouched), laid into the page above General and scrolling with it; other addons' tooltip lines show on it too. Filled from the item link (or ID), refreshed with the page when item info arrives.

## 60. Talent Planner (2026-10-04, version 0.21.0)

- [ ] A **Planner** tab on the game's Talents window after Primary / Secondary (`/aa talents`, Settings > Talent Planner): any class, any level, click to add / right-click to remove, save / load / delete / follow builds, talentsforever.com links in and out, "My talents", Reset, **Stage in game** (adds the plan's points in order to your real talents; you check and press Apply Changes), level-up hint and glow on the next followed talent.
- [ ] Fixing Plus Everything's flaws (wrong placements, 185 talents not found when staging, text from outside the game): every class's tree is **read from the game** (yours from your config, others through the view loadout) and laid over the data (`TL.Merge`): each talent takes the game's row, column, ranks, prerequisite, node, entry, spell and icon, matched by name then place; game-only talents are added, data-only ones hidden. Staging uses the game's node IDs directly. Tooltips show the game's own trait tooltip (`SetTraitEntry`) when available, else the data's Forever text. Reads are saved per class (`qol.talentPlanner.trees`).
- [ ] Look from `/aa whatis` on the talent window (PlayerSpellsFrame.TalentsFrame.ButtonsParent): nodes with `talents-node-square-shadow`, icon, then `talents-node-square-locked` / `-gray` / `-green` / `-yellow` by state, `talents-sheen-node` on takeable nodes; arrows `talents-arrow-head-*` (and `talents-arrow-line-*` if present); node size, icon inset and spend-count font copied from a real node.

## 61. Quest page layout like the quest log (2026-10-04, version 0.21.1)

- [ ] A quest's page: parchment (title, objectives, Description, Progress, Completion), then the Almanac's own facts on the standard dark panel (new `{ "dark" }` block: the recipe-list background edge to edge with a bronze rule; Quest Givers, What it asks for, The Story, Your Characters, first found), then at the very bottom the quest log's brown reward band with only Rewards in it (no band when a quest has no rewards).
- [ ] Slots on quest pages use the quest log's reward box size everywhere: about 170 wide, 34 a row (they were half the page wide, 36 / 44 high).

## 62. Quest map at the top of the quest page (2026-10-04, version 0.21.2)

- [ ] The quest's zone map (the Almanac's ZoneMap: the game's map tiles and explored areas) heads the quest page: where it's turned in once it's in your log, else where it's given, else where you killed most of what it asks for. Pins: giver ("!"), who takes it in ("?"), skulls where you killed its targets (up to 30 per creature), you. Click a giver / ender pin for a waypoint, a skull for the creature.
- [ ] 0.21.3: most quests had no map: they were read from the quest log (taken before the Almanac, or never seen at the giver), so they have no giver / ender position (only 22 of the records do). The map now falls back to: people the quest names whom you've met (QuestDB starters / enders, their recorded positions, pinned as "!" / "?"), then the zone named by its quest log heading (`rec.cat`, matched to your discovered zones by name), then where you killed its targets.
- [ ] Framed like the quest log: dark backing, `QuestLog-frame` border (sliced; double bronze line if missing), `QuestLog-frame-filigree` on top, `QuestLog-frame-devider` between the map and the parchment (both from the quest log's own art, `/aa whatis` 2026-10-04).

## 63. Talent Planner: unspent counter and native node look (2026-10-04, version 0.21.4)

- [ ] "Unspent Talents" label with a large green number in a box at the top right of the Planner, like the native tab (grey at 0).
- [ ] Node states from /aa whatis: takeable = talents-node-square-green with the greenglow, part / fully ranked = green / yellow, out of points = gray, locked = locked; only the rank number shows.
- [ ] Prerequisite arrows: thin 2px lines (gold when met, dark otherwise) with talents-arrow-head-yellow / -locked heads. Tree headers: points in a small dark badge on the icon, name in the large white font.

## 64. Murloc Tac Toe (2026-10-04, version 0.22.0)

- [ ] New QoL/MurlocTacToe.lua: tic-tac-toe, Murlocs against Gnolls, against another player running Azeroth Almanac (hidden addon whispers, prefix AzAlmMTT, protocol 1: challenge / accept / decline / move with sequence numbers / resign / leave / rematch, plus a board resync if the two get out of step). Challenger plays Murlocs and moves first; sides swap on every rematch.
- [ ] Art: each side's 3D model on its player card (display 506 Murloc Flesheater, 175 Riverpaw Gnoll, both seen on Forever), the creatures' round faces as pieces in the talent window's circle rings (minimap ring fallback), shaman Restoration painting behind the board, dialog gold border, gold grid lines, drop-in animation, star / ping bursts, a winning line that draws itself, attack / cheer / dead animations on the cards.
- [ ] Sounds: the creatures' own voice files (murloc aggro A/B/C and the classic AggroOld on a win, gnoll aggro 1-3), ready check on a challenge, PvP victory / quest failed / water splash.
- [ ] Ways in: /aa mtt [name | target | practice], "Murloc Tac Toe" on player right-click menus (the game's Menu system, when present), the minimap menu, Settings > Fun > Murloc Tac Toe. Popup for incoming challenges (30 s); offline players detected from the system message; Resign becomes "Leave (no penalty)" after the other player is quiet for 60 s on their turn.
- [ ] Records per opponent (W / L / D), a title from total wins (Tadpole, Mudfin, Tidehunter, Coral Champion, King of the Shoals; "Undefeated" with no losses), practice record kept apart. Settings: accept challenges, only from friends / guild / group, menu entry, sounds, erase records.
- [ ] 0.22.1: first live test, the challenge got no answer (and "the game blocked UNKNOWN() while meeting townsfolk"). Added `/aa mtt ping Name` (asks the other Almanac to answer with its version and whether it takes challenges), `/aa mtt debug` (prints every message sent / received), and a chat warning when the game refuses to send (SendAddonMessage result code). Townsfolk: CheckInteractDistance no longer called in combat (restricted there).
- [ ] 0.22.2: the game writes an offline Name-Realm as "Name Realm" in its "No player named" message, so offline players weren't caught and the challenge sat "waiting" (blocking new ones). Now matched without spaces / hyphens; a new challenge also replaces one still waiting. Realm part capitalised. (The "PingZipporah" challenge came from 0.22.0 still being loaded: no /reload after the update.)
- [ ] 0.22.3: `/aa version` prints the loaded version.
- [ ] 0.22.4: live test got stuck: the game started on the accepting side but the challenger never saw the accept. Cause: Forever surnames ("Zipporah Olaris", typed "Zipporah-Olaris"): the Almanac squashed spaces and added a realm, so the sender name never matched the opponent. Names are now sent exactly as given and compared loosely (case / spaces / hyphens ignored, own realm dropped, a bare first name matches the same first name with a surname). A new challenge to / from the same player, or once the other side is quiet, replaces the stuck game; `/aa mtt leave` ends one with no record. Simulated with surname names in both sender formats.
- [ ] 0.22.5 polish: bigger window portrait (74 px murloc face) in the classic elite target frame's gold dragon (UI-TargetingFrame-Elite, cut and mirrored to wrap the window's outside); player cards and board in the quest page's map-box look (dark list background, QuestLog-frame border, filigree); QuestLog-frame-devider dividers in the side panel; "VS" in the game's big Friz font (Morpheus made "vs" read "V8").
- [ ] 0.23.2 / 0.23.3: player cards kept plain (CARD_PLAIN: no frame, background or stage painting; the models stand on the window), models 5 px higher.

## 65. Healer Assist: the player frame's health bar (2026-10-04, version 0.22.6)

- [ ] The queue panel's health bars use the player frame's own fill (atlas UI-HUD-UnitFrame-Player-PortraitOn-Bar-Health, from /aa whatis), untinted, over a near-black empty part; incoming heals and the hover preview use its -Status fill tinted teal. Dead / absent members: the same fill desaturated and greyed. Falls back to the classic UI-StatusBar in green where the atlas is missing.
- [ ] 0.22.7: the border too. The slot is part of the player frame's single texture (UI-HUD-UnitFrame-Player-PortraitOn, 198x71); from the /aa art layout snapshot the health bar sits at x 68..192, y 26.5..45.5 in it. Cut in three (right end with the frame edge, a stretched middle, the right end mirrored for the left since the real left end meets the portrait ring), scaled to the bar's height, drawn under the bar like the game does. Cut numbers in SLOT (HealAssist.lua) if it needs nudging.
- [ ] 0.22.8: in combat the aggro glow drew a big red box round the player frame (a 2 px rectangle on the 232x100 frame, much bigger than its 198x71 picture). On portrait frames (player, party) the glow is now the game's own status glow (UI-HUD-UnitFrame-Player-PortraitOn-Status, or the frame atlas + "-Status") laid over the frame's picture and tinted by threat level; other frames (raid) keep the rectangle.
- [ ] 0.22.9: Bestiary page icon is now Icon_UpgradeStone_Beast_Legendary (falls back to the old creature icon). Creature toasts and fallbacks keep the old icon.

## 66. Creatures page: dragons, Sighted colour, counts, rename (2026-10-05, version 0.23.0)

- [ ] Bestiary renamed Creatures everywhere it shows (page / window title, sidebar, "Click to open in Creatures.", help, settings text). Code keys stay "bestiary"; /aa bestiary and /aa creatures both work.
- [ ] The Sighted tier icon keeps its colours everywhere (filter button, row badge, detail badge); its coloured ring stays. Filter buttons only grey out when switched off.
- [ ] Tier filter counts sit beside each badge with room for 4 digits (34 px), buttons spaced 40 px apart.
- [ ] Target frame dragons (W.SetDragon / W.DragonFor in Widgets): gold UI-TargetingFrame-Elite for elites and bosses, UI-TargetingFrame-Rare for rares, -Rare-Elite for rare elites, cut x 146..256, y 0..100 and wrapped round the right side of a round portrait. On the detail page a 44 px face portrait now sits left of the name (ring gold / silver / orange by class) with the dragon; list rows get the dragon round their small face and the name moves over 8 px.

## 67. Gentler mouse-wheel scrolling (2026-10-05, version 0.23.1)

- [ ] The scroll template jumped half the visible height per wheel notch (~250 px on the quest page). Every Almanac scroll area (W.SkinScroll -> W.WheelScroll) now moves a fixed step: lists 3 rows (78 px at 26 px rows), pages 40 px, times Settings > General "Scroll speed %" (50-200, default 100), gliding there when "Smooth scrolling" is on (default). Quick notches add up; Shift + wheel keeps the half-page jump. Covers all pages, the Characters inventory, settings and the People list.

## 68. Almanac players and the update quest (2026-10-05, version 0.24.0)

- [ ] New Modules/Peers.lua: finds other players running Azeroth Almanac with hidden addon messages (prefix AzAlmHi; H|version = hello, answered once by whisper with I|version). Hello goes to the guild at login, the group when it changes (30 s throttle), online friends (spaced 0.35 s apart, max 60), and a same-faction player you target or mouse over (once per 10 min each). No realm-wide channel. Answers jittered 0.5-3.5 s, at most once a minute per player. Known players kept in AzerothAlmanacDB.peers (name, version, via guild / friend / group / seen, last seen), forgotten after 30 days.
- [ ] Tooltip badge on players who have it: the Almanac icon and "Almanac" in red.
- [ ] New UI/UpdateQuest.lua: when someone's copy is newer, a pretend quest "New Version Available" from "Azeroth Almanac" in the quest giver window's style (portrait, parchment, Quest Objectives, Rewards with two joke items in quest-reward name frames and tooltips, Accept / Decline, the quest window sounds). Accept = "Quest accepted" message, no repeats for that version; Decline = asks again next login. Waits for combat to end. /aa version quest previews it; /aa version also shows how many Almanac players are known.
- [ ] Settings > General > Almanac players: let others see me (off = never says hello or answers), tooltip badge, update quest, count.
- [ ] 0.24.1: Characters list rows roomier: 60 px rows (was 50), portrait kept at 46, 4 px between the name / race-class / money lines (was 2).

## Also flagged in STATUS.md

- [ ] **Art and layout:**
  - Item cards on dark slots: the loot-window card may look squashed at slot height.
  - Coin atlases: fixed at 14 px.
  - Journal painted background: brightness.
  - Small loot-toast frame below Rare: whether the client has it.
- [ ] **Positions:**
  - Minimap pin scale: the standard yards per zoom level.
  - Flight paths you aren't standing at: converted from the flight map.
  - Gathering minimap button: default spot (55° clockwise of the Almanac button; `/aa nodes button` puts it back) and whether it clashes with other minimap buttons.
- [ ] **Spell Ranker:**
  - Button placement in this client's spellbook.
  - Auto-replace with `PickupSpell` / `PlaceAction` out of combat.
- [ ] **Talent Planner (0.21.0):** Planner tab on the Talents window; placements, arrows, tooltips, Stage + Apply.
- [ ] **Skinning by item (0.19.5):** list of leathers / hides, item page with Came from and Where, Show on map kill spots.
- [ ] **Quest reward coin (0.18.4):** gold coin on the best-selling reward choice at turn-in; position on the icon.
- [ ] **Dark panels (0.18.3):** the recipe list background shows in plain dark panels (list panes, detail bodies without a painting).
- [ ] **Characters page (0.18.0):** list rows, name plate fit (chips in two rows, XP bar), tab art and icons, each tab's contents at the narrower width (bag rows, paper doll, profession cards), search, right-click hide / remove.
- [ ] **No more "blocked SetPassThroughButtons" in combat** (0.17.7), with the world map open or after opening it.
- [ ] **Townsfolk pins on zone maps** after the 0.17.6 layer fix (gathering pins confirmed).
- [ ] **My Characters professions:** blue rank bars built from `common-stat-bar-BG` cut into three pieces (10 px caps guessed) - check the corners aren't stretched or clipped.
- [ ] **Dressing room:**
  - Ctrl-click on item slots, the Items list and icon, and Journal item entries opens the dressing room; the magnifier shows while Ctrl is held over wearables.
- [ ] **Gathering:**
  - Sightings depend on soft-interact targeting, which the gathering highlight turns on.
  - Skill is not recorded when the Professions heading is folded.
- [ ] **Wild Gambit (0.46-0.49), from the latest screenshots:**
  - Header nameplates came out short and the score coin didn't show (0.48.0): make the plates taller, let the name run to the vs, score on the coin.
  - Holiday boards (0.49.0): the slots sit inside each board's stone frame (inner edges measured from the art).
  - Tutorial (0.47.0): the coach note over the bottom row, the gold glow following the cards, every step reachable.
  - Hand sizing (0.46.9): six cards at about 0.69 keep their spikes clear; growth as cards leave.
  - Stealth look: smoke layers rise, badge at the frame's left edge; the zoomed hidden card keeps it.
  - "Blocked from an action" popup (SpellStopCasting on Escape / logout): fixed in 0.49.1 (StaticPopupDialogs was being reassigned). Confirm it no longer appears; db.diag keeps the latest 30 blocks.
