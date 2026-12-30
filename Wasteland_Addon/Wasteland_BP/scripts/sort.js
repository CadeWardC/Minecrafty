import { ItemStack, system, world } from "@minecraft/server";
import { GUNS, POWER } from "./config.js";
import { load } from "./defense.js";
import { network } from "./power.js";

// A sorter never holds anything: it moves an item only once there is a way out for it, through as many sorters as it takes.
// n.sort = { f: [[item, side], ...], rest: side or -1 }. Sides that nothing goes out of are ways in, and so is the top.
const SIDES = POWER.sides, OUT = POWER.out, MOST = POWER.sorts, BIG = SIDES.map(s => s[0].toUpperCase() + s.slice(1));
const attempt = (f, fallback) => { try { return f(); } catch { return fallback; } };
const say = (p, text) => { quiet.set(p.id, system.currentTick + 50); p.onScreenDisplay.setActionBar(text); };
const quiet = new Map();       // player id -> until when the line above the hotbar belongs to a tap
export const isSorter = n => n.k in MOST;
const sorts = n => (n.sort ??= { f: [], rest: -1 });
/** Guns have an item for every look. They all count as the same. */
export const sameAs = id => GUNS[id]?.base ? "wl:" + GUNS[id].base : id;
const state = (n, s) => sorts(n).rest === s ? 2 : sorts(n).f.some(q => q[1] === s) ? 1 : 0;
const name = id => attempt(() => ({ translate: new ItemStack(id).localizationKey }), { text: id });
const uses = n => POWER.machines[n.k].use;

/** Turns its sides the way they are. */
function look(n, block) {
  let b = block.permutation;
  for (let s = 0; s < 4; s++) b = b.withState("wl:s" + s, state(n, s));
  if (b !== block.permutation) block.setPermutation(b);
}
/** Which side somebody means: the one they click, or the edge of the top that is closest. */
export function sideOf(p, block, hit) {
  const side = SIDES.indexOf(hit?.face?.toLowerCase());
  if (side >= 0) return side;
  let x, z;
  if (hit?.faceLocation) ({ x, z } = hit.faceLocation), x -= 0.5, z -= 0.5;
  else { const c = block.center(); x = p.location.x - c.x; z = p.location.z - c.z; }
  return Math.abs(x) > Math.abs(z) ? (x > 0 ? 3 : 1) : z > 0 ? 0 : 2;
}
/** Somebody taps a sorter or an unloader. */
export function tapSorter(p, n, block, held, hit, keep) {
  block.dimension.playSound("random.lever_click", block.center(), { pitch: 1.2 });
  if (n.k === "unloader") {
    const F = "minecraft:cardinal_direction", at = SIDES.indexOf(block.permutation.getState(F));
    block.setPermutation(block.permutation.withState(F, SIDES[(at + 1) % 4]));
    return say(p, n.on ? "§aTurned it. Things come out of the yellow side" : `§eTurned it. It needs power: ${uses(n)} W`);
  }
  const q = sorts(n), s = sideOf(p, block, hit), most = MOST[n.k]; let text;
  if (!held) {
    // an empty hand: a side that is open shuts and forgets its items, a shut one is where all the rest goes
    if (state(n, s)) { q.f = q.f.filter(e => e[1] !== s); if (q.rest === s) q.rest = -1; text = `§e${BIG[s]}: shut`; }
    else { q.rest = s; text = `§b${BIG[s]}: everything else goes out here`; }
  } else {
    // an item: it goes out there from now on. One that was sorted already is taken off
    const id = sameAs(held), i = q.f.findIndex(e => e[0] === id);
    if (i >= 0) { text = `§e${BIG[q.f[i][1]]}: taken off`; q.f.splice(i, 1); }
    else if (q.f.length >= most) text = `§cFull: it tells ${most} items apart${most < 9 ? ". An Advanced Sorter takes 9" : ""}`;
    else { q.f.push([id, s]); text = `§a${BIG[s]}: it goes out here`; }
  }
  keep(n); look(n, block);
  say(p, `${text}   §7Items §f${q.f.length} §7of §f${most}${n.on ? "" : `   §cNo power, needs ${uses(n)} W`}`);
}
/** Placed by hand, an unloader turns its back on the chest next to it. */
export function placedFeed(block) {
  const F = "minecraft:cardinal_direction", s = SIDES.indexOf(block.permutation.getState(F)), chest = i => !!boxAt(block.offset({ x: OUT[i][0], y: 0, z: OUT[i][1] }));
  if (chest((s + 2) % 4)) return;
  const at = [0, 1, 2, 3].find(chest);
  if (at !== undefined) block.setPermutation(block.permutation.withState(F, SIDES[(at + 2) % 4]));
}

