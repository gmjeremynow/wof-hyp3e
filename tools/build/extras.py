# Items and roll tables. Text is condensed and reworded from the adventure.

ITEMS = [
    dict(key="fasces", name="Fasces of Frogs", type="item", page=29, value="",
         desc="<p>A bundle of rods radiating strong evil magic, prize of the frog-warlord's tomb.</p><ul>"
              "<li>The bearer can speak with frogs and other amphibians and gets +2 on reaction checks with them.</li>"
              "<li>Commands 2d6 frogs or amphibians totally. Those of under 5 HD get no saving throw; those of 5 HD or more do.</li>"
              "<li>The bearer can breathe underwater.</li></ul><p>Muglav, cleric of Tsathoggus, has come to Glourm for it.</p>"),
    dict(key="ring-of-frogs", name="Ring of Frogs", type="item", page=29,
         desc="<p>Lets the wearer turn into a giant frog for up to 1d6+1 hours each day. They keep their own hit points and mind.</p><p>Found on the altar in the Temple of Tsathoggus (30).</p>"),
    dict(key="aristo-ring", name="The Aristocrat's Ring", type="item", page=7, realName="Cursed Ring of Delusion",
         desc="<p>A greasy-looking gold ring.</p>",
         real="<p>Cursed. Whoever puts it on makes a sorcery saving throw or becomes a deluded 'aristocrat' like its last owner, convinced of fabulous wealth.</p>"),
    dict(key="golden-rose", name="Golden Rose", type="item", page=8, cost="1 gp",
         desc="<p>A beautiful gold-coloured rose sold by Flora for 1 gp.</p><p>While the keeper holds it, they get +2 on all saving throws, until the rose wilts after 1d3 days.</p>"),
    dict(key="tear-salt", name="Tear Salt", type="item", page=10, cost="100 gp",
         desc="<p>A rare salve-salt from distant lands.</p><ul><li>Poured on a wound: heals 1d3+1 hp.</li><li>Applied right after poisoning: +4 on the saving throw.</li></ul><p>Sold by Batros the smuggler and kept by the Hag.</p>"),
    dict(key="lotus-coal", name="Lotus Coal (dose)", type="item", page=16, cost="10 gp (first dose)",
         desc="<p>Charcoal from the black lotus tree, shipped to Glourm from the Uttermost South. Smoked for strange dreams and visions.</p>"
              "<p>Highly addictive: death saving throw at −2 or become dependent. Addicts' eyes cloud with grey-black cataracts and they think only of the next dose, paying or doing anything for it.</p>"
              "<p>The Scriveners' Circle holds the import monopoly.</p>"),
    dict(key="phantom-fungus", name="Phantom Fungus", type="item", page=17,
         desc="<p>Grey-blue capped mushrooms with thick stems growing in the dungeon's corners.</p><p>Eating it causes ghostly hallucinations; a failed death saving throw means death within 1d4 hours.</p>"),
    dict(key="air-thimble", name="Silver Thimble of Fresh Air", type="item", page=19,
         desc="<p>A small magical silver thimble that constantly breathes out fresh air. Hidden inside a hollow frog-head stone in the well shaft (well feature 1).</p>"),
    dict(key="danarosa-sword", name="Danarosa Long Sword +1", type="weapon", page=26, damage="1d8", atkMod=1, dmgMod=1,
         desc="<p>A long sword +1 bearing the Danarosa family arms: Orlando's father's blade, taken by the Splinterer.</p><p>Returning it to Loretta is worth her gratitude.</p>"),
]

# Tables. Each row: (lo, hi, name, description, link)
#   name        bold label shown on the row
#   description optional detail line under it (may contain [[x:key]] links); "" for none
#   link        optional [[a:..]]/[[p:..]]/[[i:..]]/[[t:..]] target: the row becomes a document result
T = []
def table(key, name, formula, rows, desc=""):
    T.append(dict(key=key, name=name, formula=formula, rows=rows, desc=desc))

street = [
    ("Brawl", "brawl"), ("Buskers", "buskers"), ("Peddler", "peddler"), ("Wandering philosopher", "philosopher"),
    ("\"Aristocrat\"", "aristocrat"), ("City guards", "guards"), ("Fleeing slave girl", "slave-girl"), ("Flower girl", "flower-girl"),
    ("Lost travellers", "travellers"), ("Minstrel", "minstrel"), ("Muglav", "muglav"), ("Noble sedan chair", "sedan"),
    ("Novice assassin", "assassin"), ("Orastes", "orastes"), ("Palm reader", "palm"), ("Sailors", "sailors"),
    ("Smuggler", "smuggler"), ("Snake charmer", "snake"), ("Thieves", "thieves"), ("Urchins", "urchins"),
    ("Doppelgänger", "doppel"), ("Drunks", "drunks"), ("Old man feeding cats", "catman"), ("Splinterer", "splinterer"),
]
table("street-day", "WoF: Street Encounters (Day)", "1d20",
      [(i + 1, i + 1, n, "", f"p:street/{k}") for i, (n, k) in enumerate(street[:20])], "Daytime: 1 in 6 per turn.")
