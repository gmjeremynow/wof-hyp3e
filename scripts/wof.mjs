/**
 * The Well of Frogs (Hyperborea 3e) - content importer and updater.
 * Ships all documents as JSON and creates them in the world with fixed IDs,
 * so journal links, table links and map pins resolve.
 *  - First run: imports everything.
 *  - Import / Restore: adds anything missing, leaves the rest alone.
 *  - Module updated: offers to replace the world's copies with the new version.
 */
const MODULE_ID = "wof-hyp3e";

class WofImportMenu extends foundry.applications.api.ApplicationV2 {
  async render() {
    await importContent({ ask: true });
    return this;
  }
}

class WofUpdateMenu extends foundry.applications.api.ApplicationV2 {
  async render() {
    await updateContent({ ask: true });
    return this;
  }
}

Hooks.once("init", () => {
  game.settings.register(MODULE_ID, "imported", { scope: "world", config: false, type: Boolean, default: false });
  game.settings.register(MODULE_ID, "importedVersion", { scope: "world", config: false, type: String, default: "" });
  game.settings.registerMenu(MODULE_ID, "importMenu", {
    name: "Import missing content",
    label: "Import / Restore",
    hint: "Creates any missing Well of Frogs folders, actors, items, journals, roll tables and scenes. Existing documents are left alone.",
    icon: "fas fa-file-import",
    type: WofImportMenu,
    restricted: true
  });
  game.settings.registerMenu(MODULE_ID, "updateMenu", {
    name: "Update content to this module version",
    label: "Update Content",
    hint: "Replaces the world's Well of Frogs actors, items, journals and roll tables with this version, and refreshes scene names, maps and pins. Edits you made to those documents are lost. Tokens, walls and lights on the scenes are kept.",
    icon: "fas fa-arrows-rotate",
    type: WofUpdateMenu,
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
  const version = game.modules.get(MODULE_ID).version;
  const imported = game.settings.get(MODULE_ID, "imported");
  const importedVersion = game.settings.get(MODULE_ID, "importedVersion");
  if (!imported && !importedVersion) return importContent({ ask: true });
  if (importedVersion !== version) return updateContent({ ask: true, from: importedVersion || "an earlier version" });
  const data = await loadData();
  await repairTables(data);
  await applySceneImages(data);
});

async function loadData() {
  return (await fetch(`modules/${MODULE_ID}/data/content.json`, { cache: "no-store" })).json();
}

const missing = (collection, docs) => docs.filter(d => !collection.has(d._id));

const isV14 = () => (game.release?.generation ?? 13) >= 14;

/** Make sure each scene shows its map: v14 keeps the image on the scene's first Level. */
async function applySceneImages(data) {
  if (!isV14()) return;
  for (const s of data.scenes) {
    const scene = game.scenes.get(s._id);
    const src = s.background?.src;
    if (!scene || !src) continue;
    try {
      const level = scene.firstLevel ?? scene.levels?.contents?.[0];
      if (level) {
        if (level.background?.src !== src) await level.update({ "background.src": src });
      } else {
        await scene.createEmbeddedDocuments("Level", [{ name: "Ground", background: { src } }]);
      }
    } catch (err) {
      console.error(`${MODULE_ID} | Could not set the map image on scene "${scene.name}". Set it by hand in the scene's Level settings.`, err);
    }
  }
}

/** Check every Well of Frogs table has its results; re-add any that are missing and report failures. */
async function repairTables(data) {
  const problems = [];
  for (const t of data.tables) {
    const table = game.tables.get(t._id);
    if (!table) { problems.push(`${t.name}: table missing`); continue; }
    if (table.results.size >= t.results.length) continue;
    const have = new Set(table.results.map(r => r.id));
    const want = t.results.filter(r => !have.has(r._id));
    if (!want.length) continue;
    try {
      await table.createEmbeddedDocuments("TableResult", want, { keepId: true });
    } catch (err) {
      console.error(`${MODULE_ID} | Could not add results to "${t.name}"`, err, want);
      problems.push(`${t.name}: ${err.message}`);
      continue;
    }
    const after = game.tables.get(t._id).results.size;
    if (after < t.results.length) problems.push(`${t.name}: ${after} of ${t.results.length} results`);
  }
  if (problems.length) {
    console.error(`${MODULE_ID} | Roll table problems:\n` + problems.join("\n"));
    ui.notifications.error(`The Well of Frogs: ${problems.length} roll table(s) are incomplete. Press F12 and check the console for details.`, { permanent: true });
  }
  return problems;
}

async function ensureFolders(data, { rename = false } = {}) {
  const todo = missing(game.folders, data.folders);
  const roots = todo.filter(f => !f.folder);
  const children = todo.filter(f => f.folder);
  if (roots.length) await Folder.createDocuments(roots, { keepId: true });
  if (children.length) await Folder.createDocuments(children, { keepId: true });
  if (rename) {
    const updates = data.folders
      .filter(f => game.folders.has(f._id) && game.folders.get(f._id).name !== f.name)
      .map(f => ({ _id: f._id, name: f.name }));
    if (updates.length) await Folder.updateDocuments(updates);
  }
}

async function makeThumbnails(sceneIds) {
  for (const id of sceneIds) {
    const scene = game.scenes.get(id);
    try {
      const t = await scene.createThumbnail();
      if (t?.thumb) await scene.update({ thumb: t.thumb });
    } catch (err) {
      console.warn(`${MODULE_ID} | Could not create thumbnail for ${scene?.name}`, err);
    }
  }
}

async function markDone(data) {
  await game.settings.set(MODULE_ID, "imported", true);
  await game.settings.set(MODULE_ID, "importedVersion", game.modules.get(MODULE_ID).version);
  game.journal.get(data.introJournal)?.sheet.render(true);
}

async function importContent({ ask = false } = {}) {
  if (!game.user.isGM) return;
  if (ask) {
    const ok = await foundry.applications.api.DialogV2.confirm({
      window: { title: "The Well of Frogs" },
      content: "<p>Import The Well of Frogs into this world? This adds folders, actors, items, journals, roll tables and two scenes. Anything already imported is skipped.</p>"
    });
    if (!ok) return;
  }
  const data = await loadData();
  await ensureFolders(data);
  const counts = {};
  const create = async (cls, collection, docs, label) => {
    const todo = missing(collection, docs);
    if (todo.length) await cls.createDocuments(todo, { keepId: true });
    counts[label] = todo.length;
  };
  await create(Item, game.items, data.items, "items");
  await create(Actor, game.actors, data.actors, "actors");
  await create(JournalEntry, game.journal, data.journals, "journals");
  await create(RollTable, game.tables, data.tables, "tables");
  const newScenes = missing(game.scenes, data.scenes).map(s => s._id);
  await create(Scene, game.scenes, data.scenes, "scenes");
  await applySceneImages(data);
  await repairTables(data);
  await makeThumbnails(newScenes);
  ui.notifications.info(`The Well of Frogs: imported ${counts.actors} actors, ${counts.items} items, ${counts.journals} journals, ${counts.tables} tables, ${counts.scenes} scenes.`);
  await markDone(data);
}

async function updateContent({ ask = false, from = null } = {}) {
  if (!game.user.isGM) return;
  const version = game.modules.get(MODULE_ID).version;
  if (ask) {
    const ok = await foundry.applications.api.DialogV2.confirm({
      window: { title: "The Well of Frogs: update content" },
      content: `<p>The module is now version ${version}${from ? ` (this world has content from ${from})` : ""}.</p>`
        + "<p>Update the world's copy? This replaces the Well of Frogs actors, items, journals and roll tables, and refreshes the scenes' names, maps and pins.</p>"
        + "<p><strong>Edits you made to those documents will be lost.</strong> Tokens, walls and lights on the scenes are kept.</p>"
    });
    if (!ok) return;
  }
  const data = await loadData();
  await ensureFolders(data, { rename: true });

  // Replace world documents with the module's versions (same IDs, so links and tokens still resolve).
  const replace = async (cls, collection, docs) => {
    const existing = docs.filter(d => collection.has(d._id)).map(d => d._id);
    if (existing.length) await cls.deleteDocuments(existing);
    await cls.createDocuments(docs, { keepId: true });
  };
  await replace(Item, game.items, data.items);
  await replace(Actor, game.actors, data.actors);
  await replace(JournalEntry, game.journal, data.journals);
  await replace(RollTable, game.tables, data.tables);

  // Scenes: keep whatever the GM placed; refresh name, map and journal pins only.
  const newScenes = [];
  for (const s of data.scenes) {
    const scene = game.scenes.get(s._id);
    if (!scene) {
      await Scene.createDocuments([s], { keepId: true });
      newScenes.push(s._id);
      continue;
    }
    const sceneUpdate = { name: s.name, folder: s.folder, navigation: s.navigation, width: s.width, height: s.height, grid: s.grid };
    if (!isV14()) sceneUpdate.background = s.background;
    await scene.update(sceneUpdate);
    const oldNotes = scene.notes.filter(n => s.notes.some(m => m._id === n.id)).map(n => n.id);
    if (oldNotes.length) await scene.deleteEmbeddedDocuments("Note", oldNotes);
    await scene.createEmbeddedDocuments("Note", s.notes, { keepId: true });
    newScenes.push(s._id);
  }
  await applySceneImages(data);
  await repairTables(data);
  await makeThumbnails(newScenes);
  ui.notifications.info(`The Well of Frogs: content updated to version ${version}.`);
  await markDone(data);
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

// Open Well of Frogs roll tables tall enough to show their results (the default sheet can open too short).
Hooks.on("renderRollTableSheet", (app, element, context, options) => {
  try {
    if (!options?.isFirstRender) return;
    if (!app.document?.flags?.[MODULE_ID]?.key) return;
    const height = Math.min(720, window.innerHeight - 80);
    const width = Math.max(app.position?.width ?? 0, 680);
    if ((app.position?.height ?? 0) < height) app.setPosition({ height, width });
  } catch (err) {
    console.warn(`${MODULE_ID} | Could not resize the table sheet`, err);
  }
});
