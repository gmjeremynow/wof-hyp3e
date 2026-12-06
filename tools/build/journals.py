# Journal content: condensed GM notes written for this conversion, with page references to the
# printed adventure (EMDT83, The Well of Frogs). Link tokens resolved by build.py:
#   [[a:key]] actor   [[i:key]] item   [[t:key]] roll table   [[p:entry/page]] journal page

def ul(*items):
    return "<ul>" + "".join(f"<li>{x}</li>" for x in items) + "</ul>"

def ref(p):
    return f'<p class="wof-ref"><em>Source: The Well of Frogs, p. {p}.</em></p>'

J = []
def entry(key, name, pages, folder=None):
    J.append(dict(key=key, name=name, pages=pages, folder=folder))
def page(key, name, html):
    return dict(key=key, name=name, html=html)

# ------------------------------------------------------------------ Introduction
entry("intro", "The Well of Frogs (Glourm, Hyperborea 3e)", [
    page("start", "Read Me First",
        "<h2>The Well of Frogs: Glourm, Fomalhaut, with Hyperborea 3e rules</h2>"
        "<p>A city-square and dungeon adventure for 1st to 2nd level characters by István Boldog-Bernád (E.M.D.T. #83). "
        "These journals are condensed referee notes keyed to the printed adventure. Keep your PDF open for the full descriptions, art and handouts.</p>"
        + ul("<strong>Scenes:</strong> Court of the Sunken Toad (street level, A to J) and Beneath the Square (rooms 1 to 30). Map pins open the matching journal page.",
             "<strong>Actors:</strong> every NPC and monster, converted to hyp3e. Group monsters roll hit points when you drop a token; named NPCs use the adventure's hit points.",
             "<strong>Roll tables:</strong> street encounters (day and night), rumours, well-shaft features, dungeon wanderers and the Collector's visitors.",
             "<strong>Items:</strong> the new magic items and oddities.",
             "This conversion is for your own table. The adventure is designated Product Identity, all rights reserved, so don't share the module publicly.")
        + "<p>Start with [[p:intro/background]], then [[p:intro/conversion]] for how the rules and setting were changed.</p>"),
    page("background", "Background and Hooks",
        "<h2>Background</h2>"
        + ul("In the Old Quarter of Glourm lies the Court of the Sunken Toad: a crumbling marble well guarded by four huge bullfrog statues.",
             "Locals avoid it. Tales say the statues come alive, or that something lurks below. People, mostly unmissed street children, keep vanishing nearby.",
             "Truth: the well opens into ancient vaults holding a guild warehouse, a wealthy collector's hall, a sleeping undead legion, a wererat's lair and a forgotten temple of Tsathoggus.")
        + "<h2>Hooks</h2>"
        + ul("<strong>The missing heir.</strong> Widow [[a:loretta]] offers 2000 gp for her son Orlando, who sneaked out with his late father's sword to play with the urchins. Her servants scared the urchins off. The clock is running (see room 18).",
             "<strong>The old debt.</strong> Collino \"the Vulture\" calls in a debt: find out whether the Scriveners' Circle hides a warehouse under the square, loot it and wreck it. Total deniability.",
             "<strong>Tavern open start.</strong> The party drinks at Barking Dog's Tavern, hears one rumour per PC (six at most) and meets 1d3 street encounters. Not ideal for one-shots or passive groups.")
        + "<h2>Hirelings</h2>"
        + ul("Locals, and anyone who has spent time in Glourm, won't go near the square. Recruiting works only on a 4 in 6, and only as in a village: non-combatants 80%, light foot 60%, heavy foot 30%, halberdiers 25%, bowmen 20%, crossbowmen 10%; 1d4 per category, no replacements.",
             "Recruiting draws attention. Suggest two characters per player.")
        + ref("2-3")),
    page("city", "Glourm Around the Square",
        "<h2>Glourm, the Doom-Laden City</h2>"
        + ul("Glourm (pop. 12,000) is eccentric and doom-haunted, its people driven by strange passions. Its narrow streets and small markets come alive at night, selling philtres of exclusive dreams and forbidden knowledge.",
             "Buildings have grown upward on cramped ground; crumbling spires and balconies loom over streets whose layout seems to shift and to hide parts of the city.",
             "The old patrician triumvirate (Lord Raputo, Lady Azamlarg, Lady Kantedoramis) was deposed by the wizard-tyrant <strong>Tyraxus Targ</strong>, back from a foreign dimension. His children now hold most offices. The militia is ragtag and the walls are crumbling.",
             "This adventure's quarter is run-down and built over foundations older than the triumvirate (a new detail for this conversion).",
             "Ruined palaces surround the square. Some house reclusive nobles behind walled-up or false windows; others shelter urchins, harlots, beggars and criminals. Citizens' homes have barred street windows, except the poorest.",
             "<strong>Cats everywhere.</strong> Not feeding a hungry cat is rude. Harming one in front of witnesses risks the mob (on a negative reaction).",
             "<strong>The guilds</strong> began as trades and are now criminal syndicates. Tyraxus Targ plays them against each other and takes a cut through the 'night tax'.",
             "<strong>Scriveners' Circle:</strong> controls this fringe of its turf from the Millennial Library under the Arcadian Hill. Runs the brothel, the lotus coal trade and the hidden depot.",
             "<strong>Shearing Company:</strong> the rising rival, based nearby, infamous for the Night of the Long Razors, when it wiped out the Wickwrights' Guild. Uses the urchins and Plarate as eyes.",
             "The city's prophecy of doom (an accursed sword sealed in a flying tower in a nearby canyon) is untouched by this adventure and remains a separate hook.")
        + "<p><em>Glourm details follow your Fomalhaut source notes.</em></p>" + ref("3-4")),
    page("conversion", "Conversion Notes",
        "<h2>Setting: Glourm, Fomalhaut</h2>"
        + ul("Relocated from Glourm (Drifting Lands) to <strong>Glourm</strong> in Fomalhaut, following your conversion document. The square is now the <strong>Court of the Sunken Toad</strong>.",
             "<strong>Tsathoggus</strong> is unchanged: he belongs to Fomalhaut's own pantheon.",
             "<strong>Factions:</strong> Overlord Lorenzo Calvino becomes Tyraxus Targ; the Literators' Guild becomes the Scriveners' Circle; the Barbers' Guild becomes the Shearing Company; the destroyed Chandlers' Guild becomes the Wickwrights' Guild. The Millennial Library and the night tax are unchanged.",
             "<strong>Coins:</strong> Kassadian coin names are gone. Treasure is in gp, sp and cp, the coins the hyp3e system tracks (1 aureus = 1 gp).",
             "<strong>Races</strong> use only Hyperborea peoples placed in Fomalhaut: Birte is an Amazon (warlock class, in place of the elf) bound for Propyla; Barking Dog is a Kimmerian; Orastes is a half-blood Pict; Brigid Boru is a Kelt from Pentastadion; Tharkand is a Viking prince from the Isles of Rik.",
             "<strong>Replacements:</strong> Jacopo's caged fairy is now a mi-go in a stasis cage; the shrine of Cloacina is a shrine to an unnamed sewer-spirit; the frogmen have new names (Gullet, Wart, Bloat, Slick); Muglav comes from an unnamed distant city-state; tear salt no longer names Mur.",
             "<strong>Kept as written:</strong> the Golden Calf cult, Viza the mermaid, the giant frogs and bullfrog, the lotus coal from the Uttermost South, the Millennial Library and all traps, treasure and puzzles.")
        + "<h2>Rules changes</h2>"
        + ul("<strong>AC:</strong> the adventure's descending AC is used as is. DR is left at 0; add armour DR if you use it.",
             "<strong>Fighting Ability:</strong> classed NPCs use their hyp3e class table. Monsters use FA equal to their Hit Dice (½ HD and 0-level = FA 0). Fixed to-hit bonuses (magic weapons, +1 to hit) are on each attack item's attack modifier.",
             "<strong>Saving throws:</strong> base = the adventure's SV. Classed NPCs get their class's category bonuses (for example, fighters 2 better vs. death and transformation). Monsters use the same number in every category.",
             "<strong>Three NPCs have no SV in the adventure</strong> (Muglav, Basileo, Baldassare). I set comparable values (13, 13, 12). Check them.",
             "<strong>Saving throw types:</strong> poison and death become death; spells and magic become sorcery; breath and traps become avoidance; paralysis joins death (HYPERBOREA Player's Manual Table 146); polymorph and petrification become transformation; wands become device.",
             "<strong>Damage</strong> keeps the adventure's dice, which preserves its balance, rather than Hyperborea weapon tables.",
             "<strong>Monster statistics</strong> still use the adventure's numbers. Your conversion document calls for Hyperborea Referee's Manual stat blocks (for example the giant toad for the giant frogs); those aren't in this build yet.",
             "<strong>Not set because the adventure gives no value:</strong> movement (left at the system default of 40), monster XP, and the S&amp;W fighter 'attack up to 3 HD of foes' rule, which was dropped.",
             "<strong>Spells</strong> are recorded as a feature on each caster using the adventure's spell names. Swap in hyp3e spell items from your compendium if you have them.",
             "<strong>Alignment</strong> keeps the adventure's Lawful, Neutral or Chaotic. Hyperborea's good/evil split isn't given.")
        + "<p>All chances keep the adventure's 'X:Y' notation, read as X in Y.</p>"),
], folder=None)

