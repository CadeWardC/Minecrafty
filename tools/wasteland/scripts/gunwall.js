import { BlockPermutation, ItemStack, system, world } from "@minecraft/server";
import { ActionFormData, FormCancelationReason } from "@minecraft/server-ui";
import { GUNWALL as G, IDS, NAMES, UI } from "./config.js";
import { gain, lucky } from "./skills.js";
import { count, give, take, wall as ray } from "./util.js";

// Guns are put together on a wall: every part has a frame of its own there. Which parts and which guns is the same as on the old bench.
// the Gunsmithing Bench of earlier versions goes on a wall as well
const PANEL = "wl:gun_panel", HANGS = new Set(["wl:gun_wall", "wl:gun_bench"]), OUT = { north: [0, -1], south: [0, 1], west: [-1, 0], east: [1, 0] }, KEEP = "wl:gw2:", FIRST = "wl:gw:", BIT = "wl:gun_bit";
const attempt = (f, fallback) => { try { return f(); } catch { return fallback; } };
const say = (p, text) => p.onScreenDisplay.setActionBar(text), hand = p => p.getComponent("minecraft:equippable")?.getEquipment("Mainhand");
const slots = UI.gun_bench.slots, makes = UI.gun_bench.makes, SLOT = Object.fromEntries(Object.entries(G.cells).map(([s, [c, r]]) => [r * G.cols + c, s]));
const walls = new Map();                // "dimension,x,y,z" of the second cell in the top row -> { key, dim, at, front, has: { slot: [item, how many] }, want, busy }
const parse = key => { const [dim, x, y, z] = key.split(","); return { dim, at: { x: +x, y: +y, z: +z } }; };
const save = g => world.setDynamicProperty(KEEP + g.key, JSON.stringify([g.front, g.has, g.want]));
export function loadWalls() { for (const id of world.getDynamicPropertyIds()) if (id.startsWith(KEEP)) attempt(() => { const key = id.slice(KEEP.length), [front, has, want] = JSON.parse(world.getDynamicProperty(id)); walls.set(key, { key, ...parse(key), front, has, want }); }); older(); }
/** The first ones were five wide and three high: they come down, with everything that was on them. */
function older() {
  for (const id of world.getDynamicPropertyIds()) if (id.startsWith(FIRST)) attempt(() => {
    const { dim: name, at } = parse(id.slice(FIRST.length)), [front, has] = JSON.parse(world.getDynamicProperty(id)), dim = world.getDimension(name), [x, z] = OUT[front], all = [];
    for (let c = -2; c < 3; c++) for (let y = -1; y < 2; y++) all.push(dim.getBlock({ x: at.x + z * c, y: at.y + y, z: at.z - x * c }));
    if (all.some(b => !b)) return;                                         // not loaded
    world.setDynamicProperty(id, undefined);
    for (const b of all) if (b.typeId === PANEL) b.setType("minecraft:air");
    for (const [k, n] of [...Object.values(has), ["gun_wall", 1]]) lay(dim, { x: at.x + 0.5 + x * 0.2, y: at.y + 0.5, z: at.z + 0.5 + z * 0.2 }, k, n);
  });
}
function lay(dim, at, k, n) { const id = IDS[k][0], most = new ItemStack(id).maxAmount; for (; n > 0; n -= most) dim.spawnItem(new ItemStack(id, Math.min(n, most)), at); }

