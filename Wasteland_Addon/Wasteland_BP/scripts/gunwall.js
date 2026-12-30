import { BlockPermutation, ItemStack, system, world } from "@minecraft/server";
import { ActionFormData, FormCancelationReason } from "@minecraft/server-ui";
import { GUNWALL as G, IDS, NAMES, UI } from "./config.js";
import { gain, lucky } from "./skills.js";
import { count, give, take, wall as ray } from "./util.js";

// Guns are put together on a wall: every part has a frame of its own there. Which parts and which guns is the same as on the old bench.
const PANEL = "wl:gun_panel", ITEM = "wl:gun_wall", OUT = { north: [0, -1], south: [0, 1], west: [-1, 0], east: [1, 0] }, KEEP = "wl:gw:";
const attempt = (f, fallback) => { try { return f(); } catch { return fallback; } };
const say = (p, text) => p.onScreenDisplay.setActionBar(text), hand = p => p.getComponent("minecraft:equippable")?.getEquipment("Mainhand");
const slots = UI.gun_bench.slots, makes = UI.gun_bench.makes, SLOT = Object.fromEntries(Object.entries(G.cells).map(([s, [c, r]]) => [r * G.cols + c, s]));
const walls = new Map();                // "dimension,x,y,z" of the cell in the middle -> { key, dim, at, front, has: { slot: [item, how many] }, want }
const parse = key => { const [dim, x, y, z] = key.split(","); return { dim, at: { x: +x, y: +y, z: +z } }; };
const save = g => world.setDynamicProperty(KEEP + g.key, JSON.stringify([g.front, g.has, g.want]));
export function loadWalls() { for (const id of world.getDynamicPropertyIds()) if (id.startsWith(KEEP)) attempt(() => { const key = id.slice(KEEP.length), [front, has, want] = JSON.parse(world.getDynamicProperty(id)); walls.set(key, { key, ...parse(key), front, has, want }); }); }

/** Where cell i is. Columns count from the reader's left, who looks the other way than the board does. */
function place(at, front, i) { const [x, z] = OUT[front], c = i % G.cols - (G.cols - 1) / 2, r = Math.floor(i / G.cols) - 1; return { x: at.x + z * c, y: at.y - r, z: at.z - x * c }; }
const CELLS = Array.from({ length: G.cols * G.rows }, (_, i) => i);
const blockAt = (g, i) => attempt(() => world.getDimension(g.dim).getBlock(place(g.at, g.front, i)));
function wallOf(block) {
  const { "wl:cell": i, "wl:front": front } = block.permutation.getAllStates(), o = place({ x: 0, y: 0, z: 0 }, front, i), at = { x: block.x - o.x, y: block.y - o.y, z: block.z - o.z }, key = `${block.dimension.id},${at.x},${at.y},${at.z}`;
  if (!walls.has(key)) walls.set(key, { key, dim: block.dimension.id, at, front, has: {}, want: undefined });       // one in a copied structure
  return walls.get(key);
}
/** Is there something solid behind it? */
const backed = (dim, at, front) => { const [x, z] = OUT[front], hit = ray(dim, { x: at.x + 0.5, y: at.y + 0.5, z: at.z + 0.5 }, { x: -x, y: 0, z: -z }, 0.7); return !!hit && hit.far < 0.52; };

function putUp(p, block, face) {
  const dim = p.dimension, flat = { North: "north", South: "south", West: "west", East: "east" }[face], yaw = p.getRotation().y;
  const front = flat ?? ["north", "east", "south", "west"][Math.round((yaw + 360) / 90) % 4];
  const step = { Up: [0, 1, 0], Down: [0, -1, 0], North: [0, 0, -1], South: [0, 0, 1], West: [-1, 0, 0], East: [1, 0, 0] }[face], at = { x: block.x + step[0], y: block.y + step[1], z: block.z + step[2] };
  // the block they tapped only has to be a part of it
  const tries = CELLS.map(i => place(at, front, i)).sort((a, b) => far(a, at) - far(b, at)).filter(c => CELLS.every(i => { const q = place(c, front, i); return attempt(() => dim.getBlock(q).isAir, false) && backed(dim, q, front); }));
  if (!tries.length) return say(p, "§e" + G.room);
  if (hand(p)?.typeId !== ITEM) return;
  if (p.getGameMode() !== "Creative") take(p, "gun_wall", 1);
  for (const i of CELLS) dim.getBlock(place(tries[0], front, i)).setPermutation(BlockPermutation.resolve(PANEL, { "wl:cell": i, "wl:front": front }));
  const g = wallOf(dim.getBlock(tries[0])); g.has = {}; g.want = undefined; save(g);
  dim.playSound("random.anvil_land", at, { volume: 0.5, pitch: 1.4 });
}
const far = (a, b) => Math.hypot(a.x - b.x, a.y - b.y, a.z - b.z);