# ------------------------------------------------------------------ Street encounters
S = []
def st(n, key, title, text, p):
    S.append(page(key, f"{n}. {title}", text + ref(p)))
st(1, "brawl", "Brawl", ul("1d4x10 [[a:commoner]] brawl over something nobody can explain.", "Intervening turns the crowd on you: −2 to reaction."), 6)
st(2, "buskers", "Buskers", ul("Six players stage a bloody tragedy from their cart before 1d4x10 onlookers. Use [[a:commoner]].", "At the end, everyone dies except a weary sellsword who trudges offstage dragging his flail."), 6)
st(3, "peddler", "Peddler", ul("[[a:peddler]] sells (1d6): 1-3 gear, 4-5 arms and armour, 6 a magic item.", "A magic seller is protected by two [[a:peddler-guard]]."), 7)
st(4, "philosopher", "Wandering Philosopher", ul("[[a:plarate]] sits on a barrel and teaches through questions.", "He is a Shearing Company informer, watching the square and quietly turning people against the Scriveners."), 7)
st(5, "aristocrat", "\"Aristocrat\"", ul("[[a:aristocrat]], a ragged man who acts like a grandee, 'tips' the party with pebbles and rat droppings.", "His ring is [[i:aristo-ring]]."), 7)
st(6, "guards", "City Guards", ul("Blackguards in black: 8 [[a:bg-halberdier]] and 4 [[a:bg-crossbow]].", "1 in 3 led by a [[a:bg-captain]]. 1 in 2 harass the party for a bribe."), 7)
st(7, "slave-girl", "Fleeing Slave Girl", ul("[[a:birte]] runs from two [[a:slaver]]. She was being delivered to a lecherous noble.", "She wants passage to the northern port of Propyla."), 7)
st(8, "flower-girl", "Flower Girl", ul("[[a:flora]] sells flowers for 1 sp, but one golden rose costs 1 gp: [[i:golden-rose]]."), 8)
st(9, "travellers", "Lost Travellers", ul("Newlyweds [[a:elias]] and [[a:adelyn]], lost, hungry and thirsty, looking for the harbour or a tavern.", "Adelyn has 3d4 pearls (500 gp each) sewn into her cloak."), 8)
st(10, "minstrel", "Minstrel", ul("[[a:basileo]] sings of adventurers' grisly ends to 1d3x10 listeners.", "1 in 2 a [[a:street-thief]] works the crowd."), 8)
st(11, "muglav", "Muglav", ul("[[a:muglav]] keeps a low profile. If not met at the well (examining it), he is on his way there.", "Cleric of Tsathoggus after the [[i:fasces]]. Gladly joins a descent; helps only while it serves him; never reveals his aims."), 8)
st(12, "sedan", "Noble Sedan Chair", ul("A curtained chair with a [[a:nobleman]] (1 in 3 with his [[a:noble-wife]]) and 2d6 [[a:bg-halberdier]] who push everyone back."), 9)
st(13, "assassin", "Novice Assassin", ul("[[a:novice-assassin]] (Scriveners 1-3, Shearing Company 4-6) mistakes a PC for his mark.", "Shoots from range unless the target is alone."), 9)
st(14, "orastes", "Orastes", ul("[[a:orastes]] searches the street. He stole a horn of blasting from his former companions and means to sell it to the Collector (room 5)."), 9)
st(15, "palm", "Palm Reader", ul("[[a:palm-reader]] reads palms for 1 gp. The prophecy is vague, as such things are."), 9)
st(16, "sailors", "Sailors", ul("2d6 [[a:sailor]] argue over how to break into Nero Black's house (F). They have good word that he hides something valuable."), 9)
st(17, "smuggler", "Smuggler", ul("[[a:batros]] sells powders and salves from under his cloak.",
        "1 in 2 he has 1d2 bottles of [[i:tear-salt]] at 100 gp. His other 'elixirs' (20 gp a dose) do nothing.",
        "1 in 6 the deal is spotted by 4d4 [[a:thug]]. They beat buyers half to death and rob them, but won't necessarily kill."), 10)
