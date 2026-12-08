"use strict";

const fs = require("fs");
const path = require("path");

function describe(entry, name, receipt, published, helpers) {
  const { lstatExists, inventorySkill, inventoryMatches } = helpers;
  if (!lstatExists(entry)) return { state: "missing", entry };
  const info = fs.lstatSync(entry);
  if (!info.isDirectory() || !fs.existsSync(path.join(entry, "SKILL.md"))) {
    return { state: "blocked", entry };
  }
  let inventory;
  try {
    inventory = inventorySkill(entry, name);
  } catch {
    return { state: "blocked", entry };
  }
  const verified =
    (receipt && inventoryMatches(entry, receipt)) ||
    inventoryMatches(entry, published);
  return { state: verified ? "managed" : "local", entry, inventory };
}

function pointsTo(link, target, lstatExists) {
  if (!lstatExists(link) || !fs.lstatSync(link).isSymbolicLink()) return false;
  try {
    return fs.realpathSync(link) === fs.realpathSync(target);
  } catch {
    const removeNamespace = (value) => value.startsWith("\\\\?\\") ? value.slice(4) : value;
    return path.resolve(path.dirname(link), removeNamespace(fs.readlinkSync(link))) === target;
  }
}

function readClients(clients, store, sourceRoot, helpers) {
  const { lstatExists, canonicalPath, pathsOverlap, readInstallManifest } = helpers;
  const roots = [canonicalPath(store)];
  return clients.flatMap((client) => {
    if (lstatExists(client.root) && fs.lstatSync(client.root).isSymbolicLink()) {
      if (!pointsTo(client.root, store, lstatExists)) {
        console.log(`Preserved linked client directory: ${client.root}`);
      }
      return [];
    }
    if (lstatExists(client.root) && !fs.lstatSync(client.root).isDirectory()) {
      throw new Error(`Client skills path is not a directory: ${client.root}`);
    }
    const real = canonicalPath(client.root);
    if (pathsOverlap(real, canonicalPath(sourceRoot)) || roots.some((root) => pathsOverlap(root, real))) {
      throw new Error(`Shared installation directories overlap: ${client.root}`);
    }
    roots.push(real);
    return [{ ...client, manifest: readInstallManifest(client.root), changed: false }];
  });
}

function planSkill(skill, canonical, clients, helpers) {
  const { lstatExists, inventoryMatches } = helpers;
  const { name } = skill;
  const published = canonical.expected.get(name);
  const target = path.join(canonical.destRoot, name);
  const primary = describe(target, name, canonical.manifest.skills[name], published, helpers);
  const copies = clients.map((client) => {
    const entry = path.join(client.root, name);
    const receipt = client.manifest.skills[name];
    const copy = pointsTo(entry, target, lstatExists)
      ? { state: "linked", entry, linkTarget: fs.readlinkSync(entry) }
      : describe(entry, name, receipt, published, helpers);
    // Unowned client content stays private to that client. Only a recorded
    // install can carry a local override into the shared user store.
    const state = copy.state === "local" && !receipt ? "blocked" : copy.state;
    return { ...copy, state, client };
  });
  const local = [primary, ...copies].filter((item) => item.state === "local");
  const identicalVariants = new Set(local.map((item) => item.inventory.source_digest)).size <= 1;
  const override = local[0];
  if (!identicalVariants || primary.state === "blocked") {
    return { name, target, conflict: [primary, ...copies].filter((item) =>
      ["local", "blocked"].includes(item.state)).map((item) => item.entry) };
  }
  const expected = override ? { ...override.inventory, owner: name } : published;
  const source = override?.entry ?? skill.sourceDir;
  const write = !inventoryMatches(target, expected);
  const links = copies.filter((copy) => copy.state !== "blocked" &&
    (copy.client.native ? copy.state !== "missing" : copy.state !== "linked"));
  return { name, target, published, expected, source, write, links, primary, override,
    transform: override ? null : canonical.transforms.get(name),
    preserved: copies.filter((copy) => copy.state === "blocked").map((copy) => copy.entry) };
}

function unchanged(entry, helpers) {
  if (entry.state === "missing") return !helpers.lstatExists(entry.entry);
  if (entry.state === "linked") {
    return helpers.lstatExists(entry.entry) && fs.lstatSync(entry.entry).isSymbolicLink() &&
      fs.readlinkSync(entry.entry) === entry.linkTarget;
  }
  return helpers.inventoryMatches(entry.entry, { ...entry.inventory, owner: entry.name });
}

