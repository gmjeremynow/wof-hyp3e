# Actor data for The Well of Frogs (Glourm, Fomalhaut), rules converted to Hyperborea 3e (hyp3e system).
# Each entry: key, name, folder, page, cls ("Fighter 3") or hd ("2+2" / "1d6" for 0-level),
# ac, hp (fixed hp for named NPCs, None for groups that roll on placement),
# attacks [(name, damage, melee|missile, rof, atkMod)], specials [(name, text)],
# ml, sv (None = book gives none), al, plus optional extras.

A = []

def npc(key, name, folder, page, cls=None, hd=None, ac=9, hp=None, attacks=(), specials=(), ml=None,
        sv=None, al="Neutral", gear="", money=None, bio="", unique=False, phenotype="humanoid",
        size="M", svSorcery=None, attrs=None, dispo=0, svFlag=False, img=None):
    A.append(dict(key=key, name=name, folder=folder, page=page, cls=cls, hd=hd, ac=ac, hp=hp,
                  attacks=list(attacks), specials=list(specials), ml=ml, sv=sv, al=al, gear=gear,
                  money=money or {}, bio=bio, unique=unique, phenotype=phenotype, size=size,
                  svSorcery=svSorcery, attrs=attrs or {}, dispo=dispo, svFlag=svFlag, img=img))

L, N, C = "Lawful", "Neutral", "Chaotic"
STICK = ("Stick", "1d4", "melee", "1/1", 0)
DAGGER = ("Dagger", "1d4", "melee", "1/1", 0)
UNARMED = ("Unarmed", "1", "melee", "1/1", 0)
SWORD = ("Sword", "1d6", "melee", "1/1", 0)
BACKSTAB = ("Backstab", "Attacking unaware from behind: double damage (the adventure's value; use the Hyperborea thief or assassin backstab rules if you prefer).")
POISON_BLADE = ("Poisoned blade", "Dagger is coated in poison; victim makes a death saving throw. The adventure does not specify the poison's effect, so choose one.")
LYC = ("Lycanthropy", "A victim wounded by its bite may contract the curse. Hit only by silver or magic weapons (+1 or better).")
DISEASE = ("Disease", "Bitten victims: 1 in 4 chance of a fatal disease, otherwise bedridden for one month.")
FROG = [("Bite", "1d4+1", "melee", "1/1", 0)]
FROG_SP = [("Leaper", "Surprises on 1-3 in 6 and can jump 30 ft."),
           ("Swallow", "A natural attack roll of 17-20 swallows a man-sized victim, who takes 1d6 hp per round inside.")]

ST, PZ, DW, RM, VIS = "Street Encounters", "Court of the Sunken Toad", "Dungeon Wanderers", "Beneath the Square", "The Collector's Visitors"

# ---------------- Street encounters (pp. 6-11) ----------------
npc("commoner", "Townsfolk (0-level)", ST, 6, hd="1d6", attacks=[STICK, ("Thrown stone", "1d2", "missile", "1/1", 0)],
    ml=6, sv=18, bio="Generic locals: brawlers, buskers, onlookers and passers-by. Brawls involve 1d4x10 of them.")
npc("peddler", "Peddler", ST, 7, cls="Fighter 1", hp=5, attacks=[("Mace", "1d6+1", "melee", "1/1", 0)], ml=7, sv=14,
    bio="Sells (1d6) 1-3 equipment, 4-5 weapons and armour, 6 a magic item. Only when selling magic does he bring two guards.", unique=True)
npc("peddler-guard", "Peddler's Guard", ST, 7, cls="Fighter 3", ac=6, attacks=[("Halberd", "1d8+1", "melee", "1/1", 0)], ml=8, sv=12, al=L,
    gear="Chain armour. Pre-rolled hp in the adventure: 21, 12.")
npc("plarate", "Plarate the Philosopher", ST, 7, cls="Assassin 2", hp=8, attacks=[DAGGER], specials=[POISON_BLADE, BACKSTAB], ml=7, sv=14,
    bio="Bearded street philosopher in a toga who teaches by asking questions. Secretly gathers information on the plaza for the Shearing Company and stirs up talk against the Scriveners.", unique=True)
npc("aristocrat", "The \"Aristocrat\"", ST, 7, hd="1d6", hp=6, attacks=[UNARMED], ml=6, sv=18, al=C,
    gear="Greasy gold ring (cursed; see the item The Aristocrat's Ring).",
    bio="Ragged madman who believes himself rich. He throws pebbles and droppings at people as if tossing them alms. His ring caused the madness.", unique=True)