/** It is gone, all of it. Parts and panel go to whoever took it down, or on the ground. */
function takeDown(g, p) {
  if (!walls.delete(g.key)) return;
  world.setDynamicProperty(KEEP + g.key, undefined);
  const dim = world.getDimension(g.dim), [x, z] = OUT[g.front], at = { x: g.at.x + 0.5 + x * 0.2, y: g.at.y + 0.5, z: g.at.z + 0.5 + z * 0.2 };
  for (const i of CELLS) { const b = blockAt(g, i); if (b?.typeId === PANEL) b.setType("minecraft:air"); }
  const out = (k, n) => { if (p) return give(p, k, n); const id = IDS[k][0], most = new ItemStack(id).maxAmount; for (; n > 0; n -= most) dim.spawnItem(new ItemStack(id, Math.min(n, most)), at); };
  for (const [k, n] of Object.values(g.has)) out(k, n);
  out("gun_wall", 1);
}

/** What the parts on it make. */
function result(g) {
  const same = makes.find(m => slots.every(s => m.parts[s.id]?.[0] === g.has[s.id]?.[0])), m = same ?? makes.find(q => q.item === g.want);
  return { m, ready: !!same && Object.entries(m.parts).every(([s, [, n]]) => g.has[s][1] >= n) };
}
const missing = (g, m) => Object.entries(m.parts).map(([s, [k, n]]) => [k, n - (g.has[s]?.[0] === k ? g.has[s][1] : 0)]).filter(([, n]) => n > 0).map(([k, n]) => `${n} ${NAMES[k]}`).join(", ");
function show(g) {
  const { m, ready } = result(g);
  for (const i of CELLS) {
    const s = SLOT[i], b = blockAt(g, i);
    if (!s || b?.typeId !== PANEL) continue;
    const n = s === "result" ? makes.indexOf(m) + 1 : g.has[s] ? slots.find(q => q.id === s).fits.indexOf(g.has[s][0]) + 1 : 0, on = +(s === "result" && ready);
    if (s !== "book" && (b.permutation.getState("wl:shows") !== n || b.permutation.getState("wl:ready") !== on)) b.setPermutation(b.permutation.withState("wl:shows", n).withState("wl:ready", on));
  }
  save(g);
  return { m, ready };
}
const sound = (g, id, pitch = 1) => world.getDimension(g.dim).playSound(id, g.at, { pitch });
const back = (g, p, s) => { const [k, n] = g.has[s]; delete g.has[s]; give(p, k, n); };

