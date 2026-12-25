// Bed Wars for Bedrock. Everything lives in the custom void dimension bw:arena.
import { world, system, ItemStack, BlockPermutation, BlockVolume, EnchantmentType, GameMode, EquipmentSlot, ItemLockMode,
  DisplaySlotId, ObjectiveSortOrder, CommandPermissionLevel, CustomCommandStatus, EntityDamageCause } from "@minecraft/server";
import { ActionFormData, MessageFormData } from "@minecraft/server-ui";
import { MAP } from "./map.js";
import * as C from "./config.js";

const DIM = "bw:arena", Y = C.SURFACE, TAG = "bw_in", PLAYING = "bw_playing";   // PLAYING marks inventories that hold match items
const VOID_Y = 31, TOP_Y = 150, EDGE = 127;
const CUR = { iron: "minecraft:iron_ingot", gold: "minecraft:gold_ingot", diamond: "minecraft:diamond", emerald: "minecraft:emerald" };
const CCOL = { iron: "§f", gold: "§6", diamond: "§b", emerald: "§2" };
const ROMAN = ["", "I", "II", "III", "IV"];
const dim = () => world.getDimension(DIM);
const key = (x, y, z) => `${x},${y},${z}`;
const attempt = (f, fallback) => { try { return f(); } catch { return fallback; } };
const rot = (x, z, q) => { for (let i = 0; i < q; i++) [x, z] = [-z, x]; return [x, z]; };
const dist = (a, b) => Math.hypot(a.x - b.x, a.y - b.y, a.z - b.z);
const mid = p => ({ x: p.x + 0.5, y: p.y, z: p.z + 0.5 });

const opt = { size: 1, map: "random", layout: "classic" };   // size 1 = free for all
const G = { state: "idle", id: 0, n: 0, big: 0, solo: false, time: 0, teams: [], gens: [], shops: [], theme: "sakura", layout: "classic" };
const PL = new Map();                                   // player id -> match data
const placed = new Set();                               // blocks players may break
let pets = [], tnts = [], flights = [], hostId = "";

const data = p => {
  let d = PL.get(p.id);
  if (!d) PL.set(p.id, d = { id: p.id, name: p.name, state: "none", team: -1, match: 0, pref: -1 });
  return d;
};
const inLobby = () => world.getAllPlayers().filter(p => p.hasTag(TAG));
const fighters = () => world.getAllPlayers().filter(p => data(p).state === "alive" && data(p).match === G.id);
const mates = t => world.getAllPlayers().filter(p => data(p).match === G.id && data(p).team === t && ["alive", "waiting"].includes(data(p).state));
const say = m => inLobby().forEach(p => p.sendMessage(m));
const title = (ps, t, sub = "", stay = 40) => ps.forEach(p => attempt(() => p.onScreenDisplay.setTitle(t, { subtitle: sub || " ", fadeInDuration: 3, stayDuration: stay, fadeOutDuration: 8 })));
const sound = (ps, id, o) => ps.forEach(p => attempt(() => p.playSound(id, o)));
const inv = p => p.getComponent("minecraft:inventory").container;

// ------------------------------------------------------------ building
const permCache = new Map(), warned = new Set();
function perm(name, states, q) {
  const k = name + JSON.stringify(states) + q;
  if (permCache.has(k)) return permCache.get(k);
  const s = { ...states }, F = ["south", "west", "north", "east"], cd = "minecraft:cardinal_direction";
  if (s[cd]) s[cd] = F[(F.indexOf(s[cd]) + q) % 4];
  let r = attempt(() => BlockPermutation.resolve(name, s)) ?? attempt(() => BlockPermutation.resolve(name));
  if (!r && !warned.has(name)) { warned.add(name); console.warn(`[Bed Wars] unknown block ${name}`); }
  permCache.set(k, r); return r;
}
/** Loads the chunks between two corners, runs f, then releases them again.
 *  The game can fail to ever report an area as loaded, so look at the chunks too and retry with a new area. */
let areaNo = 0;
async function withArea(name, a, b, f) {
  const T = world.tickingAreaManager, spots = [];
  for (let x = a.x; ; x = Math.min(x + 16, b.x)) { for (let z = a.z; ; z = Math.min(z + 16, b.z)) { spots.push({ x, y: a.y, z }); if (z >= b.z) break; } if (x >= b.x) break; }
  for (let tries = 0; tries < 6; tries++) {
    const id = `bw_${name}_${areaNo++}`; let told = false, failed = false;
    try {
      T.createTickingArea(id, { dimension: dim(), from: a, to: b }).then(() => { told = true; }, () => { failed = true; });
      for (let i = 0; i < 50 && !failed; i++) {
        await system.waitTicks(2);
        if (spots.every(s => attempt(() => dim().getBlock(s)))) { if (!told) await system.waitTicks(4); return await f(); }
      }
    } finally { attempt(() => T.removeTickingArea(id)); }
    await system.waitTicks(10);
  }
  throw new Error(`chunks for ${name} did not load`);
}
async function place(m, cx, cy, cz, q = 0, color = "") {
  const D = dim(), R = m.r; let c = 0;
  for (let i = 0; i < R.length; i += 5) {
    const [name, st] = m.p[R[i + 4]], pm = perm(name.replace("@", color), st, q);
    if (!pm) continue;
    for (let k = 0; k < R[i + 3]; k++) {
      const [x, z] = rot(R[i], R[i + 2] + k, q);
      attempt(() => D.setBlockPermutation({ x: cx + x, y: cy + R[i + 1], z: cz + z }, pm));
      if (++c % 900 === 0) await system.waitTicks(1);
    }
  }
}
function placeBed(t) {
  const c = C.TEAMS[t.i].block, at = { x: Math.min(t.foot.x, t.head.x), y: t.foot.y, z: Math.min(t.foot.z, t.head.z) };
  attempt(() => world.structureManager.place(`bw:bed_${c}_${t.q}`, dim(), at));
  if (attempt(() => dim().getBlock(t.foot)?.typeId) !== "minecraft:bed") for (const [pos, h] of [[t.foot, false], [t.head, true]])
    attempt(() => dim().setBlockPermutation(pos, BlockPermutation.resolve("minecraft:bed", { direction: t.q, head_piece_bit: h })));
}
const clearBed = t => [t.foot, t.head].forEach(b => attempt(() => dim().setBlockType(b, "minecraft:air")));
function npc(type, pos, name) {
  const e = dim().spawnEntity(type, mid(pos)); e.nameTag = name; return e;
}

