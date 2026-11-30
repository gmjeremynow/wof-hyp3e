#!/usr/bin/env python3
"""Build the wof-hyp3e Foundry module: content.json + importer + map assets."""
import hashlib, json, re, glob, os, shutil, html as H
from PIL import Image
import actors, journals, extras

MOD = "wof-hyp3e"
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.abspath(os.path.join(HERE, "..", ".."))          # repo root = module root
RAW = os.path.join(HERE, "..", "source-maps")
# Class tables come from the hyp3e system source: clone https://github.com/thurianknight/hyp3e
CLASSDIR = os.environ.get("HYP3E_CLASSES", os.path.join(HERE, "..", "..", "..", "hyp3e", "compendium-src", "hyp3e-character-classes"))
B62 = "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"

def gid(*parts):
    n = int(hashlib.sha1(("wof:" + ":".join(parts)).encode()).hexdigest(), 16)
    s = ""
    for _ in range(16):
        n, r = divmod(n, 62); s += B62[r]
    return s

# ---------- class tables from the hyp3e system ----------
CLS = {}
if not glob.glob(CLASSDIR + "/*.json"):
    raise SystemExit(f"hyp3e class data not found at {CLASSDIR}. Clone thurianknight/hyp3e next to this repo or set HYP3E_CLASSES.")
for f in glob.glob(CLASSDIR + "/*.json"):
    d = json.load(open(f)); CLS[d["name"]] = d["system"]

# ---------- folders ----------
FOLDERS = []
def folder(key, name, type_, parent=None, color="#2f5d3a"):
    fid = gid("folder", type_, key)
    FOLDERS.append({"_id": fid, "name": name, "type": type_, "folder": parent, "sorting": "a", "color": color, "sort": len(FOLDERS) * 10})
    return fid
ROOT = {t: folder("root", "The Well of Frogs", t) for t in ["Actor", "Item", "JournalEntry", "RollTable", "Scene"]}
AFOLD = {}
for n in [actors.ST, actors.PZ, actors.DW, actors.RM, actors.VIS]:
    AFOLD[n] = folder(n, n, "Actor", ROOT["Actor"])

# ---------- id maps for link resolution ----------
AID = {a["key"]: gid("actor", a["key"]) for a in actors.A}
ANAME = {a["key"]: a["name"] for a in actors.A}
IID = {i["key"]: gid("item", i["key"]) for i in extras.ITEMS}
INAME = {i["key"]: i["name"] for i in extras.ITEMS}
TID = {t["key"]: gid("table", t["key"]) for t in extras.T}
TNAME = {t["key"]: t["name"] for t in extras.T}
JID = {j["key"]: gid("journal", j["key"]) for j in journals.J}
PID, PNAME = {}, {}
for j in journals.J:
    for p in j["pages"]:
        PID[(j["key"], p["key"])] = gid("page", j["key"], p["key"]); PNAME[(j["key"], p["key"])] = p["name"]

def link(text):
    def r(m):
        kind, key = m.group(1), m.group(2)
        if kind == "a": return f"@UUID[Actor.{AID[key]}]{{{ANAME[key]}}}"
        if kind == "i": return f"@UUID[Item.{IID[key]}]{{{INAME[key]}}}"
        if kind == "t": return f"@UUID[RollTable.{TID[key]}]{{{TNAME[key]}}}"
        if kind == "p":
            e, p = key.split("/")
            return f"@UUID[JournalEntry.{JID[e]}.JournalEntryPage.{PID[(e, p)]}]{{{PNAME[(e, p)]}}}"
    return re.sub(r"\[\[([aitp]):([^\]]+)\]\]", r, text)

def plain(s):
    s = re.sub(r"@UUID\[[^\]]+\]\{([^}]*)\}", r"\1", s)
    return H.unescape(re.sub(r"<[^>]+>", "", s)).strip()

def pagelink(p):
    return f"<p><em>Source: The Well of Frogs, p. {p}.</em></p>"

# ---------- actors ----------
def hd_formula(hd):
    if hd is None: return ""
    if hd.startswith("1d"): return hd
    m = re.fullmatch(r"(\d+)(?:\+(\d+))?", hd)
    n, plus = int(m.group(1)), m.group(2)
    return f"{n}d8" + (f"+{plus}" if plus else "")