// ---- where something can go ----
/** What holds things in this block: a chest, or a turret, which only takes its ammo. put gives back how many did not fit. */
function boxAt(block, dim) {
  const c = attempt(() => block?.getComponent("minecraft:inventory")?.container);
  if (c) return { c, put(stack) { return /shulker_box$/.test(block.typeId) && /shulker_box$/.test(stack.typeId) ? stack.amount : c.addItem(stack)?.amount ?? 0; } };
  const t = dim && attempt(() => dim.getEntities({ families: ["wl_turret"], location: { x: block.x + 0.5, y: block.y, z: block.z + 0.5 }, maxDistance: 0.8 })[0]);
  if (t) return { turret: t, put: stack => stack.typeId === "wl:ammo_pistol" ? load(t, stack.amount) : stack.amount };
}
const BELT = ["wl:conveyor", "wl:elevator"];
/** Sends a stack out of that side of a machine. Gives back how many stay behind. */
function send(n, s, stack, mover, via) {
  const dim = world.getDimension(n.dim), [dx, dz] = OUT[s], at = { x: n.at.x + dx, y: n.at.y, z: n.at.z + dz }, block = dim.getBlock(at), all = stack.amount;
  if (!block) return all;
  const next = network().nodes.get(`${n.dim},${at.x},${at.y},${at.z}`);
  if (next && isSorter(next) && block.typeId === "wl:" + next.k) {
    // into the next sorter: not where that one lets things out, and never round in circles
    if (!next.on || via.has(next) || state(next, (s + 2) % 4)) return all;
    return route(next, stack, mover, via);
  }
  const box = boxAt(block, dim);
  if (box) return box.put(stack.clone());
  const to = { x: n.at.x + 0.5 + dx * 0.75, y: at.y + 0.55, z: n.at.z + 0.5 + dz * 0.75 }, belt = BELT.includes(block.typeId);
  if (!belt && !block.isAir && !block.isLiquid) return all;
  if (belt && dim.getEntities({ type: "minecraft:item", location: to, maxDistance: 0.4 }).some(e => e.id !== mover?.id)) return all;
  const e = dim.spawnItem(stack, to);
  e.clearVelocity(); e.applyImpulse({ x: dx * 0.12, y: 0.02, z: dz * 0.12 });
  return 0;
}
function route(n, stack, mover, via = new Set()) {
  via.add(n);
  const q = sorts(n), id = sameAs(stack.typeId), s = q.f.find(e => e[0] === id)?.[1] ?? q.rest;
  return s < 0 ? stack.amount : send(n, s, stack, mover, via);
}