// ------------------------------------------------------------ lobby
const [LX, LY, LZ] = C.LOBBY;
const dyed = new Map();                                 // "3helmet" -> leather helmet in team 3's color
function loadDyed() {
  const at = { x: LX, y: LY - 12, z: LZ };
  try {
    world.structureManager.place("bw:armor", dim(), at);
    C.TEAMS.forEach((_, i) => ["helmet", "chestplate", "leggings", "boots"].forEach((k, j) => {
      const it = dim().getBlock({ x: at.x + (i >> 2), y: at.y, z: at.z }).getComponent("minecraft:inventory").container.getItem((i % 4) * 4 + j); if (it) dyed.set(i + k, it);
    }));
  } catch (e) { console.warn(`[Bed Wars] armor colors not loaded: ${e}`); }
  for (let i = 0; i < 4; i++) attempt(() => { const b = dim().getBlock({ x: at.x + i, y: at.y, z: at.z }); b.getComponent("minecraft:inventory")?.container.clearAll(); b.setType("minecraft:air"); });
}
let lobbyReady = false, lobbyJob = null;
function ensureLobby() {
  if (lobbyReady) return Promise.resolve();
  return lobbyJob ??= (async () => {
    await withArea("lobby", { x: LX - 18, y: LY, z: LZ - 18 }, { x: LX + 18, y: LY, z: LZ + 18 }, async () => {
      if (world.getDynamicProperty("bw:lobby") !== 1) { await place(MAP.lobby, LX, LY, LZ); world.setDynamicProperty("bw:lobby", 1); }
      await system.waitTicks(20);
      loadDyed();
      dim().getEntities({ type: "bw:host" }).forEach(e => e.remove());
      npc("bw:host", { x: LX, y: LY + 1, z: LZ - 7 }, "§l§cBED WARS§r\n§7Tap to play");
    });
    lobbyReady = true;
  })().finally(() => { lobbyJob = null; });
}
function toLobby(p) {
  const d = data(p); d.state = "lobby"; d.team = -1; d.match = 0; p.addTag(TAG); p.removeTag(PLAYING); p.nameTag = p.name;
  attempt(() => p.setGameMode(GameMode.Adventure));
  p.getEffects().forEach(e => p.removeEffect(e.typeId));
  p.teleport({ x: LX + 0.5, y: LY + 1, z: LZ + 4.5 }, { dimension: dim(), rotation: { x: 0, y: 180 } });
  attempt(() => p.setSpawnPoint({ dimension: dim(), x: LX, y: LY + 1, z: LZ + 4 }));
}
function wipe(p) {
  inv(p).clearAll();
  const eq = p.getComponent("minecraft:equippable");
  for (const s of [EquipmentSlot.Head, EquipmentSlot.Chest, EquipmentSlot.Legs, EquipmentSlot.Feet, EquipmentSlot.Offhand]) attempt(() => eq.setEquipment(s));
}
const isEmpty = p => {
  const eq = p.getComponent("minecraft:equippable");
  return inv(p).emptySlotsCount === inv(p).size && ["Head", "Chest", "Legs", "Feet", "Offhand"].every(s => !eq.getEquipment(s));
};
async function confirmWipe(p) {
  if (isEmpty(p)) return true;
  const r = await new MessageFormData().title("Careful").body("Bed Wars deletes everything you carry when a match starts. Join anyway?").button1("Cancel").button2("Join and lose my items").show(p);
  return r.selection === 1;
}
async function join(p) {
  if (["alive", "waiting"].includes(data(p).state) && G.state !== "idle") return p.sendMessage("§cYou are already in the match.");
  if (!p.hasTag(TAG) && !await confirmWipe(p)) return;
  p.sendMessage("§7Opening the lobby..."); await ensureLobby(); toLobby(p);
}
async function bringAll(p) {        // makes p the host and brings every player who is not in a match to the lobby
  hostId = p.id; const ps = world.getAllPlayers().filter(x => !x.hasTag(TAG) || data(x).state === "lobby"); await ensureLobby();
  for (const x of ps) if (x.isValid) { if (!x.hasTag(TAG) && !isEmpty(x)) x.sendMessage("§cCareful: Bed Wars deletes everything you carry when a match starts. §eType /bw:leave to keep your items."); toLobby(x); }
}
function leaveAll(p) {        // the host takes everybody out; a running match is stopped and wiped
  if (p.id !== hostId) return leave(p);
  if (!["idle", "clear"].includes(G.state)) reset().catch(e => console.warn(`[Bed Wars] ${e}`));
  for (const x of world.getAllPlayers()) if (x.hasTag(TAG)) { leave(x); x.sendMessage("§7You left Bed Wars."); }
}
function leave(p) {
  if (!p.hasTag(TAG)) return;
  const d = data(p); if (["alive", "waiting", "out"].includes(d.state)) wipe(p);
  d.state = "none"; d.team = -1; d.match = 0; p.removeTag(TAG); p.removeTag(PLAYING); p.nameTag = p.name; p.getEffects().forEach(e => p.removeEffect(e.typeId));
  attempt(() => p.setSpawnPoint()); p.setGameMode(GameMode.Survival);
  const o = world.getDimension("minecraft:overworld"), s = world.getDefaultSpawnLocation();
  attempt(() => p.runCommand("clearspawnpoint @s"));
  p.teleport({ x: s.x + 0.5, y: 320, z: s.z + 0.5 }, { dimension: o });      // find the ground once its chunks load
  p.addEffect("slow_falling", 200, { showParticles: false }); p.addEffect("resistance", 400, { amplifier: 4, showParticles: false });
  let n = 0; const h = system.runInterval(() => {
    const b = attempt(() => o.getTopmostBlock({ x: s.x, z: s.z }));
    if (b && p.isValid) { p.teleport({ x: s.x + 0.5, y: b.y + 1, z: s.z + 0.5 }, { dimension: o }); system.clearRun(h); } else if (++n > 40 || !p.isValid) system.clearRun(h);
  }, 5);
}

// ------------------------------------------------------------ menu
const isHost = p => { const h = world.getAllPlayers().find(x => x.id === hostId); if (!h) hostId = p.id; return hostId === p.id || p.commandPermissionLevel >= CommandPermissionLevel.GameDirectors; };
async function menu(p) {
  const mode = opt.size === 1 ? "Free for All" : `Teams of ${opt.size}`, host = isHost(p);
  const acts = [[host && p.id === hostId ? "§2Join lobby (everyone)" : "§2Join lobby", () => p.id === hostId && !(["alive", "waiting"].includes(data(p).state) && G.state !== "idle") ? bringAll(p) : join(p)], ["Spectate", () => spectate(p)], ["Pick my team", () => pickTeam(p)], ["How to play", () => help(p)], [host && p.id === hostId ? "Leave (everyone)" : "Leave", () => leaveAll(p)]];
  if (host) acts.splice(1, 0, ["§l§2START GAME", () => start(p)], [`Mode: §3${mode}§r (tap to change)`, () => { if (idle(p)) opt.size = opt.size % 4 + 1; menu(p); }],
    [`Map: §5${cap(opt.map)}§r (tap to change)`, () => { const a = [...C.THEMES, "random"]; if (idle(p)) opt.map = a[(a.indexOf(opt.map) + 1) % a.length]; menu(p); }],
    [`Layout: §6${layoutName(opt.layout)}§r (tap to change)`, () => { const a = [...Object.keys(C.LAYOUTS), "random"]; if (idle(p)) opt.layout = a[(a.indexOf(opt.layout) + 1) % a.length]; menu(p); }], ["§4Reset / stop game", () => reset(p)]);
  const f = new ActionFormData().title("§lBed Wars").body(`Players in lobby: §e${inLobby().length}§r\nMode: §b${mode}§r   Map: §d${cap(opt.map)}§r\nLayout: §6${layoutName(opt.layout)}§r  §7${C.LAYOUTS[opt.layout]?.tip ?? "A different layout every match."}§r\n${G.state === "idle" ? "§aWaiting for players" : "§6Match in progress"}`);
  acts.forEach(a => f.button(a[0]));
  const r = await f.show(p); if (!r.canceled) await acts[r.selection][1]();
}
const cap = s => s[0].toUpperCase() + s.slice(1), layoutName = k => C.LAYOUTS[k]?.name ?? "Random";
const idle = p => G.state === "idle" || (p.sendMessage("§cYou can't change settings during a match."), false);
async function pickTeam(p) {
  const f = new ActionFormData().title("Pick your team").body("Only used in team modes. Teams that are full or have no island get balanced for you.").button("No preference");
  C.TEAMS.forEach(t => f.button(t.name, `textures/blocks/wool_colored_${t.tex}`));
  const r = await f.show(p); if (!r.canceled) { data(p).pref = r.selection - 1; p.sendMessage("§aTeam preference saved."); }
}
async function help(p) {
  const r = await new ActionFormData().title("How to play").body("Protect your bed. While it stands you respawn 5 seconds after dying.\n\nBreak enemy beds, then knock those players out for good. Last team standing wins.\n\nYour forge makes iron and gold. Diamonds are on the small islands, emeralds in the middle.\n\nThe left villager sells items, the right one sells team upgrades and traps. Click a villager, or a chest on its counter. Take an item out to buy it.\n\n6:00 Diamond II\n12:00 Emerald II\n18:00 Diamond III\n24:00 Emerald III\n30:00 all beds break\n40:00 sudden death\n50:00 draw").button("Back").show(p);
  if (!r.canceled) await menu(p);
}
async function spectate(p) {
  if (G.state !== "run") return p.sendMessage("§cThere is no match to watch right now.");
  if (["alive", "waiting"].includes(data(p).state)) return;
  if (!isEmpty(p)) return p.sendMessage("§cEmpty your inventory before spectating.");
  p.addTag(TAG); data(p).state = "out"; ghost(p);
}
const ghost = p => { p.setGameMode(GameMode.Spectator); p.teleport({ x: 0.5, y: 95, z: 0.5 }, { dimension: dim() }); };