npc("bg-halberdier", "Blackguard Halberdier", ST, 7, cls="Fighter 1", ac=5, attacks=[("Halberd", "1d8+1", "melee", "1/1", 0)], ml=8, sv=14, al=L,
    gear="Chain armour, black uniform.", bio="City watch. Patrols ('dozens') are 8 halberdiers and 4 crossbowmen; 1 in 3 have a captain; 1 in 2 shake the party down for a bribe. Also used for noble escorts.")
npc("bg-crossbow", "Blackguard Crossbowman", ST, 7, cls="Fighter 1", ac=5,
    attacks=[("Crossbow", "1d6+1", "missile", "1/2", 0), DAGGER], ml=8, sv=14, al=L, gear="Chain armour, black uniform.")
npc("bg-captain", "Blackguard Captain", ST, 7, cls="Fighter 3", ac=4, hp=14, attacks=[SWORD], ml=8, sv=12, al=L, gear="Chain armour, shield.")
npc("birte", "Birte", ST, 7, cls="Warlock 1", hp=6, attacks=[DAGGER], ml=7, sv=14,
    bio="Amazon woman who has escaped slavers taking her to a lecherous noble. She wants passage to the northern port of Propyla. Uses the warlock class (fighter/magician), standing in for the original elf.", unique=True)
npc("slaver", "Slaver", ST, 8, cls="Fighter 1", ac=6, attacks=[("Flail", "1d6+1", "melee", "1/1", 0), ("Sling", "1d4", "missile", "1/1", 0)],
    ml=8, sv=14, gear="Leather armour, shield. Pre-rolled hp: 8, 6.")
npc("flora", "Flora the Flower Girl", ST, 8, hd="1d6", attacks=[DAGGER], ml=6, sv=18, al=L,
    gear="Basket of flowers, including one golden rose (see the item Golden Rose).", unique=True)
npc("elias", "Elias Dahar", ST, 8, cls="Fighter 3", ac=3, hp=18, attacks=[("Flail", "1d6+1", "melee", "1/1", 0)], ml=9, sv=12,
    gear="Chain armour, shield +1, green cloak.", money={"gp": 30, "sp": 50},
    bio="Newlywed, lost and looking for the harbour or the nearest tavern.", unique=True)
npc("adelyn", "Adelyn Dahar", ST, 8, cls="Thief 2", ac=7, hp=8, attacks=[SWORD, ("Longbow", "1d6", "missile", "2/1", 0)],
    specials=[BACKSTAB], ml=7, sv=14, gear="Leather armour, silver cloak, silver amulet (25 gp). 3d4 pearls worth 500 gp each sewn into her cloak.",
    money={"sp": 70}, unique=True)
npc("basileo", "Basileo of Brannia", ST, 9, cls="Illusionist 3", ac=6, hp=6, attacks=[DAGGER], ml=7, sv=13, svFlag=True,
    specials=[("Spells", "Memorised (adventure's list; swap in Hyperborea equivalents as needed): L1 hypnotism, detect invisibility, dancing lights; L2 invisibility.")],
    gear="Cloak +3 (protection).", bio="Lanky minstrel who sings about adventurers' strange deaths. Draws a crowd of 1d3x10; 1 in 2 a cutpurse works it.", unique=True)
npc("street-thief", "Cutpurse / Street Thief", ST, 9, cls="Thief 1", ac=7, attacks=[DAGGER], specials=[BACKSTAB, ("Pick pockets", "50% against easy marks when part of the fake wedding party.")],
    ml=7, sv=15, gear="Leather armour or vest.", bio="Used for the minstrel's cutpurse and the fake wedding party (2d6+2 thieves).")
npc("muglav", "Muglav", ST, 8, cls="Cleric 4", ac=2, hp=22, attacks=[("Flail +1", "1d6+2", "melee", "1/1", 1)], ml=9, sv=13, svFlag=True, al=C,
    specials=[("Spells", "Memorised: L1 detect magic, darkness; L2 hold person."),
              ("Hidden agenda", "Cleric of Tsathoggus from a distant city-state, here for the Fasces of Frogs. Joins a party heading into the well and helps while it suits him, without taking undue risks.")],
    gear="Plate armour, shield, olive-green cloak, hidden unholy symbol of Tsathoggus, lamp, oil, rope, potion of healing, scroll (locate object).",
    money={"gp": 666}, bio="Burly, pale man with large, dark, watery eyes. Found examining the well or on his way to it.", unique=True)