st(18, "snake", "Snake Charmer", ul("A youth flutes to a cobra in a basket. Once a crowd gathers, the real charmer, [[a:flavio]], casts a hypnotic pattern and [[a:marco]] collects the valuables before vanishing."), 10)
st(19, "thieves", "Thieves", ul("2d6+2 [[a:street-thief]] pose as a wedding party, pull passers-by into the dancing and lift their purses (pick pockets 50% vs. dupes)."), 10)
st(20, "urchins", "Urchins", ul("3d4 [[a:urchin]] play in the street; they know 1d3+1 rumours ([[t:rumours]])."), 10)
st(21, "doppel", "Doppelgänger", ul("[[a:darius]], a sweet-faced lost youth, asks the way to the port and offers to sign on as a spearman for a little pay.", "Once hired, he starts murdering the party one by one."), 10)
st(22, "drunks", "Drunks", ul("2d6 loud [[a:drunk]].", "1 in 3 include a [[a:carouser]] still spending his last haul."), 10)
st(23, "catman", "Old Man Feeding Cats", ul("[[a:bassanio]] feeds fish to the cats; his gem-studded cat's-head necklace is worth 1000 gp.", "Friendly (+2 reaction) until a cat is slighted. Then the weretiger comes out."), 11)
st(24, "splinterer", "Splinterer", ul("The [[a:splinterer]] comes out only in thick fog, and only after children. He melts away if the party has more than one adult.", "1 in 3 he has already caught a child and is heading home to room 18."), 11)
entry("street", "WoF: Street Encounters",
      [page("rules", "How to Use", ul("Roll [[t:street-day]] (1d20) by day or [[t:street-night]] (1d20+4) by night.",
                                      "Chance: 1 in 6 per turn by day, 1 in 6 per two turns by night.",
                                      "Bystanders are around 4 in 6 by day and 1 in 3 by night.",
                                      "When these run dry, the publisher's City Encounters and The Nocturnal Table supplements are good follow-ups.") + ref(6))] + S)