function reconcileClient(name, target, copy, helpers) {
  const { lstatExists } = helpers;
  const { client, entry } = copy;
  if (!unchanged({ ...copy, name }, helpers) ||
      (copy.state === "linked" && !pointsTo(entry, target, lstatExists))) {
    throw new Error(`Client skill changed while installing: ${entry}`);
  }
  fs.mkdirSync(client.root, { recursive: true });
  const stage = fs.mkdtempSync(path.join(client.root, ".high-value-skills-link-"));
  let originalMoved = false;
  let keepStage = false;
  let created = false;
  let installedTarget;
  const previous = path.join(stage, "previous");
  const next = path.join(stage, "next");
  try {
    if (!client.native) {
      const isWindows = process.platform === "win32";
      const destination = isWindows ? target : path.relative(client.root, target);
      fs.symlinkSync(destination, next, isWindows ? "junction" : "dir");
      installedTarget = fs.readlinkSync(next);
    }
    if (!unchanged({ ...copy, name }, helpers)) {
      throw new Error(`Client skill changed while staging: ${entry}`);
    }
    if (copy.state !== "missing") {
      fs.renameSync(entry, previous);
      originalMoved = true;
      if (!unchanged({ ...copy, name, entry: previous }, helpers)) {
        throw new Error(`Client skill changed during migration: ${entry}`);
      }
    }
    if (!client.native) {
      fs.renameSync(next, entry);
      created = true;
      if (!pointsTo(entry, target, lstatExists)) {
        throw new Error(`Could not verify skill link: ${entry}`);
      }
    }
    if (originalMoved && !unchanged({ ...copy, name, entry: previous }, helpers)) {
      throw new Error(`Client skill changed before migration cleanup: ${entry}`);
    }
  } catch (error) {
    try {
      if (created && unchanged({ entry, state: "linked", linkTarget: installedTarget }, helpers)) {
        fs.unlinkSync(entry);
      }
      if (originalMoved) {
        if (lstatExists(entry)) throw new Error("destination already exists");
        fs.renameSync(previous, entry);
      }
    } catch (restoreError) {
      keepStage = true;
      throw new Error(`${error.message}; restore failed: ${restoreError.message}; previous skill: ${previous}`);
    }
    throw error;
  } finally {
    if (!keepStage) fs.rmSync(stage, { recursive: true, force: true });
  }
  if (Object.hasOwn(client.manifest.skills, name)) {
    delete client.manifest.skills[name];
    client.changed = true;
  }
}

function writeManifest(root, manifest, helpers) {
  manifest.installer_version = helpers.version;
  manifest.updated_at = new Date().toISOString();
  helpers.writeJsonAtomic(path.join(root, helpers.manifestName), manifest);
}

function describeRetirements(args, canonical, clients, helpers) {
  if (!args.pruneRetired) return [];
  const policy = helpers.loadJson(args.portfolioPolicy);
  if (!Array.isArray(policy.retired_skills)) throw new Error("Invalid retired skill policy");
  return policy.retired_skills.flatMap(({ name }) => {
    if (!/^[a-z0-9]+(?:-[a-z0-9]+)*$/.test(name)) throw new Error("Invalid retired skill name");
    const receipt = canonical.manifest.skills[name];
    if (!receipt) return [];
    const target = path.join(canonical.destRoot, name);
    if (!helpers.inventoryMatches(target, receipt)) return [];
    const links = clients.filter((client) => pointsTo(path.join(client.root, name), target, helpers.lstatExists));
    return [{ name, target, receipt, links }];
  });
}

function retire(item, helpers) {
  const { name, target, receipt, links } = item;
  if (!helpers.inventoryMatches(target, receipt)) throw new Error(`Retired skill changed: ${target}`);
  const stage = fs.mkdtempSync(path.join(path.dirname(target), ".high-value-skills-retire-"));
  const previous = path.join(stage, "previous");
  let moved = false;
  let keepStage = false;
  try {
    fs.renameSync(target, previous);
    moved = true;
    if (!helpers.inventoryMatches(previous, receipt)) throw new Error(`Retired skill changed: ${target}`);
    for (const client of links) {
      const cleanup = { ...client, native: true };
      const entry = path.join(client.root, name);
      reconcileClient(name, target, {
        entry, state: "linked", client: cleanup, linkTarget: fs.readlinkSync(entry),
      }, helpers);
      client.changed ||= cleanup.changed;
    }
    if (!helpers.inventoryMatches(previous, receipt)) throw new Error(`Retired skill changed: ${target}`);
  } catch (error) {
    if (moved) {
      try {
        if (helpers.lstatExists(target)) throw new Error("destination already exists");
        fs.renameSync(previous, target);
      } catch (restoreError) {
        keepStage = true;
        throw new Error(`${error.message}; restore failed: ${restoreError.message}; previous skill: ${previous}`);
      }
    }
    throw error;
  } finally {
    if (!keepStage) fs.rmSync(stage, { recursive: true, force: true });
  }
}