npc("nobleman", "Nobleman in a Sedan Chair", ST, 9, cls="Fighter 3", ac=4, hp=15, attacks=[SWORD], ml=8, sv=12, al=L,
    gear="Chain armour, shield.", bio="Curtained sedan chair escorted by 2d6 halberdiers (use Blackguard Halberdier). 1 in 3 his wife is with him.", unique=True)
npc("noble-wife", "Noble's Wife", ST, 9, hd="1d6", hp=4, attacks=[DAGGER], ml=6, sv=18, al=L, unique=True)
npc("novice-assassin", "Novice Assassin", ST, 9, cls="Assassin 1", ac=7, hp=5, attacks=[SWORD, ("Crossbow", "1d6+1", "missile", "1/2", 0)],
    specials=[BACKSTAB], ml=7, sv=15, al=C, dispo=-1,
    bio="Works for the Scriveners (1-3) or the Shearing Company (4-6) and has mistaken a PC for his target. Strikes from range unless the victim is alone.")
npc("orastes", "Orastes", ST, 9, cls="Fighter 3", ac=1, hp=21,
    attacks=[("Flail +1", "1d6+3", "melee", "1/1", 1), ("Crossbow", "1d6+1", "missile", "1/2", 0)], ml=8, sv=12, al=C,
    attrs={"str": 18}, gear="Plate armour +1, shield, black cloak reeking of chicken guts, horn of blasting, potions of giant strength, undead control and healing, a 10,000 gp diamond in his boot. ST 18, CN 16, CH 4.",
    money={"gp": 460}, bio="Squinting, bull-necked half-blood Pict adventurer who has outlived several companies and stole their horn of blasting. Wants to sell it to the Collector.", unique=True)
npc("palm-reader", "Palm Reader", ST, 9, hd="1d6", hp=3, attacks=[DAGGER], ml=6, sv=18, bio="Gaudy old crone; vague readings for 1 gp.", unique=True)
npc("sailor", "Sailor", ST, 9, cls="Fighter 1", ac=7, attacks=[("Scimitar", "1d6", "melee", "1/1", 0)], ml=8, sv=14, gear="Leather armour.",
    bio="2d6 sailors plotting to break into Nero Black's house.")
npc("batros", "Batros the Smuggler", ST, 10, hd="1d6", hp=6, attacks=[DAGGER], ml=6, sv=18,
    gear="1 in 2: 1d2 bottles of tear salt (100 gp each). Also fake remedies at 20 gp a dose.", unique=True)
npc("thug", "Scriveners' Circle Thug", ST, 10, cls="Fighter 1", ac=7, attacks=[("Mace", "1d6+1", "melee", "1/1", 0)], ml=7, sv=13,
    gear="Leather vest.", bio="Appear in groups of 4d4. They beat and rob rather than kill.")
npc("flavio", "Flavio, Spitting Cobra", ST, 10, hd="1", hp=8, ac=7, attacks=[("Bite", "1d3", "melee", "1/1", 0)], ml=7, sv=17, size="S", phenotype="animal",
    specials=[("Poison bite", "The bite is venomous; the adventure gives no further detail. A death saving throw is the natural Hyperborea fit."), ("Blinding spit", "Avoidance saving throw or blinded."),
              ("Hypnotic pattern (1/day)", "Up to 25 HD of onlookers make a sorcery saving throw or stand transfixed.")],
    bio="An intelligent, talking cobra: the real brains behind the 'snake charmer' act. Marco robs the transfixed crowd.", unique=True)
npc("marco", "Marco", ST, 10, hd="1d6", hp=5, attacks=[("Staff", "1d6", "melee", "1/1", 0)], ml=6, sv=18, unique=True,
    bio="Blond youth in turban and loincloth who plays the flute and collects the valuables.")
npc("urchin", "Street Urchin", ST, 10, hd="1d6", attacks=[STICK], ml=6, sv=18, size="S", bio="Ragged children; they know 1d3+1 rumours.")
npc("darius", "Darius (Doppelgänger)", ST, 10, hd="4", hp=24, ac=5, attacks=[("Spear", "1d6", "melee", "1/1", 0), SWORD], ml=10, sv=13, svSorcery=5, al=C,
    specials=[("Shape change", "Can take the form of any man-sized humanoid."), ("Immunities", "Immune to sleep and charm.")],
    bio="Cherubic youth who offers to hire on as a spearman, then murders the party one by one.", unique=True)