const used = new Map();
export function tapWall(p, block) {
  // holding the button down counts once
  const last = used.get(p.id) ?? -99; used.set(p.id, system.currentTick);
  if (system.currentTick - last < 6) return;
  const g = wallOf(block), s = SLOT[block.permutation.getState("wl:cell")], held = hand(p);
  if (!s) return say(p, "§eTap a frame with a gun part, or the book for the list");
  if (s === "book") return void openList(g, p).catch(e => console.error("gun wall: " + e));
  if (s === "result") return build(g, p);
  const slot = slots.find(q => q.id === s), k = held && slot.fits.find(q => IDS[q].includes(held.typeId));
  if (!k && (held || !g.has[s])) return say(p, "§e" + G.hint[s]);
  if (!k) { back(g, p, s); sound(g, "block.itemframe.remove_item"); show(g); return; }
  if (g.has[s] && g.has[s][0] !== k) back(g, p, s);
  const there = g.has[s]?.[1] ?? 0, n = Math.min(held.amount, held.maxAmount - there);
  if (n <= 0) return say(p, "§eNo more fits in");
  if (p.getGameMode() !== "Creative") { const e = p.getComponent("minecraft:equippable"); if (held.amount > n) { held.amount -= n; e.setEquipment("Mainhand", held); } else e.setEquipment("Mainhand"); }
  g.has[s] = [k, there + n];
  sound(g, "block.itemframe.add_item");
  const { m, ready } = show(g);
  say(p, `§a${NAMES[k]} x${there + n}` + (!m ? "" : ready ? `§f. ${NAMES[m.item]} is ready` : `§f. ${NAMES[m.item]} still needs ${missing(g, m)}`));
}
function build(g, p) {
  const { m, ready } = result(g);
  if (!m) return say(p, "§ePut gun parts into the frames, or tap the book");
  if (!ready) return say(p, `§e${NAMES[m.item]} still needs ${missing(g, m)}`);
  const good = lucky(p, m.skill === "mechanics" ? "save" : "double"), keeps = good && m.skill === "mechanics";
  if (!keeps) { for (const [s, [, n]] of Object.entries(m.parts)) if ((g.has[s][1] -= n) <= 0) delete g.has[s]; g.want = undefined; }
  give(p, m.item, m.n * (good && !keeps ? 2 : 1));
  say(p, keeps ? "§aYou kept the materials" : `§aBuilt: ${NAMES[m.item]}`);
  gain(p, m.skill, m.xp);
  sound(g, "smithing_table.use");
  show(g);
}
/** Puts the parts for a gun in, as far as the player has them. */
export function fillWall(g, p, m) {
  for (const s of slots) {
    const [k, n] = m.parts[s.id] ?? [];
    if (g.has[s.id] && g.has[s.id][0] !== k) back(g, p, s.id);
    if (!k) continue;
    const there = g.has[s.id]?.[1] ?? 0, more = Math.min(n - there, count(p, k));
    if (more > 0) { take(p, k, more); g.has[s.id] = [k, there + more]; }
  }
  g.want = m.item;
  const { ready } = show(g);
  sound(g, "block.itemframe.add_item");
  say(p, ready ? `§a${NAMES[m.item]} is ready. Tap it to build it` : `§e${NAMES[m.item]} still needs ${missing(g, m)}`);
}
async function openList(g, p) {
  const has = k => count(p, k) + Object.values(g.has).reduce((a, [q, n]) => a + (q === k ? n : 0), 0), form = new ActionFormData().title("Gunsmithing Wall").body("§7Pick something and the parts you have go in.");
  for (const m of makes) form.button(`${Object.values(m.parts).every(([k, n]) => has(k) >= n) ? "§2" : "§8"}${NAMES[m.item]}\n§8${Object.values(m.parts).map(([k, n]) => `${Math.min(has(k), 99)}/${n} ${NAMES[k]}`).join(", ")}`, m.icon);
  let res;
  for (let i = 0; i < 40; i++) { res = await form.show(p); if (res.cancelationReason !== FormCancelationReason.UserBusy) break; await system.waitTicks(5); }
  if (!res.canceled && p.isValid && walls.get(g.key) === g && far(p.location, g.at) < 10) fillWall(g, p, makes[res.selection]);
}
export const gunWalls = () => walls;
export const panelComponent = { onPlayerInteract({ block, player }) { if (player) attempt(() => tapWall(player, block)); } };
export function startWalls() {
  system.run(loadWalls);
  world.beforeEvents.playerInteractWithBlock.subscribe(e => {
    if (e.itemStack?.typeId !== ITEM) return;
    if (e.block.typeId === PANEL) return;
    e.cancel = true;
    if (e.isFirstEvent) { const { player, block, blockFace } = e; system.run(() => attempt(() => putUp(player, block, blockFace))); }
  });
  world.beforeEvents.playerBreakBlock.subscribe(e => {
    if (e.block.typeId !== PANEL) return;
    e.cancel = true;
    const { player, block } = e; system.run(() => attempt(() => { if (block.typeId === PANEL) takeDown(wallOf(block), player); }));
  });
  // without the wall behind it, it comes down
  system.runInterval(() => {
    for (const g of [...walls.values()]) attempt(() => {
      const dim = world.getDimension(g.dim), all = CELLS.map(i => blockAt(g, i));
      if (all.some(b => !b)) return;                                          // not loaded
      if (all.some(b => b.typeId !== PANEL || !backed(dim, b.location, g.front))) takeDown(g);
    });
  }, 20);
}