# ------------------------------------------------------------------ Piazza
P = []
def pz(key, title, text, p):
    P.append(page(key, title, text + ref(p)))
pz("A", "A. The Well of Frogs", ul(
    "Rectangular marble well with four leering bullfrog statues, preserved by Tsathoggus's power. They radiate faint magic.",
    "<strong>Frog plague:</strong> anyone who damages a statue makes a sorcery saving throw or, within 1d4 days, sprouts green frog-head growths and loses 1d4+1 CN per day until an agonising death.",
    "1 in 3 [[a:muglav]] is here inspecting the well.",
    "Climbing down: see [[p:dungeon/r1]]."), 13)
pz("B", "B. Urchins' Hideout", ul(
    "Four-storey ruin with a columned façade; a fragment of an old inscription survives (p. 13).",
    "Home of the orphan gang: [[a:pablo]] (Shearing Company errand boy) plus 1d4x5 [[a:urchin]]. Very distrustful; they live by robbery and petty burglary.",
    "Win their trust and they tell of the child-stealing 'Splinterer' who prowls on some nights. Orlando tried to fight him, lost and hasn't been seen since.",
    "They know 1d3+1 rumours."), 13)
pz("C", "C. Shrine of the Sewer-Spirit", ul(
    "Stairs under broken arches lead to an oval chamber below street level. Drain channels meet in a 3 ft drain plunging deep down (to room 15).",
    "A statue of an unnamed sewer-spirit amid candles and incense that barely mask the reek.",
    "1 in 3 [[a:beatrice]] is present."), 14)