npc("drunk", "Drunk / Servant (0-level)", ST, 10, hd="1d6", attacks=[UNARMED], ml=6, sv=18, bio="Unarmed commoners: drunks, house servants, charcoal addicts.")
npc("carouser", "Carousing Adventurer", ST, 11, cls="Fighter 2", ac=2, hp=7, attacks=[("Axe", "1d6", "melee", "1/1", 0)], ml=8, sv=13,
    gear="Plate armour, shield, polished jasper (50 gp), topaz (500 sp), serpentine ring (100 gp).", money={"sp": 30}, unique=True)
npc("bassanio", "Old Bassanio (Weretiger)", ST, 11, hd="5", hp=22, ac=3,
    attacks=[("Claw", "1d4", "melee", "1/1", 0), ("Claw", "1d4", "melee", "1/1", 0), ("Bite", "1d10", "melee", "1/1", 0)],
    specials=[("Surprise", "Surprises on 1-4 in 6."), LYC, ("Wolfsbane", "Must make a saving throw or flee from wolfsbane.")],
    ml=8, sv=12, al=C, gear="Gem-studded gold cat's-head necklace (1000 gp).",
    bio="Kindly old fisherman feeding the cats (+2 to reaction rolls) who flies into a killing rage if a cat is insulted or harmed.", unique=True)

# ---------------- Piazza (pp. 13-16) ----------------
npc("pablo", "Pablo", PZ, 13, cls="Thief 1", ac=7, hp=4, attacks=[DAGGER], ml=7, sv=15, gear="Leather armour.",
    bio="Teenage leader of the urchin gang; takes orders from the Shearing Company.", unique=True)
npc("beatrice", "Beatrice, Priestess of the Sewer-Spirit", PZ, 14, cls="Cleric 1", hp=2, attacks=[("Club", "1d6", "melee", "1/1", 0)], ml=7, sv=15,
    bio="Down-on-her-luck priestess of the sewer-spirit; also works at the Home of Cheap Delights.", unique=True)
npc("loretta", "Loretta Danarosa", PZ, 14, hd="3", hp=12, attacks=[DAGGER], ml=7, sv=14, al=L,
    gear="Silks, gem-studded gold chain (750 gp), onyx earrings (250 gp), ivory bracelet (250 gp), silver headband (50 gp).",
    bio="Noble widow; her son Orlando is missing and she offers 2000 gp for his safe return.", unique=True)
npc("danarosa-guard", "Danarosa Bodyguard", PZ, 14, cls="Fighter 1", ac=4, attacks=[SWORD, ("Spear", "1d6", "melee", "1/1", 0)], ml=8, sv=14, al=L,
    gear="Chain armour, shield.")
npc("barking-dog", "Barking Dog", PZ, 15, cls="Fighter 3", ac=7, hp=16,
    attacks=[("War hammer", "1d4+1", "melee", "1/1", 0), ("Crossbow", "1d6+1", "missile", "1/2", 0)], ml=8, sv=12,
    gear="Leather armour, heavy iron key to the kennel trapdoor (always on him).",
    bio="Stout Kimmerian former gladiator who owns the tavern. On good terms with the Scriveners but not beholden to them. Opens the trapdoor to the Collector for 500 gp.", unique=True)
npc("fighting-dog", "Fighting Dog", PZ, 15, hd="2+2", ac=6, attacks=[("Bite", "2d4", "melee", "1/1", 0)], ml=11, sv=16, phenotype="animal", dispo=-1)
npc("nero-black", "Nero Black", PZ, 15, cls="Fighter 3", ac=2, hp=15, attacks=[("Sword +1", "1d6+1", "melee", "1/1", 1)], ml=8, sv=12,
    specials=[("Ring of regeneration", "Worn on a toe under his boot: regains 1 hp per round and will rise again from death.")],
    gear="Chain armour +1, shield +1. Hidden treasure in his bedroom (see location F).",
    bio="Retired sea raider who hates urchins, noise, strangers and everyone else. Flattery earns 1d2 rumours.", unique=True)
npc("viza", "Viza the Mermaid", PZ, 15, hd="1", hp=2, ac=6, attacks=[UNARMED], ml=8, sv=17, unique=True,
    bio="Held captive for years in Nero Black's cellar; in poor condition.")