// ------------------------------------------------------------ start
const RULES = { keepInventory: true, doImmediateRespawn: true, showDeathMessages: false, doDayLightCycle: false, doMobSpawning: false, naturalRegeneration: false, fallDamage: true, pvp: true, tntExplodes: true, doTileDrops: true, mobGriefing: true, doWeatherCycle: false };
function setRules() {
  if (!world.getDynamicProperty("bw:rules")) world.setDynamicProperty("bw:rules", JSON.stringify(Object.fromEntries(Object.keys(RULES).map(r => [r, world.gameRules[r]]))));
  Object.assign(world.gameRules, RULES);
}
function restoreRules() {
  const s = world.getDynamicProperty("bw:rules"); if (!s) return;
  Object.assign(world.gameRules, JSON.parse(s)); world.setDynamicProperty("bw:rules");
}
async function start(p) {
  if (G.state !== "idle") return p.sendMessage("§cA match is already running. Reset it first.");
  const ps = inLobby(); if (!ps.length) return p.sendMessage("§cNobody is in the lobby. Join first.");
  // islands = players / team size, rounded up, from 2 to 16; oversized groups get bigger teams
  const size = Math.max(opt.size, Math.ceil(ps.length / 16)), n = Math.min(16, Math.max(2, Math.ceil(ps.length / size)));
  Object.assign(G, { state: "build", id: G.id + 1, n, size, big: size >= 3 ? 1 : 0, solo: ps.length === 1, time: 0, teams: [], gens: [], shops: [], dt: 0, et: 0, dTimer: C.DIAMOND[0][0], eTimer: C.EMERALD[0][0] });
  G.theme = opt.map === "random" ? C.THEMES[Math.floor(Math.random() * C.THEMES.length)] : opt.map;
  const lays = Object.keys(C.LAYOUTS); G.layout = opt.layout === "random" ? lays[Math.floor(Math.random() * lays.length)] : opt.layout;
  const id = G.id, live = () => G.id === id && G.state !== "idle" && G.state !== "clear";
  world.setDynamicProperty("bw:dirty", true);
  say(`§7Map: §d${cap(G.theme)}§7   Layout: §6${layoutName(G.layout)}`);
  say(`§7Building §e${n}§7 islands for §e${ps.length}§7 player(s)...`); if (G.solo) say("§eSolo practice: the match will not end by itself.");
  try { await (G.building = build(live)); } catch (e) { console.error(`[Bed Wars] build failed: ${e}\n${e.stack}`); say("§cThe arena could not be built. See the content log."); return reset(); }
  if (!live()) return;
  G.state = "count";
  for (let i = 10; i > 0; i--) { title(inLobby(), `§c${i}`, "§eGet ready!", 20); sound(inLobby(), "note.hat"); await system.waitTicks(20); if (!live()) return; }
  go();
}
async function build(live) {
  const R = C.LAYOUTS[G.layout].n[G.n], M = MAP[G.theme];
  placed.clear(); pets = []; tnts = []; flights = [];
  const span = (x, z, r) => [{ x: x - r, y: Y, z: z - r }, { x: x + r, y: Y, z: z + r }];
  await withArea("build", ...span(0, 0, R.big ? 23 : 19), async () => {
    await place(R.big ? M.big : M.small, 0, Y, 0);
    for (const [x, z] of R.eme) addGen("emerald", x, z);
  });
  for (const [x, z] of R.dia) { if (!live()) return; await withArea("build", ...span(x, z, 9), async () => { await place(M.diamond, x, Y, z); addGen("diamond", x, z); }); }
  for (let i = 0; i < G.n; i++) {
    if (!live()) return;
    const [cx, cz, q] = R.teams[i], at = k => { const p = C.ISLAND[k], [a, b] = rot(p[0], p[2], q); return { x: cx + a, y: Y + p[1], z: cz + b }; };
    const t = { i, q, c: C.TEAMS[i], gen: at("gen"), spawn: at("spawn"), shop: at("shop"), upg: at("upg"), foot: at("foot"), head: at("head"), bed: true, dead: false, gone: 0, alive: 0,
      up: { sharp: 0, prot: 0, haste: 0, forge: 0, pool: 0, dragon: 0 }, traps: [], cd: 0, ia: 0, ga: 0, ea: 0 };
    await withArea("build", ...span(cx, cz, 17), async () => {
      await place(M.island, cx, Y, cz, q, t.c.block); placeBed(t);
      for (const [kind, type, pos, name] of [["item", "bw:item_shop", t.shop, "§l§eITEM SHOP"], ["upg", "bw:upgrade_shop", t.upg, "§l§bTEAM UPGRADES"]]) {
        const keeper = npc(type, pos, name); G.shops.push({ kind, pos, keeper, keeperId: keeper.id, page: 1, shown: [] });      // clicking the villager opens its own chest menu
      }
    });
    for (const [kind, [x, y, z]] of C.CHESTS) { const [a, b] = rot(x, z, q); G.shops.push({ kind, pos: { x: cx + a, y: Y + y, z: cz + b }, page: 1, shown: [] }); }
    G.teams.push(t);
  }
  // Keep the whole arena ticking if the game's chunk budget allows it, so far generators keep working
  const e = R.E, T = world.tickingAreaManager, full = { dimension: dim(), from: { x: -e, y: Y, z: -e }, to: { x: e, y: Y, z: e } };
  if (T.hasCapacity(full)) { T.createTickingArea("bw_arena", full).catch(() => {}); await system.waitTicks(40); }
}
function addGen(kind, x, z) {
  const g = { kind, pos: { x, y: Y + 1, z } }; g.holo = dim().spawnEntity("bw:hologram", { x: x + 0.5, y: Y + 3.2, z: z + 0.5 });
  g.holo.nameTag = kind; g.hid = g.holo.id; G.gens.push(g);
}
function go() {
  setRules(); attempt(() => world.setTimeOfDay(6000)); G.state = "run";
  const ps = inLobby().sort(() => Math.random() - 0.5), count = G.teams.map(() => 0);
  const put = (p, i) => { count[i]++; p.addTag(PLAYING); Object.assign(data(p), { state: "alive", team: i, match: G.id, kills: 0, finals: 0, beds: 0, armor: 0, pick: 0, axe: 0, shears: false, milk: 0, hitBy: null, hitAt: 0 }); };
  G.solo = ps.length === 1;            // somebody may have joined or left since START
  const same = ps.length > 1 && ps.every(p => data(p).pref >= 0 && data(p).pref === data(ps[0]).pref) && ps.length <= G.size ? ps[0] : undefined;      // all on one team would be over at once
  if (G.size > 1) for (const p of ps) { const w = data(p).pref; if (p !== same && w >= 0 && w < G.n && count[w] < G.size) { put(p, w); p.addTag("bw_set"); } }
  for (const p of ps) { if (p.hasTag("bw_set")) { p.removeTag("bw_set"); continue; } put(p, count.indexOf(Math.min(...count))); }
  for (const p of ps) { for (let i = 0; i < 27; i++) attempt(() => p.runCommand(`replaceitem entity @s slot.enderchest ${i} air`)); spawn(p); }
  title(ps, "§l§aFIGHT!", "§eProtect your bed. Destroy the others.", 50); sound(ps, "random.levelup"); board(true);
}

// ------------------------------------------------------------ gear
function make(id, n = 1, { name, lore, ench, lock, from } = {}) {
  const it = from?.clone() ?? new ItemStack(id, n);
  if (name) it.nameTag = "§r" + name;
  if (lore) it.setLore([lore]);
  if (ench) for (const [k, lv] of Object.entries(ench)) if (lv) attempt(() => it.getComponent("minecraft:enchantable").addEnchantment({ type: new EnchantmentType(k), level: lv }));
  attempt(() => { const d = it.getComponent("minecraft:durability"); if (d) d.unbreakable = true; });
  if (lock) it.lockMode = lock;
  return it;
}
function give(p, it) { const rest = inv(p).addItem(it); if (rest) p.dimension.spawnItem(rest, p.location); }
function each(p, f) { const c = inv(p); for (let i = 0; i < c.size; i++) { const it = c.getItem(i); if (it) f(it, i, c); } }
const count = (p, id) => { let n = 0; each(p, it => { if (it.typeId === id) n += it.amount; }); return n; };
function take(p, id, n) { each(p, (it, i, c) => { if (n <= 0 || it.typeId !== id) return; const k = Math.min(n, it.amount); n -= k; if (k === it.amount) c.setItem(i); else { it.amount -= k; c.setItem(i, it); } }); }
const drop = (p, test) => each(p, (it, i, c) => { if (test(it.typeId)) c.setItem(i); });
const team = p => G.teams[data(p).team];
const sword = (p, k) => make(`minecraft:${k}_sword`, 1, { ench: { sharpness: team(p).up.sharp }, lock: k === "wooden" ? ItemLockMode.inventory : undefined });
function armor(p) {
  const d = data(p), t = team(p), eq = p.getComponent("minecraft:equippable"), hide = !!p.getEffect("invisibility"), m = ["leather", "chainmail", "iron", "diamond"][d.armor];
  const o = { ench: { protection: t.up.prot }, lock: ItemLockMode.slot };
  for (const [s, id] of [["Head", "leather_helmet"], ["Chest", "leather_chestplate"], ["Legs", m + "_leggings"], ["Feet", m + "_boots"]]) attempt(() => eq.setEquipment(s, hide ? undefined : make("minecraft:" + id, 1, { ...o, from: id.startsWith("leather") ? dyed.get(t.i + id.slice(8)) : undefined })));
}
/** Puts back anything permanent that is missing. Runs every second. */
function sync(p) {
  stripIcons(p);
  const d = data(p), t = team(p), has = { sword: false, pick: false, axe: false, shears: false }; let better = false;
  each(p, (it, i, c) => {
    const id = it.typeId;
    if (id === "minecraft:bucket" || id === "minecraft:glass_bottle" || id === "minecraft:bed") return c.setItem(i);
    if (id.endsWith("_sword")) {
      has.sword = true; if (id !== "minecraft:wooden_sword") better = true;
      if (t.up.sharp && !attempt(() => it.getComponent("minecraft:enchantable").hasEnchantment("sharpness"), true)) c.setItem(i, sword(p, id.slice(10, -6)));
    } else if (id.endsWith("_pickaxe")) has.pick = true; else if (id.endsWith("_axe")) has.axe = true; else if (id === "minecraft:shears") has.shears = true;
  });
  const room = () => inv(p).emptySlotsCount > 0;       // never spill permanent gear on the ground
  if (!has.sword) { if (room()) give(p, sword(p, "wooden")); } else if (better) drop(p, id => id === "minecraft:wooden_sword");
  const tool = (k, list) => { if (!room()) return; const x = list[d[k] - 1]; give(p, make(x.item, 1, { ench: { efficiency: x.eff }, lock: ItemLockMode.inventory })); };
  if (d.pick && !has.pick) tool("pick", C.PICKS);
  if (d.axe && !has.axe) tool("axe", C.AXES);
  if (d.shears && !has.shears && room()) give(p, make("minecraft:shears", 1, { lock: ItemLockMode.inventory }));
  if (t.up.haste) p.addEffect("haste", 60, { amplifier: t.up.haste - 1, showParticles: false });
  const worn = !!p.getComponent("minecraft:equippable").getEquipment(EquipmentSlot.Head);
  if (worn === !!p.getEffect("invisibility")) armor(p);
}