function execute(operations, retirements, canonical, clients, helpers) {
  const reusable = operations.filter((item) => !item.conflict);
  if (!retirements.length && !reusable.some((item) => item.write || item.links.length ||
      canonical.manifest.skills[item.name]?.source_digest !== item.published.source_digest)) return;
  fs.mkdirSync(canonical.destRoot, { recursive: true });
  const lock = path.join(canonical.destRoot, ".high-value-skills-shared-lock");
  const owner = path.join(lock, "owner.json");
  try {
    fs.mkdirSync(lock);
  } catch (error) {
    if (error.code === "EEXIST") {
      throw new Error(`Shared installer lock exists: ${lock}. Check owner.json before recovering a stale lock.`);
    }
    throw error;
  }
  try {
    fs.writeFileSync(owner, JSON.stringify({ pid: process.pid }), { flag: "wx", mode: 0o600 });
    const timestamp = new Date().toISOString().replace(/[:.]/g, "-");
    for (const item of [{ root: canonical.destRoot, manifest: canonical.manifest }, ...clients]) {
      if (JSON.stringify(helpers.readInstallManifest(item.root)) !== JSON.stringify(item.manifest)) {
        throw new Error(`Installation manifest changed while planning: ${item.root}`);
      }
    }
    let canonicalChanged = false;
    for (const item of reusable) {
      const { name, target, source, expected, published, write, primary, links, override, transform } = item;
      if (!unchanged({ ...primary, name }, helpers)) throw new Error(`Shared skill changed while installing: ${target}`);
      if (write) {
        if (override && !helpers.inventoryMatches(source, expected)) {
          throw new Error(`Local skill changed while installing: ${source}`);
        }
        const archive = path.join(helpers.backupRoot(canonical.destRoot, timestamp), name);
        const archived = helpers.copySkill(source, target, expected,
          primary.inventory && { ...primary.inventory, owner: name }, archive, transform);
        if (archived) console.log(`Preserved concurrent shared changes: ${archive}`);
      }
      if (!helpers.inventoryMatches(target, expected)) throw new Error(`Shared skill failed verification: ${target}`);
      // Store the release baseline so merged user modifications stay visible on updates.
      if (canonical.manifest.skills[name]?.source_digest !== published.source_digest) {
        canonical.manifest.skills[name] = published;
        canonicalChanged = true;
      }
      for (const copy of links) reconcileClient(name, target, copy, helpers);
    }
    for (const item of retirements) {
      retire(item, helpers);
      delete canonical.manifest.skills[item.name];
      canonicalChanged = true;
    }
    if (canonicalChanged) writeManifest(canonical.destRoot, canonical.manifest, helpers);
    for (const client of clients) {
      if (client.changed) writeManifest(client.root, client.manifest, helpers);
    }
  } finally {
    if (helpers.lstatExists(owner)) fs.unlinkSync(owner);
    fs.rmdirSync(lock);
  }
}

function installShared(args, canonical, clientRoots, helpers) {
  const clients = readClients(clientRoots, canonical.destRoot, canonical.sourceRoot, helpers);
  const plans = canonical.skills.map((skill) => planSkill(skill, canonical, clients, helpers));
  const retired = describeRetirements(args, canonical, clients, helpers);
  const planned = plans.filter((item) => !item.conflict);
  const blocked = plans.filter((item) => item.conflict);
  if (!args.dryRun) execute(plans, retired, canonical, clients, helpers);
  const prefix = args.dryRun ? "[dry-run] " : "";
  console.log(`${prefix}Shared skill directory: ${canonical.destRoot}`);
  console.log(`${prefix}Selected: ${plans.length}. Shared copies to write: ${planned.filter((p) => p.write).length}. ` +
    `Local overrides preserved: ${planned.filter((p) => p.override).length}. Conflicts left in place: ${blocked.length}.`);
  for (const client of clients) {
    const count = planned.reduce((total, p) => total + p.links.filter((copy) => copy.client === client).length, 0);
    console.log(`${prefix}${client.label}: ${count} ${client.native ? "legacy duplicates to remove" : "links to reconcile"} (${client.root})`);
  }
  for (const conflict of blocked) {
    console.log(`Preserved conflict ${conflict.name}: ${conflict.conflict.join(", ")}`);
  }
  for (const item of planned) {
    for (const entry of item.preserved) console.log(`Preserved foreign entry: ${entry}`);
  }
  if (args.pruneRetired) console.log(`${prefix}Unmodified shared retired skills to remove: ${retired.length}.`);
  return 0;
}

module.exports = { installShared };