for k, nm, hp_, al_ in [("alcino", "Alcino", 11, N), ("bastian", "Bastian", 12, N), ("noxor", "Noxor", 6, C), ("quintus", "Quintus", 15, N)]:
    npc(k, f"{nm} (Brothel Legbreaker)", PZ, 15, cls="Fighter 2", ac=5, hp=hp_, attacks=[SWORD, DAGGER], ml=8, sv=13, al=al_,
        gear="Chain armour.", bio="One of four Scriveners' Circle enforcers at the Home of Cheap Delights. Suspicious of anyone asking too many questions.", unique=True)
npc("initiate", "Initiate of the Golden Calf", PZ, 16, hd="1d6",
    attacks=[UNARMED, ("Staff", "1d6", "melee", "1/1", 0), ("Whip", "1d4", "melee", "1/1", 0)], ml=8, sv=18, al=L,
    bio="Self-flagellating mystery cultists; 2d6x10 present.")
npc("carbone", "Dottore Carbone", PZ, 16, cls="Thief 3", ac=7, hp=8, attacks=[DAGGER], specials=[POISON_BLADE, BACKSTAB], ml=7, sv=13,
    gear="Leather armour, beaked plague mask, 3d4 doses of lotus coal.", bio="Lotus-coal pusher at the top of the stairs, backed by the Scriveners' Circle. First dose 10 gp.", unique=True)

# ---------------- Dungeon wanderers (pp. 17-18) ----------------
npc("bandit", "Bandit", DW, 17, hd="1", ac=7, attacks=[DAGGER], ml=7, sv=17, gear="Leather armour.",
    bio="Affiliation (1d6): 1-2 Scriveners' Circle, 3-4 Shearing Company, 5-6 freelancers.", dispo=-1)
npc("beggar", "Beggar", DW, 17, hd="1d6", attacks=[("Club", "1d6", "melee", "1/1", 0)], ml=6, sv=18)
npc("carrion-creeper", "Carrion Creeper", DW, 17, hd="2+4", ac=7, phenotype="monster", dispo=-1,
    attacks=[("Bite", "1", "melee", "1/1", 0), ("Tentacles (x8)", "0", "melee", "8/1", 0)],
    specials=[("Paralysing tentacles", "Each tentacle hit paralyses for 2d6 turns. The adventure lists no saving throw; allow a death save (paralysis) if you like.")], ml=9, sv=14)
npc("gel-cube", "Gelatinous Cube", DW, 17, hd="4", ac=8, phenotype="monster", size="L", dispo=-1,
    attacks=[("Pseudopod", "2d4", "melee", "1/1", 0)],
    specials=[("Paralysis", "A hit paralyses for 6 turns (the adventure lists no saving throw); paralysed victims are engulfed and take 2d6 hp per round."),
              ("Surprise", "Surprises on 1-4 in 6."), ("Immunities", "Immune to cold and lightning.")], ml=12, sv=13)
npc("ghoul", "Ghoul", DW, 18, hd="2", ac=6, phenotype="undead", al=C, dispo=-1,
    attacks=[("Claw", "1d3", "melee", "1/1", 0), ("Claw", "1d3", "melee", "1/1", 0), ("Bite", "1d4", "melee", "1/1", 0)],
    specials=[("Paralysis", "Each hit paralyses for 3d6 turns. The adventure lists no saving throw; allow a death save (paralysis) if you like.")], ml=9, sv=16)
npc("grey-ooze", "Grey Ooze", DW, 18, hd="3", ac=8, phenotype="monster", dispo=-1, attacks=[("Ooze", "2d6", "melee", "1/1", 0)],
    specials=[("Clinging acid", "Sticks to a victim it hits; metal it touches is eaten away unless the item passes a saving throw."),
              ("Immunities", "Immune to spells, fire and cold.")], ml=12, sv=14)
npc("rat-swarm", "Rat Swarm (per 10 rats)", DW, 18, hd="1", ac=9, phenotype="animal", size="S", dispo=-1,
    attacks=[("Bites", "1d6", "melee", "1/1", 0)], specials=[DISEASE, ("Swarm", "Each 10 rats count as 1 HD with one attack. 5d10 rats appear. Saving throw: 18 minus HD.")], ml=5, sv=17)
npc("giant-rat", "Giant Rat", DW, 18, hd="1d4", ac=7, phenotype="animal", size="S", dispo=-1, attacks=[("Bite", "1d3", "melee", "1/1", 0)],
    specials=[DISEASE], ml=7, sv=18, bio="½ HD. Also found in rooms 12, 18 and 19.")