// ------------------------------------------------------------ life and death
function spawn(p) {
  const d = data(p), t = team(p); d.state = "alive"; d.hitBy = null;
  wipe(p); p.getEffects().forEach(e => p.removeEffect(e.typeId));
  p.setGameMode(GameMode.Survival); p.extinguishFire(false);
  p.teleport(mid(t.spawn), { dimension: dim(), rotation: { x: 0, y: [0, 90, 180, -90][t.q] } });
  attempt(() => p.setSpawnPoint({ dimension: dim(), x: 0, y: 95, z: 0 }));
  p.getComponent("minecraft:health").resetToMaxValue(); p.addEffect("resistance", 60, { amplifier: 4, showParticles: false });
  p.nameTag = `${t.c.color}[${t.c.name}] ${p.name}`; armor(p); sync(p);
}
function died(p) {
  const d = data(p); if (d.state !== "alive" || G.state !== "run") return;
  const t = team(p), final = !t.bed, k = d.hitBy && system.currentTick - d.hitAt < 200 ? world.getAllPlayers().find(x => x.id === d.hitBy && x.id !== p.id && data(x).match === G.id && team(x)) : undefined;
  if (k) {
    data(k)[final ? "finals" : "kills"]++; sound([k], "random.orb");
    if (data(k).state === "alive") for (const [c, id] of Object.entries(CUR)) {
      let n = count(p, id); if (n) k.sendMessage(`${CCOL[c]}+${n} ${c}`);
      for (; n > 0; n -= 64) give(k, new ItemStack(id, Math.min(64, n)));
    }
  }
  say(`${t.c.color}${p.name}§7 ${k ? `was killed by ${team(k).c.color}${k.name}§7.` : "fell or died."}${final ? " §l§bFINAL KILL!" : ""}`);
  attempt(() => wipe(p)); d.pick = d.pick > 1 ? d.pick - 1 : d.pick; d.axe = d.axe > 1 ? d.axe - 1 : d.axe;
  d.state = final ? "out" : "waiting"; d.wait = 6;
  if (final) title([p], "§cELIMINATED!", "§7You are now a spectator", 60);
}
world.afterEvents.entityDie.subscribe(e => { const p = e.deadEntity; if (p.typeId === "minecraft:player" && PL.has(p.id)) died(p); }, { entityTypes: ["minecraft:player"] });
world.afterEvents.playerSpawn.subscribe(({ player: p, initialSpawn }) => {
  const d = data(p); d.name = p.name;
  if (!p.hasTag(TAG)) return;
  if (!initialSpawn) { if (["waiting", "out"].includes(d.state)) ghost(p); else if (d.state === "lobby") toLobby(p); return; }
  if (G.state === "run" && d.match === G.id && ["alive", "waiting", "out"].includes(d.state)) { if (d.state !== "out") { d.state = team(p)?.dead ? "out" : "waiting"; d.wait = 6; } wipe(p); return ghost(p); }
  if (p.hasTag(PLAYING)) wipe(p);                      // came back after the match ended
  ensureLobby().then(() => p.isValid && toLobby(p));
});
const ownerOf = s => {
  const e = s?.damagingEntity; if (!e) return undefined;
  if (e.typeId === "minecraft:player") return { player: e, team: data(e).team };
  const pet = pets.find(x => x.id === e.id); if (pet) return { team: pet.team };
  const o = attempt(() => e.getComponent("minecraft:projectile")?.owner); return o?.typeId === "minecraft:player" ? { player: o, team: data(o).team } : undefined;
};
world.beforeEvents.entityHurt.subscribe(e => {
  const v = e.hurtEntity; if (attempt(() => v.dimension.id) !== DIM) return;
  if (v.typeId.startsWith("bw:")) { e.cancel = true; return; }
  const boom = [EntityDamageCause.blockExplosion, EntityDamageCause.entityExplosion].includes(e.damageSource.cause);
  const src = ownerOf(e.damageSource) ?? (boom ? blast : undefined), pet = pets.find(x => x.id === v.id);
  if (pet) { if (src && src.team === pet.team) e.cancel = true; return; }
  if (v.typeId !== "minecraft:player") return;
  const d = data(v);
  if (d.state !== "alive" || G.state !== "run") { e.cancel = true; return; }
  const self = src?.player?.id === v.id;
  if (src && src.team === d.team && !self) { e.cancel = true; return; }
  if (boom) e.damage = Math.min(e.damage, self ? 2 : 7);
  if (src?.player && !self) {
    d.hitBy = src.player.id; d.hitAt = system.currentTick;
    system.run(() => { if (v.isValid && v.getEffect("invisibility")) { v.removeEffect("invisibility"); armor(v); } });
  }
});

// ------------------------------------------------------------ blocks and beds
const nearBase = b => G.teams.some(t => [t.gen, t.shop, t.upg, t.spawn].some(s => Math.abs(s.x - b.x) <= 1 && Math.abs(s.z - b.z) <= 1 && b.y >= s.y && b.y <= s.y + 2))
  || G.gens.some(g => Math.abs(g.pos.x - b.x) <= 1 && Math.abs(g.pos.z - b.z) <= 1 && b.y >= g.pos.y && b.y <= g.pos.y + 2);
const outside = b => b.y < VOID_Y || b.y > TOP_Y || Math.abs(b.x) > EDGE || Math.abs(b.z) > EDGE;
world.beforeEvents.playerBreakBlock.subscribe(e => {
  const p = e.player, b = e.block; if (p.dimension.id !== DIM || p.getGameMode() === GameMode.Creative) return;
  if (G.state !== "run" || data(p).state !== "alive") { e.cancel = true; return; }
  if (b.typeId === "minecraft:bed") {
    e.cancel = true;
    const t = G.teams.find(t => t.bed && [t.foot, t.head].some(s => s.x === b.x && s.y === b.y && s.z === b.z)); if (!t) return;
    if (t.i === data(p).team) return system.run(() => p.sendMessage("§cYou can't destroy your own bed!"));
    return system.run(() => bedBroken(t, p));
  }
  const k = key(b.x, b.y, b.z); if (!placed.has(k)) { e.cancel = true; return; }
  if (!e.itemStack && !b.typeId.endsWith("_wool") && b.typeId !== "minecraft:oak_planks") {      // bare fists: wool, planks and beds only
    e.cancel = true; return system.run(() => p.onScreenDisplay.setActionBar("§cYour fists can't break that. Use a tool."));
  }
  placed.delete(k);
});
world.afterEvents.playerPlaceBlock.subscribe(({ player: p, block: b }) => {
  if (p.dimension.id !== DIM || p.getGameMode() === GameMode.Creative) return;
  const id = b.typeId, at = { x: b.x, y: b.y, z: b.z };
  if (nearBase(at) || outside(at)) { b.setType("minecraft:air"); give(p, new ItemStack(id, 1)); return p.sendMessage("§cYou can't build here."); }
  if (id === "minecraft:tnt") {
    b.setType("minecraft:air");
    const e = dim().spawnEntity("minecraft:tnt", mid(at)); tnts.push({ e, owner: p.id, team: data(p).team, pos: mid(at), at: system.currentTick + 52 }); return;
  }
  placed.add(key(b.x, b.y, b.z));
});
function bedBroken(t, by) {
  if (!t.bed) return; t.bed = false; clearBed(t); if (by) data(by).beds++;
  say(`\n§lBED DESTRUCTION > §r${t.c.color}${t.c.name} Bed§7 was destroyed by ${by ? team(by).c.color + by.name : "time"}§7!\n`);
  sound(inLobby(), "mob.enderdragon.growl"); title(mates(t.i), "§l§cBED DESTROYED!", "You will no longer respawn!", 60); sound(mates(t.i), "mob.wither.death");
}
const SPECIAL = { "minecraft:fire_charge": fireball, "minecraft:iron_golem_spawn_egg": golem, "minecraft:chest": tower };
const useCd = new Map();
function useSpecial(p, id) {
  if (data(p).state !== "alive" || G.state !== "run" || (useCd.get(p.id) ?? 0) > system.currentTick) return;
  const c = inv(p), i = p.selectedSlotIndex, it = c.getItem(i); if (it?.typeId !== id) return;
  useCd.set(p.id, system.currentTick + 8);
  if (it.amount > 1) { it.amount--; c.setItem(i, it); } else c.setItem(i);
  SPECIAL[id](p);
}
world.beforeEvents.playerInteractWithBlock.subscribe(e => {
  const p = e.player; if (p.dimension.id !== DIM || p.getGameMode() === GameMode.Creative) return;
  const id = e.itemStack?.typeId, b = e.block.typeId;
  if (G.state !== "run" || data(p).state !== "alive") { e.cancel = true; return; }
  if (SPECIAL[id]) { e.cancel = true; if (e.isFirstEvent) system.run(() => useSpecial(p, id)); return; }
  if (b === "minecraft:bed" && !(id && p.isSneaking)) e.cancel = true;         // no sleeping, but sneak-building on beds works
  else if (id && /_axe$|shears$/.test(id) && !/chest$/.test(b)) e.cancel = true; // no stripping logs
});
world.afterEvents.itemUse.subscribe(({ source: p, itemStack }) => { if (p.dimension.id === DIM && SPECIAL[itemStack.typeId]) useSpecial(p, itemStack.typeId); });
world.afterEvents.itemCompleteUse.subscribe(({ source: p, itemStack: it }) => {
  if (p.dimension.id !== DIM || data(p).state !== "alive") return; const n = it.nameTag ?? "", o = { showParticles: false };
  if (it.typeId === "minecraft:milk_bucket") { data(p).milk = 30; p.sendMessage("§aTraps ignore you for 30 seconds."); }
  else if (n.includes("Speed")) p.addEffect("speed", 900, { amplifier: 1 }); else if (n.includes("Jump")) p.addEffect("jump_boost", 900, { amplifier: 4 });
  else if (n.includes("Invis")) { p.addEffect("invisibility", 600, o); armor(p); }
});
world.afterEvents.entityHitEntity.subscribe(({ damagingEntity: a, hitEntity: v }) => {
  if (attempt(() => a.dimension.id) !== DIM || a.typeId !== "minecraft:player") return;
  if (NPCS[v.typeId]) return NPCS[v.typeId](a);
  if (v.typeId === "minecraft:player" && data(a).team !== data(v).team && data(v).state === "alive" && inv(a).getItem(a.selectedSlotIndex)?.typeId === "minecraft:stick") {
    const r = a.getViewDirection(), l = Math.hypot(r.x, r.z) || 1; attempt(() => v.applyKnockback({ x: r.x / l * 1.6, z: r.z / l * 1.6 }, 0.42));
  }
});