def avg(formula):
    tot = 0
    for t in re.findall(r"[+-]?[^+-]+", formula.replace(" ", "")):
        sign = -1 if t.startswith("-") else 1; t = t.lstrip("+-")
        if "d" in t:
            n, s = t.split("d"); tot += sign * int(n or 1) * (int(s) + 1) / 2
        else: tot += sign * int(t)
    return max(1, int(tot))

HUMANOID_MONSTERS = {"darius", "bassanio", "splinterer", "donatello", "leonardo", "michelangelo", "raffaello", "legionary"}
def actor_doc(a):
    aid = AID[a["key"]]
    sv = a["sv"] if a["sv"] is not None else 16
    saves = {k: sv for k in ["base", "death", "device", "transformation", "avoidance", "sorcery"]}
    fa = ca = ta = None; hd = ""; npc_type = "npc"
    if a["cls"]:
        cname, lvl = a["cls"].rsplit(" ", 1)
        c = CLS[cname]; la = c["levelAdvancement"][lvl]
        fa, ca, ta = la["fa"], la["ca"], la["ta"]
        for k, v in c["saves"].items():
            if k != "base": saves[k] = sv + (v - c["saves"]["base"])
        hd = f"{lvl}d{c['hitDie'].split('d')[1]}"
        cls_label = f"{cname} {lvl}"
    else:
        hd = hd_formula(a["hd"])
        m = re.match(r"(\d+)", a["hd"])
        fa = 0 if a["hd"].startswith("1d") else int(m.group(1))
        cls_label = "0-level" if a["hd"] in ("1d6",) and a["phenotype"] == "humanoid" else f"HD {a['hd'] if a['hd'] != '1d4' else '½'}"
    if a["phenotype"] != "humanoid" or a["key"] in HUMANOID_MONSTERS: npc_type = "monster"
    if a["svSorcery"] is not None: saves["sorcery"] = a["svSorcery"]
    hp = a["hp"] if a["hp"] is not None else avg(hd)
    unique = a["unique"]
    roll = a["hp"] is None

    items = []
    for i, (nm, dmg, kind, rof, atk) in enumerate(a["attacks"]):
        items.append({
            "_id": gid("aitem", a["key"], "atk", str(i)), "name": nm, "type": "weapon",
            "img": "icons/svg/sword.svg" if kind == "melee" else "icons/svg/target.svg",
            "system": {"type": kind, "melee": kind == "melee", "missile": kind == "missile",
                       "formula": "1d20 + @str.atkMod" if kind == "melee" else "1d20 + @dex.atkMod",
                       "atkRoll": True, "damage": dmg, "atkMod": atk, "rof": rof, "equipped": True,
                       "description": f"<p>Attack from the adventure: {nm}, {dmg} damage" + (f", {rof}" if rof != "1/1" else "") + (f", {atk:+d} to hit" if atk else "") + ".</p>"}})
    for i, (nm, txt) in enumerate(a["specials"]):
        items.append({"_id": gid("aitem", a["key"], "feat", str(i)), "name": nm, "type": "feature", "img": "icons/svg/book.svg",
                      "system": {"description": f"<p>{H.escape(txt)}</p>"}})

    bio = ""
    if a["bio"]: bio += f"<p>{H.escape(a['bio'])}</p>"
    bio += f"<p><strong>{cls_label}</strong>, AC {a['ac']}, ML {a['ml']}, SV {sv}"
    if a["svSorcery"] is not None: bio += f" ({a['svSorcery']} vs. sorcery)"
    bio += f", {a['al']}.</p>"
    if a["gear"]: bio += f"<p><strong>Gear and treasure:</strong> {H.escape(a['gear'])}</p>"
    if a["svFlag"]: bio += "<p><em>Conversion note: the adventure gives no saving throw for this NPC; the value here was chosen to match comparable NPCs. Adjust as needed.</em></p>"
    if roll: bio += "<p><em>Hit points roll from the HD formula when a token is placed.</em></p>"
    bio += pagelink(a["page"])

    money = {k: {"value": "0"} for k in ["cp", "sp", "ep", "gp", "pp"]}
    for k, v in a["money"].items(): money[k] = {"value": str(v)}
    img = {"undead": "icons/svg/skull.svg"}.get(a["phenotype"], "icons/svg/mystery-man.svg" if a["phenotype"] == "humanoid" else "icons/svg/terror.svg")
    attrs = {"str": {"value": a["attrs"].get("str", 10), "curr": a["attrs"].get("str", 10)},
             "dex": {"value": a["attrs"].get("dex", 10), "curr": a["attrs"].get("dex", 10)}}
    return {
        "_id": aid, "name": a["name"], "type": "npc", "img": img, "folder": AFOLD[a["folder"]],
        "system": {
            "hd": hd, "rollHD": roll, "hp": {"value": hp, "max": hp, "min": 0, "tempHp": 0},
            "ac": {"value": a["ac"], "dr": 0}, "fa": fa or 0, "fightingAbility": {"value": fa or 0},
            "ca": ca, "castingAbility": {"value": ca}, "ta": ta, "turningAbility": {"value": ta},
            "saves": {k: {"value": v, "curr": v} for k, v in saves.items()},
            "morale": a["ml"], "alignment": a["al"], "biography": bio, "treasure": H.escape(a["gear"]),
            "size": a["size"], "phenotype": a["phenotype"], "npcType": npc_type, "attributes": attrs, "money": money,
            "xp": "", "atkRate": "1/1",
        },
        "items": items,
        "prototypeToken": {"name": a["name"], "actorLink": unique, "disposition": a["dispo"], "displayName": 20, "displayBars": 20,
                           "bar1": {"attribute": "hp"}, "texture": {"src": img}},
        "flags": {MOD: {"key": a["key"]}},
    }