npc("robber-fly", "Giant Robber Fly", DW, 18, hd="2", ac=6, phenotype="monster", dispo=-1, attacks=[("Bite", "1d6", "melee", "1/1", 0)],
    specials=[("Leap", "Leaps 30 ft to attack; surprises on 1-4 in 6.")], ml=8, sv=16)
npc("shadow", "Shadow", DW, 18, hd="2+2", ac=7, phenotype="undead", al=C, dispo=-1, attacks=[("Touch", "1d4", "melee", "1/1", 1)],
    specials=[("Strength drain", "Each touch also drains strength (the adventure gives no amount; use the Hyperborea shadow or 1 point per hit)."),
              ("Surprise", "Surprises on 1-5 in 6. +1 to hit.")], ml=12, sv=14)
npc("giant-shrew", "Giant Shrew", DW, 18, hd="1", ac=4, phenotype="animal", size="S", dispo=-1,
    attacks=[("Bite", "1d6", "melee", "1/1", 0), ("Bite", "1d6", "melee", "1/1", 0)],
    specials=[("Lightning quick", "Always wins initiative on its first attack and gets +1 initiative on its second."),
              ("Frenzy", "Creatures of 3 HD or less make a death saving throw or flee in panic.")], ml=10, sv=17)
npc("skeleton", "Skeleton", DW, 18, hd="1", ac=7, phenotype="undead", al=C, dispo=-1, attacks=[("Strike / sword", "1d6", "melee", "1/1", 0)], ml=12, sv=17)
npc("spider", "Man-Sized Spider", DW, 18, hd="2+2", ac=7, phenotype="monster", dispo=-1, attacks=[("Bite", "1d6", "melee", "1/1", 0)],
    specials=[("Poison", "Death saving throw at +2 or die in 1d4 turns."), ("Surprise", "Surprises on 1-4 in 6.")], ml=7, sv=16)
npc("stirge", "Stirge", DW, 18, hd="1+1", ac=7, phenotype="monster", size="S", dispo=-1, attacks=[("Proboscis", "1d3", "melee", "1/1", 0)],
    specials=[("Blood drain", "After a hit it stays attached and drains 1d3 hp per round. Add +2 to hit on its first attack.")], ml=9, sv=17)
npc("zombie", "Zombie", DW, 18, hd="2", ac=8, phenotype="undead", al=C, dispo=-1, attacks=[("Strike", "1d8", "melee", "1/1", 0)], ml=12, sv=16)

# ---------------- Beneath the Square (pp. 19-30) ----------------
npc("giant-frog", "Giant Frog", RM, 19, hd="2+2", ac=7, phenotype="animal", dispo=-1, attacks=FROG, specials=FROG_SP, ml=6, sv=14,
    bio="Lurks in the well (1b), the flooded hole (11) and the temple lake (30).")
npc("chained-fiend", "Chained Skeleton (Trix, Glix or Vix)", RM, 21, hd="2+1", ac=7, phenotype="undead", al=C, dispo=-1,
    attacks=[("Claw", "1d4", "melee", "1/1", 0), ("Claw", "1d4", "melee", "1/1", 0), ("Bite", "1d4", "melee", "1/1", 0)], ml=9, sv=15,
    bio="Three chained skeletons, each begging for release and calling the other two demons. Freeing one frees all three, and they attack. Pre-rolled hp: 11, 10, 10.")
npc("old-man", "Old Man with the Bundle", RM, 21, hd="1d6", hp=4, attacks=[("Club", "1d6", "melee", "1/1", 0)], ml=6, sv=18, unique=True,
    bio="Has waited so long to see the Collector he has lost track of time. His precious bundle is painted rat skulls.")
npc("vinicius", "Vinicius the Guardian", RM, 21, cls="Fighter 3", ac=0, hp=20, attacks=[("Long sword +2", "1d8+2", "melee", "1/1", 2)], ml=10, sv=12, al=L,
    gear="Plate armour +1, shield +1, potion of healing, potion of giant strength.", bio="Veteran legionnaire at the Collector's door.", unique=True)
npc("baldassare", "Baldassare, Bearer of Three Powers", VIS, 21, cls="Magician 4", ac=6, hp=11, attacks=[DAGGER], ml=9, sv=12, svFlag=True,
    specials=[("Spells", "Memorised: L1 hold portal, read magic, unseen servant; L2 ESP, phantasmal forces.")],
    gear="Ring of protection +3, elegant purple cloak, ring of mammal control, ring of telekinesis, potion of treasure finding.", money={"gp": 200},
    bio="Wants to trade the ring of telekinesis for scrolls of 3rd-level spells.", unique=True)