// ------------------------------------------------------------ explosives and gadgets
world.beforeEvents.explosion.subscribe(e => {
  if (e.dimension.id !== DIM) return;                  // only player-placed blocks break; glass is blast-proof
  if (G.sudden && e.source?.typeId === "minecraft:ender_dragon") return;
  const ok = e.getImpactedBlocks().filter(b => placed.has(key(b.x, b.y, b.z)) && b.typeId !== "minecraft:glass");
  ok.forEach(b => placed.delete(key(b.x, b.y, b.z))); e.setImpactedBlocks(ok);
});
let blast;
function explode(pos, r, owner, push) {
  const by = world.getAllPlayers().find(p => p.id === owner);
  blast = by && { player: by, team: data(by).team };     // the hurt event below reads who caused it
  try { dim().createExplosion(pos, r, { breaksBlocks: true, causesFire: false }); } catch (e) { console.warn(`[Bed Wars] explosion failed: ${e}`); } finally { blast = undefined; }
  for (const p of fighters()) {
    const d = dist(p.location, pos); if (d > r + 2.5) continue; const l = Math.hypot(p.location.x - pos.x, p.location.z - pos.z) || 1, f = push * (1 - d / (r + 4));
    attempt(() => p.applyKnockback({ x: (p.location.x - pos.x) / l * f, z: (p.location.z - pos.z) / l * f }, 0.45 + 0.35 * f));
  }
}
function fireball(p) {
  const v = p.getViewDirection(), h = p.getHeadLocation(), e = dim().spawnEntity("bw:fireball", { x: h.x + v.x * 1.4, y: h.y + v.y * 1.4 - 0.1, z: h.z + v.z * 1.4 });
  const c = e.getComponent("minecraft:projectile"); c.owner = p; c.shoot({ x: v.x * 1.4, y: v.y * 1.4, z: v.z * 1.4 });
  flights.push({ kind: "fireball", e, id: e.id, owner: p.id, team: data(p).team, end: system.currentTick + 120 }); p.dimension.playSound("mob.ghast.fireball", h);
}
function hitSomething(projectile, location) {
  const id = attempt(() => projectile.id), i = flights.findIndex(f => f.id === id); if (i < 0) return; const [f] = flights.splice(i, 1);
  if (f.kind === "fireball") { explode(location, 2.6, f.owner, 1.7); attempt(() => f.e.isValid && f.e.remove()); }
  if (f.kind === "bug") pet("minecraft:silverfish", location, f.team, 15);
}
world.afterEvents.projectileHitBlock.subscribe(e => e.dimension.id === DIM && hitSomething(e.projectile, e.location));
world.afterEvents.projectileHitEntity.subscribe(e => e.dimension.id === DIM && hitSomething(e.projectile, e.location));
world.afterEvents.entitySpawn.subscribe(({ entity: e }) => {
  if (attempt(() => e.dimension.id) !== DIM) return;
  if (e.typeId === "minecraft:chicken") return attempt(() => e.remove());
  const kind = { "minecraft:egg": "egg", "minecraft:snowball": "bug" }[e.typeId]; if (!kind) return;
  system.run(() => { const o = attempt(() => e.getComponent("minecraft:projectile").owner); if (o?.typeId === "minecraft:player") flights.push({ kind, e, id: e.id, owner: o.id, team: data(o).team, born: system.currentTick, end: system.currentTick + 120 }); });
});
function wool(x, y, z, t) {
  const at = { x: Math.floor(x), y: Math.floor(y), z: Math.floor(z) }; if (outside(at) || nearBase(at)) return;
  attempt(() => { const b = dim().getBlock(at); if (b?.isAir) { b.setType(`minecraft:${C.TEAMS[t].block}_wool`); placed.add(key(at.x, at.y, at.z)); } });
}
function pet(type, loc, t, life) { attempt(() => { const e = dim().spawnEntity(type, loc); e.nameTag = `${C.TEAMS[t].color}${C.TEAMS[t].name}'s ${life > 60 ? "Dream Defender" : "Bed Bug"}`; pets.push({ e, id: e.id, team: t, life }); }); }
function golem(p) { pet("minecraft:iron_golem", p.location, data(p).team, 240); }
function tower(p) {
  const v = p.getViewDirection(), [dx, dz] = Math.abs(v.x) > Math.abs(v.z) ? [Math.sign(v.x), 0] : [0, Math.sign(v.z) || 1], t = data(p).team;
  const x = Math.floor(p.location.x) + dx * 3, y = Math.floor(p.location.y), z = Math.floor(p.location.z) + dz * 3;
  for (let h = 0; h < 5; h++) for (let a = -1; a < 2; a++) for (let b = -1; b < 2; b++) if ((a || b) && !(h < 2 && a === -dx && b === -dz)) wool(x + a, y + h, z + b, t);
  for (let a = -2; a < 3; a++) for (let b = -2; b < 3; b++) { if (a || b) wool(x + a, y + 5, z + b, t); if (Math.max(Math.abs(a), Math.abs(b)) === 2 && (a + b) % 2 === 0) wool(x + a, y + 6, z + b, t); }
  const face = dz > 0 ? 2 : dz < 0 ? 3 : dx > 0 ? 4 : 5;  // ladder hangs on the far wall
  for (let h = 0; h < 6; h++) attempt(() => { const b = dim().getBlock({ x, y: y + h, z }); if (b?.isAir) { b.setPermutation(BlockPermutation.resolve("minecraft:ladder", { facing_direction: face })); placed.add(key(x, y + h, z)); } });
}

