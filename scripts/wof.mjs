/**
 * The Well of Frogs (Hyperborea 3e) - content importer.
 * Ships all documents as JSON and creates them in the world with fixed IDs,
 * so journal links, table links and map pins resolve. Re-running only adds
 * documents that are missing, so it is safe to use after deleting something.
 */
const MODULE_ID = "wof-hyp3e";

class WofImportMenu extends foundry.applications.api.ApplicationV2 {
  async render() {
    await importContent({ ask: true });
    return this;
  }
}

Hooks.once("init", () => {
  game.settings.register(MODULE_ID, "imported", { scope: "world", config: false, type: Boolean, default: false });
  game.settings.registerMenu(MODULE_ID, "importMenu", {
    name: "Import adventure content",
    label: "Import / Restore",
    hint: "Creates any missing Well of Frogs folders, actors, items, journals, roll tables and scenes in this world. Existing documents are left alone.",
    icon: "fas fa-file-import",
    type: WofImportMenu,
    restricted: true
  });
  game.settings.register(MODULE_ID, "syncTokenName", {
    name: "Rename tokens with their actor",
    hint: "When any actor in this world is renamed, also rename its prototype token and any placed tokens that still use the old name.",
    scope: "world", config: true, type: Boolean, default: true
  });
});

Hooks.once("ready", async () => {
  if (!game.user.isGM) return;
  if (game.system.id !== "hyp3e") {
    ui.notifications.warn("The Well of Frogs (Hyperborea 3e) needs the Hyperborea 3rd Edition (hyp3e) system.");
    return;
  }
  if (!game.settings.get(MODULE_ID, "imported")) await importContent({ ask: true });
});

async function importContent({ ask = false } = {}) {
  if (!game.user.isGM) return;
  if (ask) {
    const ok = await foundry.applications.api.DialogV2.confirm({
      window: { title: "The Well of Frogs" },
      content: "<p>Import The Well of Frogs into this world? This adds folders, actors, items, journals, roll tables and two scenes. Anything already imported is skipped.</p>"
    });
    if (!ok) return;
  }
  const data = await (await fetch(`modules/${MODULE_ID}/data/content.json`)).json();
  const opts = { keepId: true };
  const missing = (collection, docs) => docs.filter(d => !collection.has(d._id));

  // Folders parent-first, one level at a time
  const folders = missing(game.folders, data.folders);
  const roots = folders.filter(f => !f.folder);
  const children = folders.filter(f => f.folder);
  if (roots.length) await Folder.createDocuments(roots, opts);
  if (children.length) await Folder.createDocuments(children, opts);

  const counts = {};
  const create = async (cls, collection, docs, label) => {
    const todo = missing(collection, docs);
    if (todo.length) await cls.createDocuments(todo, opts);
    counts[label] = todo.length;
  };
  await create(Item, game.items, data.items, "items");
  await create(Actor, game.actors, data.actors, "actors");
  await create(JournalEntry, game.journal, data.journals, "journals");
  await create(RollTable, game.tables, data.tables, "tables");
  const newScenes = missing(game.scenes, data.scenes);
  await create(Scene, game.scenes, data.scenes, "scenes");

  for (const s of newScenes) {
    const scene = game.scenes.get(s._id);
    try {
      const t = await scene.createThumbnail();
      if (t?.thumb) await scene.update({ thumb: t.thumb });
    } catch (err) {
      console.warn(`${MODULE_ID} | Could not create thumbnail for ${scene?.name}`, err);
    }
  }

  await game.settings.set(MODULE_ID, "imported", true);
  ui.notifications.info(`The Well of Frogs: imported ${counts.actors} actors, ${counts.items} items, ${counts.journals} journals, ${counts.tables} tables, ${counts.scenes} scenes.`);
  game.journal.get(data.introJournal)?.sheet.render(true);
}

// Keep token names in step with actor names.
Hooks.on("preUpdateActor", (actor, changes, options) => {
  if (!game.settings.get(MODULE_ID, "syncTokenName")) return;
  if (changes.name === undefined || changes.name === actor.name) return;
  options.wofOldName = actor.name;
  const proto = actor.prototypeToken?.name;
  if (!proto || proto === actor.name) foundry.utils.setProperty(changes, "prototypeToken.name", changes.name);
});

Hooks.on("updateActor", async (actor, changes, options, userId) => {
  if (userId !== game.user.id || !options.wofOldName) return;
  for (const scene of game.scenes) {
    const updates = scene.tokens
      .filter(t => t.actorId === actor.id && t.name === options.wofOldName)
      .map(t => ({ _id: t.id, name: actor.name }));
    if (updates.length) await scene.updateEmbeddedDocuments("Token", updates);
  }
});