npc("brigid", "Brigid Boru", VIS, 21, cls="Thief 4", ac=6, hp=9, attacks=[SWORD, DAGGER], specials=[POISON_BLADE, BACKSTAB], ml=6, sv=12, attrs={"dex": 17},
    gear="Leather armour, worn green cloak, bag of holding with a gem-studded codex (800 gp), 3 aquamarines (500 gp each) hidden in her boots. DX 17.",
    bio="Fire-haired Kelt from Pentastadion with a heavy accent, selling the last copy of a rare codex rescued from a cloister fire.", unique=True)
npc("jacopo", "Jovial Jacopo", VIS, 22, cls="Fighter 1", ac=6, hp=6, attacks=[("Flail", "1d6+1", "melee", "1/1", 0)], ml=7, sv=14,
    gear="Elegant clothes, golden bracers (300 gp), scroll of protection from magic.",
    bio="Cheerful pot-bellied slaver. Brings a chained Viking prince and a mi-go in a stasis cage to sell.", unique=True)
npc("jacopo-guard", "Jacopo's Bodyguard", VIS, 22, cls="Fighter 3", ac=4, attacks=[("Spear", "1d6", "melee", "1/1", 0), SWORD], ml=8, sv=12,
    gear="Chain armour, shield. Pre-rolled hp: 12, 16.")
npc("tharkand", "Tharkand, Viking Prince", VIS, 22, cls="Fighter 3", hp=13, attacks=[UNARMED], ml=8, sv=12, al=L, unique=True,
    bio="Captive Viking prince from the Isles of Rik, in chains, offered for sale by Jacopo.")
npc("fairy", "Mi-Go Specimen (Stasis Cage)", VIS, 22, hd="1", hp=3, ac=3, attacks=[UNARMED], ml=5, sv=17, size="S", phenotype="monster", unique=True,
    specials=[("Stasis cage", "Held inert in a stasis cage; harmless until someone opens it. Placeholder statistics carried over from the creature it replaces; swap in Hyperborea mi-go statistics if you have them.")],
    bio="Replaces the original caged fairy. An alien curiosity Jacopo hopes the Collector will covet.")
npc("aida", "Aida Farnese, the Collector", RM, 22, cls="Magician 6", ac=6, hp=13, attacks=[DAGGER], ml=9, sv=9, al=L,
    specials=[("Spells", "Memorised: L1 charm person, detect magic, hold portal, unseen servant; L2 continual light, invisibility, locate object; L3 hold person, monster summoning I."),
              ("Wand of polymorph", "10 charges.")],
    gear="Ring of protection +3, wand of polymorph (10 charges), silver key to her chests, diadem (800 gp), pearl chains (400 gp). CH 18.",
    bio="Dazzling, capricious collector of beautiful and strange things, including people (CH 16+). Prefers deals to violence, but thieves die or join the collection.", unique=True)
npc("lion-statue", "Man-Headed Lion Statue", RM, 23, hd="5", ac=4, phenotype="construct", size="L", dispo=-1,
    attacks=[("Claw", "1d6", "melee", "1/1", 0), ("Claw", "1d6", "melee", "1/1", 0)],
    specials=[("Fire breath", "2d6 hp, usable once every 3 rounds (avoidance saving throw is not mentioned in the adventure).")], ml=12, sv=12,
    bio="Four serve the Collector. Pre-rolled hp: 28, 19, 24, 22.")
npc("collector-servant", "Collector's Servant", RM, 23, hd="1d6", attacks=[UNARMED], ml=12, sv=18,
    bio="Loinclothed youths and maidens who serve with unnatural delight. Morale 12 only while Aida lives.")
npc("mimic", "Mimic", RM, 23, hd="7", hp=18, ac=6, phenotype="monster", dispo=-1, attacks=[("Pseudopod", "3d4", "melee", "1/1", 0)],
    specials=[("Glue", "A hit glues the victim fast; a test of strength (open doors) frees them.")], ml=9, sv=9, unique=True,
    bio="Disguised as the small chest inside the decoy chest.")
npc("legionary", "Skeletal Legionary", RM, 24, cls="Fighter 1", ac=4, phenotype="undead", al=C, dispo=-1,
    attacks=[("Spear", "1d6", "melee", "1/1", 0), ("Gladius", "1d6", "melee", "1/1", 0)], ml=12, sv=15,
    gear="Dusty but serviceable chain armour and shield.", bio="A full century (100) sleeps in the barracks. Disturbing a niche wakes 3d4; blowing the horn wakes them all.")