/** Where cell i is. Columns count from the reader's left, who looks the other way than the board does. */
function place(at, front, i) { const [x, z] = OUT[front], c = i % G.cols - 1, r = Math.floor(i / G.cols); return { x: at.x + z * c, y: at.y - r, z: at.z - x * c }; }
/** A point in front of it: how far right and up of its middle, and how far out of the wall. */
function point(g, right, up, out) { const [x, z] = OUT[g.front], c = right + 0.5, o = out - 0.44; return { x: g.at.x + 0.5 + z * c + x * o, y: g.at.y + up, z: g.at.z + 0.5 - x * c + z * o }; }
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
  const tries = CELLS.map(i => { const q = place(at, front, i); return { x: 2 * at.x - q.x, y: 2 * at.y - q.y, z: 2 * at.z - q.z }; }).sort((a, b) => far(a, at) - far(b, at)).filter(c => CELLS.every(i => { const q = place(c, front, i); return attempt(() => dim.getBlock(q).isAir, false) && backed(dim, q, front); }));
  if (!tries.length) return say(p, "§e" + G.room);
  const it = hand(p);
  if (!HANGS.has(it?.typeId)) return;
  if (p.getGameMode() !== "Creative") { const e = p.getComponent("minecraft:equippable"); if (it.amount > 1) { it.amount--; e.setEquipment("Mainhand", it); } else e.setEquipment("Mainhand"); }
  for (const i of CELLS) dim.getBlock(place(tries[0], front, i)).setPermutation(BlockPermutation.resolve(PANEL, { "wl:cell": i, "wl:front": front }));
  const g = wallOf(dim.getBlock(tries[0])); g.has = {}; g.want = undefined; save(g);
  dim.playSound("random.anvil_land", at, { volume: 0.5, pitch: 1.4 });
  say(p, "§ePut gun parts into the frames. The last frame has the list");
}
const far = (a, b) => Math.hypot(a.x - b.x, a.y - b.y, a.z - b.z);