ACTORS = [actor_doc(a) for a in actors.A]

# ---------- items ----------
ITEMS = []
for it in extras.ITEMS:
    sysd = {"description": link(it["desc"]) + pagelink(it["page"])}
    if it.get("real"):
        sysd.update({"identified": False, "realName": it["realName"], "realDescription": it["real"] + pagelink(it["page"]),
                     "itemAlias": it["name"], "aliasDescription": it["desc"]})
    if it.get("cost"): sysd["cost"] = it["cost"]
    if it["type"] == "weapon":
        sysd.update({"type": "melee", "melee": True, "missile": False, "formula": "1d20 + @str.atkMod", "atkRoll": True,
                     "damage": f"{it['damage']}+{it['dmgMod']}", "atkMod": it["atkMod"], "rof": "1/1"})
    ITEMS.append({"_id": IID[it["key"]], "name": it["name"] if not it.get("real") else it["realName"], "type": it["type"],
                  "img": "icons/svg/sword.svg" if it["type"] == "weapon" else "icons/svg/item-bag.svg",
                  "folder": ROOT["Item"], "system": sysd, "flags": {MOD: {"key": it["key"]}}})

# ---------- journals ----------
JOURNALS = []
for j in journals.J:
    pages = []
    for n, p in enumerate(j["pages"]):
        pages.append({"_id": PID[(j["key"], p["key"])], "name": p["name"], "type": "text", "sort": (n + 1) * 100,
                      "title": {"show": True, "level": 1}, "text": {"format": 1, "content": link(p["html"])}})
    JOURNALS.append({"_id": JID[j["key"]], "name": j["name"], "folder": ROOT["JournalEntry"], "pages": pages,
                     "flags": {MOD: {"key": j["key"]}}})

# ---------- tables ----------
def uuid_of(ref):
    kind, key = ref.split(":", 1)
    if kind == "a": return f"Actor.{AID[key]}"
    if kind == "i": return f"Item.{IID[key]}"
    if kind == "t": return f"RollTable.{TID[key]}"
    e, p = key.split("/")
    return f"JournalEntry.{JID[e]}.JournalEntryPage.{PID[(e, p)]}"

ROW_IMG = {"a": "icons/svg/mystery-man.svg", "p": "icons/svg/book.svg", "t": "icons/svg/d20-grey.svg", "i": "icons/svg/item-bag.svg"}
TABLES = []
for t in extras.T:
    res = []
    for n, (lo, hi, name, desc, ref) in enumerate(t["rows"]):
        r = {"_id": gid("tres", t["key"], str(n)), "name": name, "description": link(desc) if desc else "",
             "range": [lo, hi], "weight": hi - lo + 1, "drawn": False}
        if ref:
            r.update({"type": "document", "documentUuid": uuid_of(ref), "img": ROW_IMG[ref[0]]})
        else:
            r.update({"type": "text", "img": "icons/svg/d20-black.svg"})
        res.append(r)
    TABLES.append({"_id": TID[t["key"]], "name": t["name"], "formula": t["formula"], "replacement": True, "displayRoll": True,
                   "description": t["desc"], "folder": ROOT["RollTable"], "results": res, "img": "icons/svg/d20-grey.svg",
                   "flags": {MOD: {"key": t["key"]}}})