pz("D", "D. Danarosa Palace", ul(
    "A once-grand palace with ruined reliefs and a collapsed gate tower. In local noble fashion it has no outward windows; rooms face an inner courtyard.",
    "Mostly abandoned. [[a:loretta]] and Orlando use a few rich rooms (silver, gilding, velvet, tapestries, mahogany) with 12 servants ([[a:drunk]]) and 6 [[a:danarosa-guard]].",
    "<strong>Clue:</strong> under Orlando's bed are drawings of a dark, red-eyed figure followed by four smaller hunched shapes (the Splinterer and his frogmen)."), 14)
pz("E", "E. Barking Dog's Tavern", ul(
    "Round tavern built in an old fighting pit around a central bar; drinks come up from the cellar.",
    "Owner [[a:barking-dog]], a former gladiator, friendly with the Scriveners but independent.",
    "The cellar kennel holds 3 [[a:fighting-dog]]. A locked iron trapdoor there opens onto the spiral stairs (room 6) down to the Collector.",
    "He opens it for 500 gp. The key never leaves him.",
    "Best place to start any hook."), 15)
pz("F", "F. House of Nero Black", ul(
    "Two-storey house with crumbling plaster. [[a:nero-black]], a retired sea raider, can't stand anyone.",
    "He watches the square constantly. 1 in 3 he comes out to tell loiterers to move on and that things were better before. Flatter him for 1d2 rumours.",
    "<strong>Treasure</strong> in a secret compartment in his bedroom: 6000 cp, 2000 sp, 1500 gp and four gems (100, 500, 1000, 5000 gp).",
    "<strong>Cellar:</strong> [[a:viza]], a long-imprisoned mermaid in sorry shape."), 15)
pz("G", "G. The Home of Cheap Delights", ul(
    "A grimy brothel in a ruined palace courtyard, owned by the Scriveners' Circle.",
    "The women share a rumour for a tip (1d4+1 known). Pressed, they mention Busty Rosa, a top earner who threw herself down the well three months ago after her child vanished.",
    "Four legbreakers ensure everyone pays: [[a:alcino]], [[a:bastian]], [[a:noxor]], [[a:quintus]]. Too many questions marks you as a Shearing Company spy.",
    "Cellar stairs lead down to room 22."), 15)
pz("H", "H. The Golden Calf", ul(
    "A gilded calf on a cracked plinth, always mobbed (2d6x10 [[a:initiate]]); many sleep here.",
    "Offerings heaped before it: 1d4x100 sp and 1d4x10 gp, plus censers and candles.",
    "By day 2d4 men whip themselves before the idol, loudly thanking it and begging it to accept their blood.",
    "Initiation takes 7 months and 7 days, with a whipping every seventh day. They won't explain the mystery to outsiders.",
    "They know 1d3+1 rumours, shared only with the curious.",
    "Rumour 11: they chased a man who tried to damage the idol, and he fell into the well."), 16)
pz("I", "I. Stairs of the Charcoalers", ul(
    "Long stairs that lead nowhere, crowded with addicts smoking coal from the black lotus tree. See [[i:lotus-coal]].",
    "[[a:carbone]] sells at the top in a beaked plague mask: first dose 10 gp, 3d4 doses on him. Addicts will pay anything or do anything for more. The Scriveners hold the import monopoly.",
    "1d6x5 charcoalers present ([[a:drunk]]); every tenth is a levelled NPC. 1 in 3 is sober enough to share 1d2 rumours, and they gladly help for a fresh dose."), 16)
pz("J", "J. Secret Entrance", ul("The weed-choked courtyard of a collapsing building hides an entrance to the depths, found like a secret door.", "Leads down to room 20."), 16)
entry("piazza", "WoF: Court of the Sunken Toad", P)

# ------------------------------------------------------------------ Dungeon
D = []
def dg(key, title, text, p):
    D.append(page(key, title, text + ref(p)))