table("street-night", "WoF: Street Encounters (Night)", "1d20+4",
      [(i + 1, i + 1, n, "", f"p:street/{k}") for i, (n, k) in enumerate(street) if i >= 4], "Night: 1 in 6 per two turns.")

table("rumours", "WoF: Local Rumours", "1d20", [
    (1, 1, "The well hides a way into the dungeons under the city.", "True.", None),
    (2, 2, "The frog statues come alive at night and drag people down.", "False.", None),
    (3, 3, "Some dark power sleeps inside the frog statues.", "True.", None),
    (4, 4, "The Shearing Company wants the square from the Scriveners.", "True.", None),
    (5, 5, "Thieves and killers spread the scary stories on purpose.", "False, though the bad name suits them.", None),
    (6, 6, "The Scriveners keep a secret warehouse under the square.", "True.", None),
    (7, 7, "Passages thousands of years old lie deep below.", "True.", None),
    (8, 8, "The charcoal smokers can see the future or find hidden things.", "False.", None),
    (9, 9, "Some eccentric keeps a luxurious suite deep down in the dungeons.", "True.", None),
    (10, 10, "The tyrant Tyraxus Targ keeps a little building nearby for 'chats' with powerful enemies.", "Who knows?", None),
    (11, 11, "The Golden Calf cultists threw a man into the well.", "Partly: he attacked the idol and fell in while being chased.", None),
    (12, 12, "One of the brothel girls is a noble's long-lost daughter.", "False.", None),
    (13, 13, "The urchins sometimes throw one of their own down the well.", "False.", None),
    (14, 14, "Certain guests at Barking Dog's can be taken to see the Collector, a great buyer of rarities.", "True.", None),
    (15, 15, "An ancient unholy place lies under the square.", "True.", None),
    (16, 16, "A frog monster in the well grabs anyone who leans too close.", "Partly: giant frogs live down there, but the street is safe.", None),
    (17, 17, "Nero Black hides a rare treasure at home.", "True.", None),
    (18, 18, "On moonless nights Nero Black becomes a giant bat and hunts.", "False.", None),
    (19, 19, "On foggy nights a manlike monster stalks the neighbourhood.", "True.", None),
    (20, 20, "Desperate people throw themselves into the well and are never seen again.", "True.", None),
], "NPCs know the rumours listed in their notes, or one if none are listed.")

table("well-features", "WoF: Well Shaft Features", "1d20", [
    (1, 1, "Frog head breathing air", "Hollow; holds a [[i:air-thimble]].", None),
    (2, 2, "Frog head with sleepy eyes", "Viewer makes a sorcery saving throw or falls asleep.", None),
    (3, 3, "Frog head with puckered lips", "Whoever kisses it makes a transformation saving throw or becomes a frog.", None),
    (4, 4, "Frog head gazing up", "Looked at again, it gazes down with a faint smile.", None),
    (5, 5, "Grinning frog head", "Its bladed tongue cuts the rope of anyone climbing past.", None),
    (6, 6, "Grim staring frog head", "Nothing happens.", None),
    (7, 7, "Frog head with tongue out", "Touching it: sorcery saving throw or stuck fast beyond normal means.", None),
    (8, 8, "Smashed frog head", "Only the base remains.", None),
    (9, 9, "Croaking frog head", "Grim; sometimes croaks.", None),
    (10, 10, "Inscription: the way to the Collector", "Points to the uppermost door.", None),
    (11, 11, "Inscription marking a spot", "The stone comes out: 700 sp and 300 gp behind it.", None),
    (12, 12, "Inscription: fed up with dungeons", "Graffiti; nothing else.", None),
    (13, 13, "Unfinished inscription", "Claims there is no danger here.", None),
    (14, 14, "Inscription: mind the door", "A warning about the trapped door (1b).", None),
    (15, 15, "Glyphs of identify", "Identifies one item; works once per week.", None),
    (16, 16, "Glyphs of light", "Casts light on the reader.", None),
    (17, 17, "Glyphs of levitation", "Levitates the reader.", None),
    (18, 18, "Explosive runes", "4d6 hp to the reader, no saving throw.", None),
    (19, 19, "Frog symbol", "The sign of Tsathoggus.", None),
    (20, 20, "Fasces symbol", "A clue to the frog-warlord's tomb.", None),
], "Roll 1d4+1 times on each visit; the features change every time.")

table("dungeon", "WoF: Dungeon Wandering Monsters", "1d20", [
    (1, 1, "Bandits (1d8)", "", "a:bandit"), (2, 2, "Beggars (1d10)", "", "a:beggar"),
    (3, 3, "Carrion Creeper (1)", "", "a:carrion-creeper"), (4, 4, "Gelatinous Cube (1)", "", "a:gel-cube"),
    (5, 5, "Ghouls (1d3)", "", "a:ghoul"), (6, 6, "Grey Ooze (1)", "", "a:grey-ooze"),
    (7, 7, "Rat Swarm (5d10 rats)", "", "a:rat-swarm"), (8, 8, "Giant Rats (2d4x5)", "", "a:giant-rat"),
    (9, 9, "Giant Robber Flies (1d4)", "", "a:robber-fly"), (10, 10, "Shadows (1d4)", "", "a:shadow"),
    (11, 11, "Giant Shrews (1d4)", "", "a:giant-shrew"), (12, 12, "Skeletons (3d4)", "", "a:skeleton"),
    (13, 13, "Man-Sized Spiders (1d2)", "", "a:spider"), (14, 14, "Stirges (1d10)", "", "a:stirge"),
    (15, 15, "Zombies (1d4)", "", "a:zombie"),
    (16, 20, "Night street encounter", "", "t:street-night"),
], "1 in 6 every second turn, or when the party is noisy.")