npc("amnesiac", "The Amnesiac", RM, 25, hd="1d6", hp=3, attacks=[UNARMED], ml=6, sv=18, unique=True,
    specials=[("Wand of magic missiles", "2d4+2 charges; he remembers only its command word and will use it to protect it.")])
for k, nm, hp_, atks in [("donatello", "Gullet", 5, [("Staff", "1d6", "melee", "1/1", 0)]),
                         ("leonardo", "Wart", 9, [("Swords (pair)", "1d6", "melee", "2/1", 0)]),
                         ("michelangelo", "Bloat", 4, [("Flails (pair)", "1d6+1", "melee", "2/1", 0)]),
                         ("raffaello", "Slick", 7, [("Daggers (pair)", "1d4", "melee", "2/1", 0)])]:
    npc(k, f"{nm} the Frogman", RM, 26, hd="1+1", hp=hp_, ac=5, phenotype="humanoid", al=C, dispo=-1, attacks=atks, ml=9, sv=16, unique=True,
        bio="One of four Tsathoggus-touched frogmen raised by the Splinterer as his own children (names are new; the original ones were a joke). Bloodthirsty man-eaters wallowing in the fountain (room 17).")
npc("splinterer", "\"The Splinterer\" (Wererat)", RM, 26, hd="3", hp=17, ac=6, al=C, dispo=-1,
    attacks=[SWORD, ("Bite", "1d4", "melee", "1/1", 0)],
    specials=[("Surprise", "Surprises on 1-4 in 6."), LYC, ("Call rats", "Summons 1d2 giant rats."),
              ("Cowardly", "Prowls only in thick fog and avoids groups with more than one adult. Keeps the key to room 18's east door.")],
    ml=6, sv=14, unique=True, bio="Child-stealing wererat. 1 in 3 when met in the streets he already carries a child home.")
npc("child", "Captive Child", RM, 26, hd="1d6", attacks=[UNARMED], ml=5, sv=18, size="S", bio="2d4+1 caged children in the Splinterer's lair.")
npc("hag", "The Hag", RM, 27, cls="Witch 1", hp=1, attacks=[DAGGER], ml=7, sv=15,
    specials=[("Spells", "Memorised: L1 magic missile.")], gear="Key to the reinforced door (on a neck chain); poisons, sleeping dust, love philtres, one flask of tear salt.",
    bio="Stooped old brewer of elixirs for the brothel and the Scriveners. Class changed from magic-user to witch for flavour.", unique=True)
npc("green-slime", "Green Slime", RM, 27, hd="2", ac=9, hp=12, phenotype="monster", dispo=-1, attacks=[("Slime", "0", "melee", "1/1", 0)],
    specials=[("Transformation", "A victim turns into green slime in 1d4+1 rounds."), ("Vulnerabilities", "Harmed only by fire and cold. Dissolves metal and wood in 6 rounds."),
              ("No AC", "It has no AC in the adventure; it simply drops from the ceiling.")], ml=12, sv=16, unique=True)
npc("mummy", "Mummy of the Frog-Warlord", RM, 28, hd="6+4", hp=30, ac=3, phenotype="undead", al=C, dispo=-1,
    attacks=[("Claw", "1d12", "melee", "1/1", 1)],
    specials=[("Terror", "On first sight: death saving throw (paralysis) or unable to attack for 1d4 rounds or until attacked."),
              ("Mummy rot", "Prevents magical healing; natural recovery at one-tenth speed."),
              ("Resilience", "+1 to hit (built in). Vulnerable to fire and magic. Immune to sleep, charm and hold.")],
    ml=12, sv=11, unique=True, gear="Grasps the Fasces of Frogs.")
npc("bullfrog", "Giant Bullfrog of Tsathoggus", RM, 30, hd="6+2", hp=33, ac=5, phenotype="animal", size="L", al=C, dispo=-1,
    attacks=[("Ram", "1d6", "melee", "1/1", 0), ("Bite", "2d4", "melee", "1/1", 0)],
    specials=[("Surprise", "Surprises on 1-3 in 6."), ("Swallow", "A natural 16-20 swallows a victim, who takes 2d6 hp per round inside.")],
    ml=8, sv=9, unique=True, bio="Dreams in the depths of the temple lake; each second round of battle there is a 1 in 6 chance it wakes.")