dg("general", "The Dungeons: Overview", ul(
    "Ancient vaults of rough dark stone: musty air, damp walls, muddy debris, cobwebs.",
    "<strong>Phantom fungus</strong> grows in corners: see [[i:phantom-fungus]].",
    "Wandering monsters: 1 in 6 every second turn, or on loud noise. Roll [[t:dungeon]]. Results 16-20 use [[t:street-night]].",
    "Levels: the well connects to the Collector's level (rooms 2 to 14). Sewers and rat tunnels lead to the Splinterer (15 to 21), the guild depot (22 to 26) and the frog-god's tomb and temple (27 to 30)."), 17)
dg("r1", "1. The Well", ul(
    "Cool air rises. Mossy walls, but some stones are carved: frog heads, inscriptions, glyphs.",
    "Each visit shows 1d4+1 different features: roll [[t:well-features]].",
    "<strong>1a. Locked doors:</strong> iron-bound wood, rusty but working.",
    "<strong>1b. Door trap:</strong> a pristine oak door with metal reliefs of frog-legged nude women and a frog-head handle, no lock, faint magic. Tampering spins the reliefs, which spray green gas filling the lower shaft. Death saving throw or die in 1d4 rounds, convulsing to croaking laughter.",
    "Two [[a:giant-frog]] lurk in the water and attack anyone who falls in or steps onto the ledge before 1b."), 19)
dg("r2", "2. Chained Skeletons", ul(
    "Three intact skeletons chained 10 ft apart.",
    "Examine them, or linger, and all three wake. Each begs for release, calls the others demons and promises treasure.",
    "Free one and all three are loose and attack their rescuer: [[a:chained-fiend]] (Trix, Glix, Vix)."), 21)
dg("r3", "3. The Old Man", ul("[[a:old-man]] crouches by a guttering lantern, hiding a bundle for the Collector, who has refused him for ages.", "He has lost track of time. The bundle holds painted rat skulls."), 21)
dg("r4", "4. The Guardian", ul(
    "[[a:vinicius]] guards an ornate mahogany door and admits no one, except 1 in 6 when the Collector is receiving.",
    "On a receiving day, 2 in 3 that 1d4 visitors are present: [[t:visitors]]."), 21)
dg("r5", "5. The Collector's Hall", ul(
    "Gilded tapestries, antique and modern statues, an overflowing bookcase, cages of exotic beasts and people.",
    "[[a:aida]] lounges on couches, reading, served by six [[a:collector-servant]] and guarded by four [[a:lion-statue]].",
    "Capricious, short-tempered, hungry for the beautiful and strange. She may bid for a PC with CH 16+ or another unique trait. Refusal can turn into threats.",
    "She prefers business to bloodshed. Disturbers get mercy only for good reason; thieves die or join the collection.",
    "<strong>Portable valuables:</strong> about 30,000 gp in art, curios and beasts (the whole collection is worth more).",
    "<strong>Ready cash:</strong> small chest of 2000 gp and a purse of 20 pearls (500 gp each).",
    "<strong>Decoy chest:</strong> large metal chest half-hidden behind statues. Complex lock with a poisoned blade trap (attacks as 2 HD, 1d3 + poison). Inside is a small chest that is really a [[a:mimic]].",
    "<strong>Real chest:</strong> under the floor tiles beneath the decoy, with the same lock and trap. Aida's key opens both. Holds 9000 gp, a diamond diadem (10,000 gp), jewellery (2200 gp), a mirror of life trapping, a crystal ball and a flying carpet.",
    "Behind a tapestry of proudly marching ancient armies: concealed stairs down."), 22)
dg("r6", "6. Spiral Stairs", ul("Frescoes of servants carrying riches and arms down into the depths.", "The trapdoor at the top opens into Barking Dog's kennel (E), but only from above."), 23)
dg("r7", "7. Bronze Gate", ul("Huge patinated bronze double gate with legionary reliefs; 'III' on the lintel.", "Bone shards, burnt torch stubs and a severed rope litter the floor.", "Locked. It guards the legion barracks (8)."), 23)
dg("r8", "8. Barracks of the Iron Legion", ul(
    "An oval vault rising into darkness, walls honeycombed with burial niches for a century of the Third Legion. Narrow stairs spiral up the walls in single file.",
    "Centre: a brass horn (50 gp) on an ivory pedestal (500 gp). Blowing it wakes the whole century. Three iron chests each hold 600 sp and 600 gp.",
    "Disturbing a niche or the treasure wakes 3d4 [[a:legionary]]. The horn wakes all 100.",
    "Their gear is dusty but usable.",
    "At the top of the stairs, a single-file crawlway leads to 14."), 23)