table("visitors", "WoF: The Collector's Visitors", "1d4", [
    (1, 1, "Baldassare", "Wants to trade a ring of telekinesis for scrolls of 3rd-level spells. [[a:baldassare]]", None),
    (2, 2, "Brigid Boru", "Selling the last copy of a ruby-bound codex saved from a burning cloister. [[a:brigid]]", None),
    (3, 3, "Jovial Jacopo", "With two bodyguards, selling a chained Viking prince and a mi-go in a stasis cage. [[a:jacopo]] [[a:jacopo-guard]] [[a:tharkand]] [[a:fairy]]", None),
    (4, 4, "Orastes", "Come to sell the horn of blasting. [[a:orastes]]", None),
], "Only on a receiving day (1 in 6), and then 2 in 3 that 1d4 visitors are present.")

# Map note positions in original image pixels
PIAZZA_NOTES = {"A": (570, 655), "B": (485, 390), "C": (685, 435), "D": (120, 665), "E": (245, 925), "F": (545, 840),
                "G": (815, 510), "H": (860, 715), "I": (720, 230), "J": (1035, 220)}
DUNGEON_NOTES = {"r27": (370, 75), "r28": (470, 195), "r26": (375, 230), "r25": (230, 280), "r29": (500, 320), "r19": (370, 315),
                 "r24": (215, 385), "r23": (170, 430), "r21": (305, 460), "r18": (455, 545), "r20": (365, 535), "r22": (225, 670),
                 "r17": (365, 700), "r16": (420, 775), "r14": (280, 780), "r15": (380, 880), "r30": (500, 1065), "r13": (305, 1130),
                 "r12": (380, 1225), "r1": (240, 1295), "r2": (290, 1400), "r11": (515, 1540), "r10": (500, 1690), "r3": (290, 1700),
                 "r8": (315, 1820), "r7": (500, 1830), "r4": (385, 1925), "r6": (265, 1955), "r5": (370, 2035), "r9": (500, 2120)}
# Street-level locations shown on the dungeon map link back to the piazza journal
DUNGEON_PIAZZA_NOTES = {"J": (110, 565), "G": (185, 790), "C": (200, 880), "E": (130, 1975)}

# Battle-map scenes (painted maps). Pin positions are in source-image pixels; scenes are shown at SCALE x.
BATTLEMAP_SCALE = 3          # ~33 px per 5 ft square in the art -> 100 px squares in Foundry
BATTLEMAPS = [
    dict(key="bm-plaza", name="WoF: Court of the Sunken Toad", file="plaza.webp", entry="piazza", bg="#2b2620",
         # Estimated by matching the book's map; no numbered plaza image yet.
         pins={"A": (614, 515), "B": (548, 305), "C": (722, 330), "D": (200, 548), "E": (300, 790),
               "F": (596, 705), "G": (840, 405), "H": (930, 560), "I": (752, 190), "J": (1185, 300)}),
    dict(key="bm-central", name="WoF: Dungeon, Central (Well and Fountain)", file="central-dungeon.webp", entry="dungeon", bg="#14110e",
         pins={"r1": (125, 272), "r12": (396, 406), "r13": (818, 219), "r14": (1249, 197), "r15": (716, 744),
               "r16": (1110, 557), "r17": (1497, 634)}),
    dict(key="bm-west", name="WoF: Dungeon, West Wing (Collector and Legion)", file="west-wing.webp", entry="dungeon", bg="#14110e",
         pins={"r2": (1244, 330), "r3": (1443, 321), "r4": (931, 354), "r5": (560, 240), "r6": (976, 111), "r7": (578, 650),
               "r8": (802, 730), "r9": (403, 680), "r10": (1134, 691), "r11": (1472, 632)}),
    dict(key="bm-east", name="WoF: Dungeon, East Wing (Splinterer, Depot, Tomb)", file="east-wing.webp", entry="dungeon", bg="#14110e",
         pins={"r18": (298, 737), "r19": (699, 608), "r20": (262, 325), "r21": (515, 349), "r22": (970, 172), "r23": (1333, 165),
               "r24": (1050, 348), "r25": (1527, 352), "r26": (990, 574), "r27": (1489, 555), "r28": (1429, 636), "r29": (1439, 815)}),
    dict(key="bm-temple", name="WoF: Temple of Tsathoggus", file="temple-of-tsathoggus.webp", entry="dungeon", bg="#14110e",
         pins={"r30": (1208, 556)}),
]