// ------------------------------------------------------------ shops
function pay(p, cur, cost) {
  if (count(p, CUR[cur]) < cost) { p.sendMessage(`§cYou need ${cost} ${cur}!`); sound([p], "note.bass"); return false; }
  take(p, CUR[cur], cost); sound([p], "note.pling"); return true;
}
const GIVE = {
  wool: p => new ItemStack(`minecraft:${team(p).c.block}_wool`, 16), clay: p => new ItemStack(`minecraft:${team(p).c.block}_terracotta`, 16), glass: () => new ItemStack("minecraft:glass", 4),
  endstone: () => new ItemStack("minecraft:end_stone", 12), ladder: () => new ItemStack("minecraft:ladder", 8), planks: () => new ItemStack("minecraft:oak_planks", 16), obsidian: () => new ItemStack("minecraft:obsidian", 4),
  kbstick: () => make("minecraft:stick", 1, { name: "Knockback Stick", lore: "§7Knockback I" }), arrow: () => new ItemStack("minecraft:arrow", 6), bow: () => make("minecraft:bow"),
  bow2: () => make("minecraft:bow", 1, { ench: { power: 1 } }), bow3: () => make("minecraft:bow", 1, { ench: { power: 1, punch: 1 } }),
  speed: () => make("minecraft:potion", 1, { name: "§bSpeed II (45s)" }), jump: () => make("minecraft:potion", 1, { name: "§aJump Boost V (45s)" }), invis: () => make("minecraft:potion", 1, { name: "§7Invisibility (30s)" }),
  gapple: () => new ItemStack("minecraft:golden_apple", 1), bedbug: () => make("minecraft:snowball", 1, { name: "Bed Bug" }), golem: () => make("minecraft:iron_golem_spawn_egg", 1, { name: "Dream Defender" }),
  fireball: () => make("minecraft:fire_charge", 1, { name: "§6Fireball" }), tnt: () => new ItemStack("minecraft:tnt", 1), pearl: () => new ItemStack("minecraft:ender_pearl", 1), water: () => new ItemStack("minecraft:water_bucket", 1),
  egg: () => make("minecraft:egg", 1, { name: "Bridge Egg" }), milk: () => make("minecraft:milk_bucket", 1, { name: "Magic Milk" }), sponge: () => new ItemStack("minecraft:sponge", 4), tower: () => make("minecraft:chest", 1, { name: "§ePopup Tower" }),
};
function buy(p, it) {
  const d = data(p), cost = it.cost[G.big], lv = { chain: 1, ironarmor: 2, diaarmor: 3 }[it.key], own = () => p.sendMessage("§cYou already have that!");
  if (lv) { if (d.armor >= lv) return own(); if (pay(p, it.cur, cost)) { d.armor = lv; armor(p); } }
  else if (it.key === "shears") { if (d.shears) return own(); if (pay(p, it.cur, cost)) { d.shears = true; sync(p); } }
  else if (it.key.endsWith("_sword")) { if (pay(p, it.cur, cost)) { give(p, sword(p, it.key.replace("_sword", ""))); sync(p); } }
  else if (pay(p, it.cur, cost)) give(p, GIVE[it.key](p));
}
// The shops are real chests. Every slot holds an icon whose first lore line starts with a hidden number (its id). Taking an icon
// out in any way means "buy this" or "open this tab": the icon is taken back, the purchase happens, and the chest is refilled.
const TABS = [["quick", "Quick Buy", "nether_star"], ["blocks", "Blocks", "brick_block"], ["combat", "Combat", "golden_sword"], ["armor", "Armor", "chainmail_chestplate"], ["tools", "Tools", "stone_pickaxe"], ["utility", "Potions and Utility", "brewing_stand"]];
const GRID = [10, 11, 12, 13, 14, 15, 16, 19, 20, 21, 22, 23, 24, 25];                     // two rows of seven under the tabs
const ID = { item: 10, pick: 60, axe: 61, up: 70, trap: 80 };
const IOF = { chain: "chainmail_boots", ironarmor: "iron_boots", diaarmor: "diamond_boots" };
const UI = { sharp: "iron_sword", prot: "iron_chestplate", haste: "golden_pickaxe", forge: "furnace", pool: "beacon", dragon: "dragon_egg" }, TI = ["tripwire_hook", "feather", "redstone_torch", "iron_pickaxe"];
const hide = id => `§r§${Math.floor(id / 10)}§${id % 10}§r`;
const iconId = it => { const m = /^§r§(\d)§(\d)§r/.exec(it?.getLore()[0] ?? ""); return m ? +(m[1] + m[2]) : -1; };
function icon(slot, id, item, name, lines, n = 1) {
  const it = typeof item === "string" ? new ItemStack(item.includes(":") ? item : `minecraft:${item}`, n) : item;
  it.nameTag = `§r${name}`; it.setLore([hide(id) + (lines[0] ?? ""), ...lines.slice(1)]);
  return { slot, id, it, sig: `${it.typeId}|${it.amount}|${it.nameTag}|${it.getLore().join("|")}` };
}
const offer = (cost, cur, tip) => [`§7Cost: ${CCOL[cur]}${cost} ${cap(cur)}`, `§7${tip}`, "§eTake it to buy"];
/** What a chest should show to player p. */
function shelf(s, p) {
  const out = [], d = data(p), t = team(p);
  if (s.kind === "item") {
    TABS.forEach(([, name, item], i) => out.push(icon(i + 1, i + 1, item, (i + 1 === s.page ? "§a§l" : "§e") + name, [i + 1 === s.page ? "§7You are here" : "§7Take it to open"])));
    const page = TABS[s.page - 1][0], keys = page === "quick" ? [...C.QUICK, "pick", "axe"] : [...C.ITEMS.filter(x => x.tab === page).map(x => x.key), ...(page === "tools" ? ["pick", "axe"] : [])];
    keys.forEach((k, i) => {
      if (k === "pick" || k === "axe") {
        const list = k === "pick" ? C.PICKS : C.AXES, x = list[d[k]];
        out.push(x ? icon(GRID[i], ID[k], x.item, x.name, offer(x.cost, x.cur, "Drops one level when you die, never below wood.")) : icon(GRID[i], ID[k], list[3].item, `§a${k === "pick" ? "Pickaxe" : "Axe"}: max level`, ["§7You have the best one."]));
        return;
      }
      const n = C.ITEMS.findIndex(x => x.key === k), x = C.ITEMS[n];
      out.push(icon(GRID[i], ID.item + n, GIVE[k] ? GIVE[k](p) : IOF[k] ?? k, x.name + (x.n > 1 ? ` x${x.n}` : ""), offer(x.cost[G.big], x.cur, x.tip)));
    });
  } else {
    C.UPGRADES.forEach((u, i) => {
      const c = u.cost[G.big], l = t.up[u.key], slot = [1, 2, 3, 5, 6, 7][i];
      out.push(l < c.length ? icon(slot, ID.up + i, UI[u.key], `§b${u.name}${c.length > 1 ? " " + ROMAN[l + 1] : ""}`, offer(c[l], "diamond", u.tip)) : icon(slot, ID.up + i, UI[u.key], `§a${u.name}: maxed`, [`§7${u.tip}`]));
    });
    C.TRAPS.forEach((x, i) => out.push(icon([10, 12, 14, 16][i], ID.trap + i, TI[i], (t.traps.length < 3 ? "§e" : "§c") + x.name, t.traps.length < 3 ? offer(C.TRAP_COST[t.traps.length], "diamond", x.tip) : [`§7${x.tip}`, "§cYour trap queue is full (3)."])));
    for (let i = 0; i < 3; i++) { const q = t.traps[i]; out.push(q === undefined ? icon(21 + i, 0, "light_gray_stained_glass_pane", `§7Trap ${i + 1}: empty`, ["§7Traps you buy wait here and go off in order."]) : icon(21 + i, 0, TI[q], `§eTrap ${i + 1}: ${C.TRAPS[q].name}`, [`§7${C.TRAPS[q].tip}`])); }
  }
  const used = new Set(out.map(o => o.slot));
  for (let i = 0; i < 27; i++) if (!used.has(i)) out.push(icon(i, 0, "gray_stained_glass_pane", "§8-", []));
  return out;
}
const sigOf = it => it ? `${it.typeId}|${it.amount}|${it.nameTag}|${it.getLore().join("|")}` : "";
/** The 27 slots of a shop: the villager's own inventory, or the chest on the counter. */
function box(s) {
  if (!s.keeperId) return dim().getBlock(s.pos)?.getComponent("minecraft:inventory")?.container;
  if (!s.keeper.isValid) { const e = world.getEntity(s.keeperId); if (!e) return; s.keeper = e; }
  return s.keeper.getComponent("minecraft:inventory")?.container;
}
/** Puts the right icons in the chest. Anything a player put in goes back to player p. */
function stock(s, p) {
  const c = box(s); if (!c) return;
  s.shown = shelf(s, p);
  for (const o of s.shown) {
    const it = c.getItem(o.slot); if (sigOf(it) === o.sig) continue;
    c.setItem(o.slot, o.it); if (it && iconId(it) < 0) give(p, it);
  }
}
/** Removes every shop icon a player holds and returns the ids. */
function stripIcons(p) {
  const ids = [], see = (it, clear) => { const id = iconId(it); if (id >= 0) { ids.push(id); clear(); } };
  each(p, (it, i, c) => see(it, () => c.setItem(i)));
  attempt(() => { const c = p.getComponent("minecraft:cursor_inventory"); see(c?.item, () => c.clear()); });
  attempt(() => { const e = p.getComponent("minecraft:equippable"); for (const s of [EquipmentSlot.Offhand, EquipmentSlot.Head, EquipmentSlot.Chest, EquipmentSlot.Legs, EquipmentSlot.Feet]) see(e.getEquipment(s), () => e.setEquipment(s)); });
  return ids;
}
function pick(p, id, moved) {
  if (id >= 1 && id <= 6) { const s = moved.find(s => s.kind === "item"); if (s) s.page = id; return sound([p], "random.click"); }
  if (id === ID.pick || id === ID.axe) {
    const k = id === ID.pick ? "pick" : "axe", x = (k === "pick" ? C.PICKS : C.AXES)[data(p)[k]]; if (!x) return p.sendMessage("§cYou already have that!");
    if (pay(p, x.cur, x.cost)) { drop(p, i => i.endsWith(k === "pick" ? "_pickaxe" : "_axe")); data(p)[k]++; sync(p); } return;
  }
  if (id >= ID.trap) return buyTrap(p, id - ID.trap);
  if (id >= ID.up) return buyUpgrade(p, C.UPGRADES[id - ID.up]);
  if (id >= ID.item) buy(p, C.ITEMS[id - ID.item]);
}
const told = (p, n) => mates(team(p).i).forEach(m => m.sendMessage(`§a${p.name} purchased §6${n}`));
function buyUpgrade(p, u) {
  const t = team(p), c = u.cost[G.big], l = t.up[u.key]; if (l >= c.length) return p.sendMessage("§cYou already have that!");
  if (!pay(p, "diamond", c[l])) return;
  t.up[u.key]++; told(p, u.name + (c.length > 1 ? " " + ROMAN[l + 1] : ""));
  for (const m of mates(t.i)) if (data(m).state === "alive") { if (u.key === "prot") armor(m); sync(m); }
}
function buyTrap(p, i) {
  const t = team(p); if (t.traps.length >= 3) return p.sendMessage("§cYour trap queue is full (3).");
  if (pay(p, "diamond", C.TRAP_COST[t.traps.length])) { t.traps.push(i); told(p, C.TRAPS[i].name); }
}
/** Every tick: look for icons that left a chest near a player. */
let shopTick = 0;
function shops() {
  const all = fighters(); shopTick++;
  const busy = []; for (const s of G.shops) { const n = all.map(p => [dist(mid(s.pos), p.location), p]).filter(a => a[0] < 9).sort((a, b) => a[0] - b[0]); if (n.length) busy.push([s, n[0][1]]); }
  if (!busy.length) return;
  const moved = busy.filter(([s]) => attempt(() => {
    const c = box(s);
    return s.shown.length && s.shown.some(o => { const it = c.getItem(o.slot); return !it || it.amount !== o.it.amount || iconId(it) !== o.id; });
  }, false));
  if (moved.length) {
    for (const p of all) if (moved.some(([s]) => dist(mid(s.pos), p.location) < 14)) { const id = Math.max(0, ...stripIcons(p)); if (id) attempt(() => pick(p, id, moved.map(m => m[0]).sort((a, b) => dist(mid(a.pos), p.location) - dist(mid(b.pos), p.location)))); }
    for (const [s] of moved) for (const e of dim().getEntities({ type: "minecraft:item", location: mid(s.pos), maxDistance: 14 })) attempt(() => { if (iconId(e.getComponent("minecraft:item").itemStack) >= 0) e.remove(); });
  }
  for (const [s, p] of moved.length ? moved : shopTick % 20 === 0 || busy.some(b => !b[0].shown.length) ? busy : []) attempt(() => stock(s, p));
}
const opened = new Map(), once = f => p => { if ((opened.get(p.id) ?? -99) > system.currentTick - 10) return; opened.set(p.id, system.currentTick); Promise.resolve(f(p)).catch(e => console.warn(`[Bed Wars] ${e}`)); };
const NPCS = { "bw:host": once(menu) };
world.beforeEvents.playerInteractWithEntity.subscribe(e => { const f = NPCS[e.target.typeId]; if (f) { e.cancel = true; const p = e.player; system.run(() => f(p)); } });