/** It is gone, all of it. Parts and panel go to whoever took it down, or on the ground. */
function takeDown(g, p) {
  if (!walls.delete(g.key)) return;
  world.setDynamicProperty(KEEP + g.key, undefined);
  g.busy?.end();
  const dim = world.getDimension(g.dim), [x, z] = OUT[g.front], at = { x: g.at.x + 0.5 + x * 0.2, y: g.at.y + 0.5, z: g.at.z + 0.5 + z * 0.2 };
  for (const i of CELLS) { const b = blockAt(g, i); if (b?.typeId === PANEL) b.setType("minecraft:air"); }
  const out = (k, n) => { if (p) return give(p, k, n); lay(dim, at, k, n); };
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
    if (b.permutation.getState("wl:cell") !== i) continue;
    const n = s === "result" ? makes.indexOf(m) + 1 : g.has[s] ? slots.find(q => q.id === s).fits.indexOf(g.has[s][0]) + 1 : 0, on = +(s === "result" && ready);
    if (b.permutation.getState("wl:shows") !== n || b.permutation.getState("wl:ready") !== on) b.setPermutation(b.permutation.withState("wl:shows", n).withState("wl:ready", on));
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
  if (!SLOT[block.permutation.getState("wl:cell")]) return void block.setType("minecraft:air");        // from the first kind of wall
  const g = wallOf(block), s = SLOT[block.permutation.getState("wl:cell")], held = hand(p);
  if (g.busy) return say(p, "§e" + G.busy);
  if (s === "result") return !p.isSneaking && result(g).ready ? build(g, p) : void openList(g, p).catch(e => console.error("gun wall: " + e));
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
  if (ready && (g.want === m.item || G.sure.includes(m.item))) return build(g, p);       // nothing else could still come out of these parts, or it was picked in the list
  say(p, `§a${NAMES[k]} x${there + n}` + (!m ? "" : ready ? `§f. ${NAMES[m.item]} is ready, tap it to build it` : `§f. ${NAMES[m.item]} still needs ${missing(g, m)}`));
}
/** Two gloved hands put it together: the right one takes one part after the other out of its frame and pushes it on, the left one holds the gun. Nothing is used up before it is done, so nothing can get lost on the way. */
function build(g, p) {
  const { m, ready } = result(g);
  if (!ready || g.busy) return;
  const T = G.times[m.item], L = G.leg, dim = world.getDimension(g.dim), [ox, oz] = OUT[g.front], yaw = Math.atan2(-ox, oz) * 180 / Math.PI, parts = G.order.filter(s => m.parts[s]), bits = new Map(), moves = new Map();
  const spawn = (id, k, at) => { const e = dim.spawnEntity(BIT, at, { initialRotation: yaw }); e.setProperty("wl:bit", G.bits[k]); e.setRotation({ x: 0, y: yaw }); bits.set(id, e); return e; };
  const fly = (id, to) => { const e = bits.get(id); if (e?.isValid) moves.set(id, { e, from: { ...e.location }, to, t: 0 }); }, drop = id => { const e = bits.get(id); bits.delete(id); moves.delete(id); if (e?.isValid) e.remove(); };
  const act = (id, n) => { const e = bits.get(id); if (e?.isValid) e.setProperty("wl:move", n); };
  const cellOf = s => +Object.entries(SLOT).find(([, q]) => q === s)[0];
  const hide = s => { const b = blockAt(g, cellOf(s)); if (b?.typeId === PANEL) b.setPermutation(b.permutation.withState("wl:shows", 0).withState("wl:ready", 0)); };
  const pose = on => attempt(() => p.playAnimation(on ? "animation.wl.arms.build" : "animation.wl.arms.still", { controller: "wl.arms", blendOutTime: 0.15, ...(on ? { stopExpression: `query.anim_time >= ${(T.go / 20).toFixed(2)}` } : {}) }));
  // right, up and out of the middle of the gun
  const spot = (q, d = [0, 0, 0]) => point(g, q[0] + d[0], q[1] + d[1], G.out + (q[2] ?? 0) + d[2]), hand = (h, q, d) => fly("arm_" + h, spot(q, d));
  let t = 0, over = false;
  const run = system.runInterval(() => {
    if (over) return;                      // stopped in this very tick, by somebody whose turn came first
    try { tick(); } catch (e) { console.error("gun wall: " + e); end(); attempt(() => show(g)); }
  }, 1);
  const end = () => { over = true; system.clearRun(run); for (const id of [...bits.keys()]) attempt(() => drop(id)); g.busy = undefined; attempt(() => pose(false)); };
  g.busy = { end, bits }; g.want = m.item; pose(true); say(p, `§eBuilding: ${NAMES[m.item]}`); hide("result");
  function tick() {
    if (!p.isValid || p.dimension.id !== dim.id || far(p.location, g.at) > 12) { end(); show(g); return; }
    t++;
    if (t === 1) for (const h of ["r", "l"]) spawn("arm_" + h, "arm_" + h, spot(G.come[h]));
    if (t === 2) { hand("l", G.hold, [-0.15, -0.25, 0.1]); hand("r", G.rest, [0.15, -0.2, 0.1]); }
    parts.forEach((s, j) => {
      const i = cellOf(s), a = T.parts[j], frame = [i % G.cols - (G.cols - 1) / 2, (G.rows - 1) / 2 - Math.floor(i / G.cols), 0.12 - G.out];
      if (t === a) hand("r", frame, G.grip);
      if (t === a + L) { spawn(s, m.parts[s][0], spot(frame)); hide(s); sound(g, "block.itemframe.remove_item", 1.2); }
      if (t === a + L + 1) { fly(s, spot(G.near[s], [0, 0, 0.02 * j])); hand("r", G.near[s], G.grip); if (G.turn[s]) act(s, 1); }
      if (t === a + 2 * L + 1) { fly(s, spot(G.spot[s], [0, 0, 0.012 * j])); hand("r", G.spot[s], G.grip); act("arm_r", 1); if (!j) hand("l", G.hold); }
      if (t === a + G.each) { act("arm_r", 0); sound(g, "armor.equip_iron", 1 + 0.08 * j); sound(g, "close.iron_trapdoor", 1.5 + 0.06 * j); attempt(() => dim.spawnParticle("minecraft:basic_crit_particle", spot(G.spot[s], [0, 0, 0.05]))); }
    });
    if (t === T.on) hand("r", G.rest);
    if (t === T.gun) { for (const s of parts) drop(s); spawn("gun", m.item, spot([0, 0])); sound(g, "armor.equip_iron", 0.8); }
    if (t === T.back) { hand("r", G.rack); sound(g, "open.iron_trapdoor", 1.7); }
    if (t === T.shut) { hand("r", G.rest); sound(g, "close.iron_trapdoor", 1.9); sound(g, "smithing_table.use", 1.2); }
    if (t === T.look) { const up = [0, 0.16, 0.1]; fly("gun", spot(up)); hand("l", G.hold, up); hand("r", G.rest, up); act("gun", 1); sound(g, "note.chime", 1.5); attempt(() => dim.spawnParticle("minecraft:totem_particle", spot(up))); }
    if (t === T.go) { const h = p.getHeadLocation(), v = p.getViewDirection(); act("gun", 2); fly("gun", { x: h.x + v.x * 0.4, y: h.y - 0.35, z: h.z + v.z * 0.4 }); for (const q of ["r", "l"]) { act("arm_" + q, 2); hand(q, G.come[q]); } }
    for (const [id, q] of [...moves]) {
      if (!q.e.isValid) { moves.delete(id); continue; }
      const a = ++q.t / L, f = a * a * (3 - 2 * a); q.e.teleport({ x: q.from.x + (q.to.x - q.from.x) * f, y: q.from.y + (q.to.y - q.from.y) * f, z: q.from.z + (q.to.z - q.from.z) * f }, { rotation: { x: 0, y: yaw } });
      if (q.t >= L) moves.delete(id);
    }
    if (t >= T.done) { end(); if (result(g).ready && result(g).m === m) finish(g, p, m); else show(g); }
  }
}
function finish(g, p, m) {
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
  if (ready) return build(g, p);
  say(p, ready ? `§a${NAMES[m.item]} is ready. Tap it to build it` : `§e${NAMES[m.item]} still needs ${missing(g, m)}`);
}
async function openList(g, p) {
  const has = k => count(p, k) + Object.values(g.has).reduce((a, [q, n]) => a + (q === k ? n : 0), 0), form = new ActionFormData().title("Gunsmithing Wall").body("§7Pick something and the parts you have go in.");
  for (const m of makes) form.button(`${Object.values(m.parts).every(([k, n]) => has(k) >= n) ? "§2" : "§8"}${NAMES[m.item]}\n§8${Object.values(m.parts).map(([k, n]) => `${Math.min(has(k), 99)}/${n} ${NAMES[k]}`).join(", ")}`, m.icon);
  let res;
  for (let i = 0; i < 40; i++) { res = await form.show(p); if (res.cancelationReason !== FormCancelationReason.UserBusy) break; await system.waitTicks(5); }
  if (!res.canceled && p.isValid && walls.get(g.key) === g && !g.busy && far(p.location, g.at) < 10) fillWall(g, p, makes[res.selection]);
}
export const gunWalls = () => walls;
export const panelComponent = { onPlayerInteract({ block, player }) { if (player) attempt(() => tapWall(player, block)); } };
export function startWalls() {
  system.run(loadWalls);
  world.beforeEvents.playerInteractWithBlock.subscribe(e => {
    if (!HANGS.has(e.itemStack?.typeId)) return;
    if (e.block.typeId === PANEL) return;
    e.cancel = true;
    if (e.isFirstEvent) { const { player, block, blockFace } = e; system.run(() => attempt(() => putUp(player, block, blockFace))); }
  });
  world.beforeEvents.playerBreakBlock.subscribe(e => {
    if (e.block.typeId !== PANEL) return;
    e.cancel = true;
    const { player, block } = e; system.run(() => attempt(() => { if (block.typeId !== PANEL) return; if (!SLOT[block.permutation.getState("wl:cell")]) return void block.setType("minecraft:air"); const g = wallOf(block); if (g.busy) return say(player, "§e" + G.busy); takeDown(g, player); }));
  });
  // without the wall behind it, it comes down
  system.runInterval(() => {
    older();
    for (const g of [...walls.values()]) attempt(() => {
      const dim = world.getDimension(g.dim), all = CELLS.map(i => blockAt(g, i));
      if (all.some(b => !b)) return;                                          // not loaded
      if (all.some(b => b.typeId !== PANEL || !backed(dim, b.location, g.front))) takeDown(g);
    });
  }, 20);
}