# ---------- scenes and assets ----------
os.makedirs(OUT + "/assets/maps", exist_ok=True)
pz = Image.open(RAW + "/piazza.png").convert("RGB")
pz.save(OUT + "/assets/maps/piazza-dei-rospi.webp", quality=90)
dg = Image.open(RAW + "/dungeon.png").convert("RGB")
DS = 2
dg = dg.resize((dg.width * DS, dg.height * DS), Image.LANCZOS)
dg.save(OUT + "/assets/maps/beneath-the-square.webp", quality=90)

def note(key, entry, pkey, x, y, label, scale=1):
    return {"_id": gid("note", key, entry, pkey), "entryId": JID[entry], "pageId": PID[(entry, pkey)],
            "x": int(x * scale), "y": int(y * scale), "texture": {"src": "icons/svg/book.svg", "tint": "#e8d27a"},
            "iconSize": 40, "text": label, "fontSize": 24, "textAnchor": 1, "global": False}

def scene(key, name, src, w, h, notes, sort):
    # v13 reads "background"; v14 stores the image on the scene's Level instead.
    lvl = gid("level", key)
    return {"_id": gid("scene", key), "name": name, "folder": ROOT["Scene"], "navigation": True, "sort": sort,
            "background": {"src": src},
            "levels": [{"_id": lvl, "name": "Ground", "background": {"src": src}}], "initialLevel": lvl, "width": w, "height": h, "padding": 0, "backgroundColor": "#ffffff",
            "grid": {"type": 0, "size": 50, "distance": 5, "units": "ft"}, "tokenVision": False,
            "fog": {"exploration": False}, "notes": notes, "flags": {MOD: {"key": key}}}

pz_notes = [note("pz", "piazza", k, x, y, PNAME[("piazza", k)].split(".")[0]) for k, (x, y) in extras.PIAZZA_NOTES.items()]
dg_notes = [note("dg", "dungeon", k, x, y, k[1:], DS) for k, (x, y) in extras.DUNGEON_NOTES.items()]
dg_notes += [note("dgp", "piazza", k, x, y, k, DS) for k, (x, y) in extras.DUNGEON_PIAZZA_NOTES.items()]
SCENES = [scene("piazza", "WoF: Book Map, Court of the Sunken Toad", f"modules/{MOD}/assets/maps/piazza-dei-rospi.webp", pz.width, pz.height, pz_notes, 900),
          scene("dungeon", "WoF: Book Map, Beneath the Square", f"modules/{MOD}/assets/maps/beneath-the-square.webp", dg.width, dg.height, dg_notes, 910)]
SCENES[0]["navigation"] = SCENES[1]["navigation"] = False

# Painted battle maps
BMDIR = os.path.join(RAW, "new")
for n, bm in enumerate(extras.BATTLEMAPS):
    im = Image.open(os.path.join(BMDIR, bm["file"]))
    shutil.copyfile(os.path.join(BMDIR, bm["file"]), OUT + "/assets/maps/" + bm["file"])
    k = extras.BATTLEMAP_SCALE
    notes = [note(bm["key"], bm["entry"], pk, x, y, PNAME[(bm["entry"], pk)].split(".")[0], k) for pk, (x, y) in bm["pins"].items()]
    sc = scene(bm["key"], bm["name"], f"modules/{MOD}/assets/maps/{bm['file']}", im.width * k, im.height * k, notes, (n + 1) * 100)
    sc["grid"] = {"type": 1, "size": 100, "distance": 5, "units": "ft"}
    sc["backgroundColor"] = bm["bg"]
    for nt in sc["notes"]:
        nt["iconSize"] = 64; nt["fontSize"] = 32
    SCENES.append(sc)

content = {"module": MOD, "version": "0.1.0", "folders": FOLDERS, "items": ITEMS, "actors": ACTORS,
           "journals": JOURNALS, "tables": TABLES, "scenes": SCENES, "introJournal": JID["intro"]}
os.makedirs(OUT + "/data", exist_ok=True)
json.dump(content, open(OUT + "/data/content.json", "w"), indent=1, ensure_ascii=False)

# sanity: unresolved tokens
blob = json.dumps(content)
assert "[[" not in blob, re.findall(r"\[\[[^\]]+\]\]", blob)[:5]
print("actors", len(ACTORS), "items", len(ITEMS), "journals", len(JOURNALS), "pages", sum(len(j["pages"]) for j in JOURNALS),
      "tables", len(TABLES), "scenes", len(SCENES), "notes", len(pz_notes) + len(dg_notes))