// ------------------------------------------------------------ generators, traps, timeline
function around(pos, id, r) { let n = 0; for (const e of dim().getEntities({ type: "minecraft:item", location: mid(pos), maxDistance: r })) { const s = e.getComponent("minecraft:item")?.itemStack; if (s?.typeId === id) n += s.amount; } return n; }
function yieldItem(pos, cur, cap, r = 3) { attempt(() => { if (around(pos, CUR[cur], r) < cap) { const m = mid(pos); dim().spawnItem(new ItemStack(CUR[cur], 1), { x: m.x, y: m.y + 0.3, z: m.z }).clearVelocity(); } }); }
function forge(t) {                                    // every 5 ticks; rate 100 = 1 iron/s and 1 gold/3s
  const [rate, ci, cg, em] = C.FORGE[t.up.forge]; t.ia += rate; t.ga += rate; t.ea += em;
  if (t.ia >= 400) { t.ia -= 400; yieldItem(t.gen, "iron", ci); } if (t.ga >= 1200) { t.ga -= 1200; yieldItem(t.gen, "gold", cg); } if (t.ea >= 120) { t.ea -= 120; yieldItem(t.gen, "emerald", 10); }
}
function trap(t, foes) {
  const i = t.traps.shift(), us = mates(t.i); t.cd = 15;
  for (const p of foes) {
    p.sendMessage("§cYou set off a trap!");
    if (i === 0) { p.addEffect("blindness", 160); p.addEffect("slowness", 160); } if (i === 2) { p.removeEffect("invisibility"); armor(p); } if (i === 3) p.addEffect("mining_fatigue", 200);
  }
  if (i === 1) for (const p of us) if (data(p).state === "alive" && dist(p.location, t.foot) < 30) { p.addEffect("speed", 300, { amplifier: 1 }); p.addEffect("jump_boost", 300, { amplifier: 1 }); }
  title(us, "§l§cTRAP TRIGGERED!", `§e${foes[0].name} is in your base!`); sound(us, "note.pling", { pitch: 2 });
}
function event(i) {
  if (i < 4) {
    const dia = i % 2 === 0, k = dia ? "dt" : "et"; G[k]++; const tb = dia ? C.DIAMOND : C.EMERALD, tk = dia ? "dTimer" : "eTimer"; G[tk] = Math.min(G[tk], tb[G[k]][0]);
    say(`${dia ? "§bDiamond" : "§2Emerald"} Generators§e are now Tier §c${ROMAN[G[k] + 1]}`);
  } else if (i === 4) { for (const t of G.teams) if (t.bed) { t.bed = false; clearBed(t); } title(inLobby(), "§l§cALL BEDS DESTROYED", "Nobody respawns any more", 60); sound(inLobby(), "mob.enderdragon.growl"); }
  else if (i === 5) { G.sudden = true; title(inLobby(), "§l§cSUDDEN DEATH", " ", 60); for (const t of G.teams) if (!t.dead) for (let k = 0; k <= t.up.dragon; k++) attempt(() => dim().spawnEntity("minecraft:ender_dragon", { x: k * 8, y: 100, z: t.i * 4 })); }
  else finish(null);
}
function second() {
  G.time++; const ev = C.EVENTS.findIndex(e => e[0] === G.time); if (ev >= 0) event(ev); if (G.state !== "run") return;
  for (const p of world.getAllPlayers()) {
    const d = data(p); if (d.match !== G.id || !p.hasTag(TAG)) continue;
    if (d.milk > 0) d.milk--;
    if (d.state !== "alive" && p.getGameMode() !== GameMode.Spectator && p.getComponent("minecraft:health").currentValue > 0) attempt(() => ghost(p));   // in case the respawn event was missed
    if (d.state === "waiting") { d.wait--; if (d.wait <= 0) spawn(p); else title([p], "§cYOU DIED!", `§eYou will respawn in §c${d.wait}§e seconds!`, 25); } else if (d.state === "alive") attempt(() => sync(p));
  }
  if (--G.dTimer <= 0) { const [s, cap] = C.DIAMOND[G.dt]; G.dTimer = s; G.gens.forEach(g => g.kind === "diamond" && yieldItem(g.pos, "diamond", cap, 4)); }
  if (--G.eTimer <= 0) { const [s, cap] = C.EMERALD[G.et]; G.eTimer = s; G.gens.forEach(g => g.kind === "emerald" && yieldItem(g.pos, "emerald", cap, 4)); }
  for (const g of G.gens) attempt(() => { if (!g.holo.isValid) { const h = world.getEntity(g.hid); if (!h) return; g.holo = h; } const d = g.kind === "diamond"; g.holo.nameTag = `§eTier ${ROMAN[(d ? G.dt : G.et) + 1]}\n§l${d ? "§bDiamond" : "§2Emerald"}§r\n§eSpawns in §c${d ? G.dTimer : G.eTimer}§e seconds`; });
  const foesAll = fighters();
  for (const t of G.teams) {
    if (t.dead) continue; t.alive = mates(t.i).length; t.gone = t.alive ? 0 : t.gone + 1;
    if (!G.solo && !t.alive && (!t.bed || t.gone >= 30)) { t.dead = true; if (t.bed) { t.bed = false; clearBed(t); } say(`\n§lTEAM ELIMINATED > §r${t.c.color}${t.c.name} Team§c is out!\n`); continue; }
    if (t.up.pool) for (const p of foesAll) if (data(p).team === t.i && dist(p.location, t.foot) < 20) p.addEffect("regeneration", 60, { showParticles: false });
    if (t.cd > 0) { t.cd--; continue; }
    if (t.traps.length) { const f = foesAll.filter(p => data(p).team !== t.i && !data(p).milk && dist(p.location, t.foot) < 12); if (f.length) trap(t, f); }
  }
  for (const x of pets) {
    x.life--; if (x.life <= 0 || !x.e.isValid) { attempt(() => x.e.isValid && x.e.remove()); x.life = 0; continue; }
    if (x.e.typeId === "minecraft:iron_golem" && x.life % 2 === 0) {           // provoke the golem at the nearest enemy
      const f = foesAll.filter(p => data(p).team !== x.team).map(p => [dist(p.location, x.e.location), p]).filter(a => a[0] < 14).sort((a, b) => a[0] - b[0])[0];
      if (f) attempt(() => x.e.applyDamage(1, { cause: EntityDamageCause.entityAttack, damagingEntity: f[1] }));
    }
  }
  pets = pets.filter(x => x.life > 0); board();
  if (!G.solo) { const left = G.teams.filter(t => !t.dead); if (left.length < 2) finish(left[0] ?? null); }
}
let sub = 0;
system.runInterval(() => {
  const now = system.currentTick; sub++;
  for (const p of world.getAllPlayers()) if (p.hasTag(TAG) && data(p).state === "lobby" && p.dimension.id === DIM && p.location.y < LY - 15) toLobby(p);
  if (G.state !== "run") return;
  attempt(shops);
  for (const p of fighters()) if (p.dimension.id === DIM && outside(p.location)) { died(p); if (data(p).state !== "alive") ghost(p); }
  for (const f of flights) {
    if (!f.e.isValid) continue;
    if (now > f.end) { attempt(() => f.e.remove()); continue; }
    if (f.kind === "egg" && now - f.born > 2 && now - f.born < 34) { const l = f.e.location; for (const a of [0, 1]) for (const b of [0, 1]) wool(l.x + a, l.y - 2, l.z + b, f.team); }
  }
  flights = flights.filter(f => now <= f.end);
  for (const t of tnts) { if (t.e.isValid) t.pos = { ...t.e.location }; if (now >= t.at) { attempt(() => t.e.isValid && t.e.remove()); explode({ x: t.pos.x, y: t.pos.y + 0.5, z: t.pos.z }, 3.6, t.owner, 2); } }
  tnts = tnts.filter(t => now < t.at);
  if (sub % 5 === 0) for (const t of G.teams) if (!t.dead) forge(t);
  if (sub % 20 === 0) second();
}, 1);
// Food bar stays full in a match; natural healing is off, so this heals nobody
system.runInterval(() => { for (const p of world.getAllPlayers()) if (p.hasTag(TAG) && data(p).state === "alive") attempt(() => p.getComponent("minecraft:player.hunger").resetToMaxValue()); }, 10);
system.runInterval(() => { for (const p of world.getAllPlayers()) if (p.hasTag(TAG) && data(p).state === "lobby") p.addEffect("saturation", 60, { showParticles: false }); }, 40);