dg("r9", "9. Further Secrets", ul("Cracked, mossy walls and thick phantom fungus.", "A rotten door at the end (crude letters above spell a name) opens on a long, cool passage to parts unknown. A hook for expansion."), 24)
dg("r10", "10. The Fundraiser", ul("A man-shaped statue with a blank, elongated face holds out its palms. The pedestal inscription riddles about giving and getting.", "Anything placed in its hand vanishes and the statue laughs loudly. Nothing else happens."), 24)
dg("r11", "11. Hidden Treasure", ul(
    "Faded frescoes and a ruined mosaic of heroes fighting tentacled horrors. An inch of water covers the floor around a deep flooded hole, 30 ft to the bottom.",
    "At the bottom: a rusted chest with 800 sp and 400 gp.",
    "A swimmer has a 1 in 2 chance of alerting three [[a:giant-frog]] from side tunnels."), 24)
dg("r12", "12. Rat Tunnels", ul("Stench, bones, droppings. Ten [[a:giant-rat]] nest in the wall cracks."), 25)
dg("r13", "13. Love Sonnets", ul("The walls are covered in love sonnets. Study reveals a recurring theme: draining the cup of love brings loss. (It seems to foreshadow room 15.)"), 25)
dg("r14", "14. The Amnesiac", ul("[[a:amnesiac]] groans among debris and fat mushrooms. He recalls only his wand's command word and will defend the wand fiercely.", "A crawlway near the ceiling leads to room 8 (single file)."), 25)
dg("r15", "15. The Apparition", ul(
    "Vaulted chamber stinking of sewage dripping from a hole in the ceiling (from C). A narrow drain fits only a child. A skeleton beside it holds a chalice.",
    "A translucent woman in white appears and asks visitors to drink the dripping water from the cup.",
    "A drinker makes a sorcery saving throw or falls hopelessly in love and refuses to leave. They also make a death saving throw or a wasting disease kills them in 1d4+1 days.",
    "She never attacks and fades if threatened. Her lovers will defend her honour even against friends.",
    "<strong>Stair trap:</strong> mid-way down, rows of 1d4+1 blades spring out at foot height (each attacks as 1 HD, 1d4 hp). A protruding stone at the bottom (by 16) disarms it."), 25)
dg("r16", "16. Rat-Head Reliefs", ul("Clumsy amateur carvings of rat heads. A huge gaping rat face fills most of the east wall.", "Its mouth hides a secret door that opens with a push."), 25)
dg("r17", "17. Fountain", ul(
    "A great dark-stone fountain; four upturned frog heads now barely trickle into murky, algae-choked water.",
    "Four Tsathoggus-touched frogmen wallow in it, raised by the Splinterer as his children: [[a:donatello]], [[a:leonardo]], [[a:michelangelo]], [[a:raffaello]]. They love human flesh.",
    "Pressing an eye on one frog head drains the basin, and its floor sinks into a spiral stair."), 26)
dg("r18", "18. The Splinterer's Lair", ul(
    "Upper walls keep old frog frescoes; lower walls are filthy and daubed with crude rats. Reeks of rat and smoke.",
    "The east door is locked; the [[a:splinterer]] has the key. He can call 1d2 [[a:giant-rat]].",
    "Crates and cages hold 2d4+1 [[a:child]], including Orlando, <strong>unless 1d4 days have passed since he was taken</strong>. Then, around noon, he went into the stew pot.",
    "<strong>Hoard</strong> under a stone beneath the fire pit: 4000 gp, gems (100, 500, 500 gp), a 500 gp chalice, leather armour +1, [[i:danarosa-sword]] and a potion of flying."), 26)