// ---- five times a second: the first item at every shut side and on top ----
function sort(n) {
  const dim = world.getDimension(n.dim), c = { x: n.at.x + 0.5, y: n.at.y + 0.5, z: n.at.z + 0.5 };
  if (!attempt(() => dim.getBlock(c))) return;
  const near = dim.getEntities({ type: "minecraft:item", location: c, maxDistance: 1.6 }).map(e => ({ e, x: e.location.x - c.x, y: e.location.y - c.y, z: e.location.z - c.z })), first = new Map();
  n.full = false;
  for (const q of near) {
    let s;
    if (q.y >= 0.4 && q.y < 0.9 && Math.abs(q.x) < 0.6 && Math.abs(q.z) < 0.6) s = 4;
    else if (q.y > -0.6 && q.y < 0.5) s = OUT.findIndex(([dx, dz]) => { const far = q.x * dx + q.z * dz, off = Math.abs(q.x * dz) + Math.abs(q.z * dx); return far > 0.4 && far < 0.95 && off < 0.6; });
    if (s === undefined || s < 0 || s < 4 && state(n, s)) continue;
    q.d = Math.hypot(q.x, q.y, q.z);
    if (!(first.get(s)?.d <= q.d)) first.set(s, q);
  }
  for (const { e } of first.values()) attempt(() => {
    const stack = e.getComponent("minecraft:item").itemStack, all = stack.amount, left = route(n, stack, e);
    if (left === all) { n.full = true; return waits(e); }
    const at = e.location; e.remove();
    if (left) { stack.amount = left; const r = dim.spawnItem(stack, at); r.clearVelocity(); n.full = true; }
  });
}
// ---- once a second: the first stack out of a chest behind, below, above or beside it ----
function unload(n) {
  const dim = world.getDimension(n.dim), block = attempt(() => dim.getBlock(n.at));
  if (block?.typeId !== "wl:unloader") return;
  const s = SIDES.indexOf(block.permutation.getState("minecraft:cardinal_direction")), flat = i => [OUT[i][0], 0, OUT[i][1]];
  n.full = false;
  for (const [x, y, z] of [flat((s + 2) % 4), [0, -1, 0], [0, 1, 0], flat((s + 1) % 4), flat((s + 3) % 4)]) {
    const c = boxAt(block.offset({ x, y, z }))?.c;
    if (!c || c.emptySlotsCount === c.size) continue;
    let i = 0; while (!c.getItem(i)) i++;
    const stack = c.getItem(i), all = stack.amount, left = send(n, s, stack, undefined, new Set());
    if (left === all) { n.full = true; continue; }
    if (left) { stack.amount = left; c.setItem(i, stack); n.full = true; } else c.setItem(i);
    return;
  }
}

// What waits does not rot away: the game takes an item away after five minutes, so before that it is swapped for a new one
const since = new Map();       // item -> when it began to wait, when it was last seen waiting
export function waits(e) {
  const now = system.currentTick, w = since.get(e.id) ?? { from: now };
  w.seen = now; since.set(e.id, w);
  if (now - w.from < 4000) return;
  since.delete(e.id);
  const stack = e.getComponent("minecraft:item").itemStack, at = e.location, dim = e.dimension;
  e.remove(); dim.spawnItem(stack, at).clearVelocity();
}

/** Looking at a sorter tells what goes out of that side. */
function tell() {
  for (const p of world.getAllPlayers()) attempt(() => {
    if ((quiet.get(p.id) ?? 0) > system.currentTick) return;
    const hit = p.getBlockFromViewDirection({ maxDistance: 5 }), b = hit?.block;
    if (!b?.typeId.startsWith("wl:")) return;
    const n = network().nodes.get(`${b.dimension.id},${b.x},${b.y},${b.z}`);
    if (!n || !isSorter(n) && n.k !== "unloader") return;
    const parts = [];
    if (isSorter(n)) {
      const s = sideOf(p, b, hit), q = sorts(n), mine = q.f.filter(e => e[1] === s);
      parts.push({ text: `§7${BIG[s]}: ` });
      mine.forEach(([id], i) => parts.push({ text: i ? "§7, §f" : "§f" }, name(id)));
      parts.push({ text: q.rest === s ? `${mine.length ? "§7, " : ""}§beverything else` : mine.length ? "" : "§7a way in" }, { text: `   §7Items §f${q.f.length} §7of §f${MOST[n.k]}` });
    } else parts.push({ text: "§7Chest Unloader" });
    parts.push({ text: !n.on ? `   §cNo power, needs ${uses(n)} W` : n.full ? "   §cJammed: something has nowhere to go" : "" });
    p.onScreenDisplay.setActionBar({ rawtext: parts });
  });
}

export function startSorters() {
  system.runInterval(() => {
    const tick = system.currentTick, slow = tick % 20 < 4; let any = false;
    for (const n of [...network().nodes.values()]) {
      const s = isSorter(n);
      if (!s && n.k !== "unloader") continue;
      any = true;
      if (!n.on || !n.here) continue;
      attempt(() => s ? sort(n) : slow && unload(n));
      // smoke on top: something in front of it has nowhere to go
      if (slow && n.full) attempt(() => world.getDimension(n.dim).spawnParticle("minecraft:basic_smoke_particle", { x: n.at.x + 0.5, y: n.at.y + 1.25, z: n.at.z + 0.5 }));
    }
    if (any && tick % 8 < 4) tell();
    if (slow) for (const [id, w] of since) if (tick - w.seen > 40) since.delete(id);
  }, 4);
  world.afterEvents.playerLeave.subscribe(({ playerId }) => quiet.delete(playerId));
}