// ------------------------------------------------------------ scoreboard
let lines = [];
function board(fresh) {
  let o = world.scoreboard.getObjective("bw_side");
  if (fresh || !o) { if (o) world.scoreboard.removeObjective(o); o = world.scoreboard.addObjective("bw_side", "§l§eBED WARS"); lines = []; world.scoreboard.setObjectiveAtDisplaySlot(DisplaySlotId.Sidebar, { objective: o, sortOrder: ObjectiveSortOrder.Descending }); }
  const nx = C.EVENTS.find(e => e[0] > G.time) ?? ["", ""], s = nx[0] - G.time, mark = t => `${t.c.color}${t.c.name}§r ${t.dead ? "§c✘" : t.bed ? "§a✔" : `§e${t.alive}`}`;
  const out = [`${nx[1]} in §a${Math.floor(s / 60)}:${String(s % 60).padStart(2, "0")}`, "§r "];
  if (G.n <= 8) G.teams.forEach(t => out.push(mark(t))); else for (let i = 0; i < 8; i++) out.push(mark(G.teams[i]) + (G.teams[i + 8] ? "§r   " + mark(G.teams[i + 8]) : ""));
  for (let i = 0; i < Math.max(lines.length, out.length); i++) if (lines[i] !== out[i]) { if (lines[i] !== undefined) attempt(() => o.removeParticipant(lines[i])); if (out[i] !== undefined) o.setScore(out[i], 20 - i); }
  lines = out;
}

// ------------------------------------------------------------ end and reset
function finish(t) {
  if (G.state !== "run") return; G.state = "end"; const all = inLobby(), win = t ? all.filter(p => data(p).match === G.id && data(p).team === t.i) : [];
  title(all.filter(p => !win.includes(p)), "§l§cGAME OVER!", "§7Thanks for playing", 100); title(win, "§l§6VICTORY!", "§7Thanks for playing", 100); sound(win, "random.levelup");
  say("§l§a------------- BED WARS -------------"); say(t ? `§eWinner: ${t.c.color}${t.c.name} Team §7(${win.map(p => p.name).join(", ")})` : "§eIt's a draw!");
  for (const d of PL.values()) if (d.match === G.id) say(`§f${d.name}§7: kills §f${d.kills}§7, final kills §f${d.finals}§7, beds §f${d.beds}`);
  const id = G.id; for (let i = 0; i < 8; i++) system.runTimeout(() => { if (G.id === id && G.state === "end") for (const p of win) attempt(() => dim().spawnEntity("minecraft:fireworks_rocket", p.location)); }, i * 25);
  system.runTimeout(() => { if (G.id === id && G.state === "end") reset(); }, 240);
}
async function reset(by) {
  if (G.state === "clear") return; if (G.state === "idle") return by?.sendMessage("§7Nothing to reset: the arena is already clear.");
  G.state = "clear"; G.id++; say("§7Resetting the arena..."); await system.waitTicks(1);
  for (const p of inLobby()) attempt(() => { if (data(p).state !== "lobby") wipe(p); toLobby(p); });
  await clearArena();
}
async function clearArena() {
  G.state = "clear"; G.sudden = false; await G.building?.catch(() => {});   // let a half-built island finish before wiping it
  attempt(() => world.scoreboard.removeObjective("bw_side")); restoreRules();
  const T = world.tickingAreaManager; for (const t of T.getAllTickingAreas()) if (t.identifier.startsWith("bw_")) attempt(() => T.removeTickingArea(t.identifier));
  const air = "minecraft:air", junk = () => dim().getEntities({ excludeTypes: ["minecraft:player", "bw:host"] }).forEach(e => attempt(() => e.remove()));
  try {
    for (let x = -128; x < 128; x += 64) for (let z0 = -128; z0 < 128; z0 += 128) await Promise.all([z0, z0 + 64].map(z =>
      withArea("clear", { x, y: Y, z }, { x: x + 63, y: Y, z: z + 63 }, async () => {
        junk();
        for (let a = 0; a < 64; a += 16) { for (let b = 0; b < 64; b += 16) for (const y of [30, 94]) attempt(() => dim().fillBlocks(new BlockVolume({ x: x + a, y, z: z + b }, { x: x + a + 15, y: y + 63, z: z + b + 15 }), air, { ignoreChunkBoundErrors: true })); await system.waitTicks(1); }
        junk();
      })));
    placed.clear(); pets = []; tnts = []; flights = []; G.teams = []; G.gens = []; G.shops = []; world.setDynamicProperty("bw:dirty", false); say("§aArena is clean. Ready for the next match!");
  } catch (e) { console.error(`[Bed Wars] reset failed: ${e}`); say("§cReset did not finish. Run /bw:reset again."); G.state = "end"; return; }
  G.state = "idle";
}

// ------------------------------------------------------------ setup
system.beforeEvents.startup.subscribe(e => {
  e.dimensionRegistry.registerCustomDimension(DIM);
  const cmd = (name, description, permissionLevel, f) => e.customCommandRegistry.registerCommand({ name, description, permissionLevel, cheatsRequired: false }, o => {
    const p = o.sourceEntity; if (p?.typeId !== "minecraft:player") return { status: CustomCommandStatus.Failure, message: "Players only." };
    system.run(() => Promise.resolve(f(p)).catch(x => console.warn(`[Bed Wars] ${x}`))); return { status: CustomCommandStatus.Success };
  });
  cmd("bw:menu", "Open the Bed Wars menu", CommandPermissionLevel.Any, menu);
  cmd("bw:join", "Join the Bed Wars lobby", CommandPermissionLevel.Any, join);
  cmd("bw:lobby", "Bring every player to the Bed Wars lobby", CommandPermissionLevel.GameDirectors, bringAll);
  cmd("bw:leave", "Leave Bed Wars (the host takes everyone out)", CommandPermissionLevel.Any, leaveAll);
  cmd("bw:start", "Start a Bed Wars match", CommandPermissionLevel.GameDirectors, start);
  cmd("bw:reset", "Stop the match and clear the arena", CommandPermissionLevel.GameDirectors, reset);
});
world.afterEvents.worldLoad.subscribe(() => {
  if (world.getDynamicProperty("bw:dirty")) clearArena();        // the world closed in the middle of a match
  // after /reload the players are still here, but the match is not
  for (const p of world.getAllPlayers()) if (p.hasTag(TAG)) { if (p.hasTag(PLAYING)) attempt(() => wipe(p)); ensureLobby().then(() => p.isValid && toLobby(p)); }
  system.runTimeout(() => world.sendMessage("§c§lBed Wars§r §7loaded. Type §a/bw:menu§7 to play."), 100);
});