dg("r19", "19. Rat Tunnels", ul("As room 12: ten [[a:giant-rat]] in the cracks."), 26)
dg("r20", "20. Skull Pile", ul("Children's skulls heaped waist-high along the walls, some old and yellow, some very fresh.", "The secret entrance from J arrives here."), 26)
dg("r21", "21. Toppled Statues", ul("Six marble statues of three men and three women who once greeted passers-by with ritual gestures, smashed to pieces."), 27)
dg("r22", "22. The Hag", ul(
    "Candlelit cellar under the brothel (G): shelves of bottles, a small alchemy corner, a straw bed.",
    "[[a:hag]] brews for the harlots and the Scriveners: poisons, sleeping dust, love philtres and one flask of [[i:tear-salt]].",
    "The reinforced door deeper in is always locked. She wears the key."), 27)
dg("r23", "23. Abandoned Storeroom", ul(
    "Heaps of worthless barrels, crates and junk.",
    "A [[a:green-slime]] waits on the ceiling.",
    "The east door is locked; beyond, a dark passage smells faintly of the sea (expansion hook).",
    "A trapdoor hides under a crate of rusty tools."), 27)
dg("r24", "24. Trapped Passage", ul(
    "Statues holding pens and books line the walls 5 ft apart; the floor has white, red and black tiles.",
    "The colours and statues are red herrings. Behind the two western statues are levers; pull both to disarm.",
    "Otherwise the ceiling opens and dumps scalding black ink: 2d6 hp in the area, avoidance saving throw for half."), 28)
dg("r25", "25. The Depot", ul(
    "The Scriveners' secret warehouse: neat chests stamped with the guild seal holding textiles, spirits and other goods (about 700 gp).",
    "An iron-bound locked chest by the east wall releases poison dust in a 10 ft circle when opened. Inside: 1d4x10 doses of [[i:lotus-coal]], 3000 gp, a gem ring (500 gp) and a scroll of fireball.",
    "This is the target of the 'old debt' hook."), 28)
dg("r26", "26. Room of Destroyed Frescoes", ul("West door padlocked and chained. Inside, frescoes ground to powder.", "The east secret door is easier to find because of the missing plaster (4 in 6)."), 28)
dg("r27", "27. The Glory of the Frog-Hosts", ul("Ancient reliefs: a man astride a giant frog raises a fasces while armies of frogs commit atrocities against mankind."), 28)
dg("r28", "28. Tomb Entrance", ul(
    "A pedimented portico and a stone gate carved with huge frog heads. Four braziers burn red, yellow, purple and blue.",
    "<strong>Puzzle:</strong> put out red and purple; yellow and blue then flare, merge into green and relight all four, and the gate opens. Bringing yellow and blue together some other way works too.",
    "Trying to put out yellow or blue, or any other mixing, makes the braziers erupt for 1d6 hp."), 28)
dg("r29", "29. Warlord's Tomb", ul(
    "Frescoes show the general killing himself to go before Tsathoggus for his reward.",
    "An upright sarcophagus with a huge snarling frog face for a head. Hirelings check morale on seeing it or flee.",
    "Six urns beside it hold 6666 gp in total.",
    "Inside: the [[a:mummy]], clutching the [[i:fasces]]. Taking the fasces wakes it."), 28)
dg("r30", "30. Temple of Tsathoggus", ul(
    "A dank domed hall on great pillars, mossy walls carved with misshapen frogs, snarling frog statues in random alcoves.",
    "Built over a black, slimy underground lake. A 5 ft wide, 30 ft bridge reaches a 20 ft platform; a second bridge continues to the great black frog idol.",
    "<strong>Emerald eyes:</strong> 5000 gp each. Prising one out releases deadly gas from the socket over the area before the idol.",
    "<strong>Basalt altar:</strong> frog candelabra, chalices and votive plates (800 gp), a clerical scroll (bestow curse, continual darkness, speak with dead) and the [[i:ring-of-frogs]].",
    "<strong>Treasure pit:</strong> 6666 gp, 6666 sp, 6666 cp and 666 agate pearls (10 gp each).",
    "The lake teems with [[a:giant-frog]] (66). 1 in 6 they notice anyone entering. Theft or desecration always sets them off: 3d4 at first, then 1d4 more each round.",
    "Every second round of fighting, a 1 in 6 chance the [[a:bullfrog]] wakes and attacks the next round."), 29)
entry("dungeon", "WoF: Beneath the Square", D)
