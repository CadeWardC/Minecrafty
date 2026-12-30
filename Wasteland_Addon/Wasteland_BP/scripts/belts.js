import { system, world } from "@minecraft/server";
import { POWER } from "./config.js";
import { network } from "./power.js";
import { waits } from "./sort.js";
import { take, wall } from "./util.js";

// Conveyors carry what stands on them, elevators what stands in them. They need no power.
const B = POWER.belt, FACES = ["north", "east", "south", "west"], WAY = { north: [0, -1], south: [0, 1], west: [-1, 0], east: [1, 0] };
const STAY = ["wl:cable", "wl:zip", "wl:rope", "wl:oil_jack", "wl:zip_seat", "minecraft:arrow", "minecraft:xp_orb", "minecraft:armor_stand", "minecraft:painting", "minecraft:leash_knot", "minecraft:fishing_hook", "minecraft:thrown_trident"];
const FACE = "minecraft:cardinal_direction", say = (p, text) => p.onScreenDisplay.setActionBar(text);
const attempt = (f, fallback) => { try { return f(); } catch { return fallback; } };
const key = (dim, x, y, z) => `${dim},${Math.floor(x)},${Math.floor(y)},${Math.floor(z)}`;
const riding = new Map();     // player id -> 1 up, 2 down, 3 out
const ways = new Map();       // belt -> which way it faces, looked up again every second
const still = new Map();      // items that stand on a belt -> where, and when they were last seen
let dims = new Set();

const blockOf = n => attempt(() => world.getDimension(n.dim).getBlock(n.at));
function way(n) { let w = ways.get(n.key); if (!w) { w = WAY[blockOf(n)?.permutation.getState(FACE)]; if (w) ways.set(n.key, w); } return w ?? [0, 0]; }
const free = (e, dx, dz, up) => !wall(e.dimension, { x: e.location.x, y: e.location.y + up, z: e.location.z }, { x: dx, y: 0, z: dz }, 0.6);
const middle = v => Math.floor(v) + 0.5 - v;
const send = (e, x, y, z) => { e.clearVelocity(); e.applyImpulse({ x, y, z }); };

function ride(e, n) {
  const [dx, dz] = way(n), l = e.location, me = e.typeId === "minecraft:player", item = e.typeId === "minecraft:item";
  if (me || !item) {
    if (!e.isOnGround) return;
    // the ground slows them down, so a push has to be repeated. Nobody goes much faster than the belt from it
    const v = e.getVelocity(), now = v.x * dx + v.z * dz;
    if (now < B.speed * 2.2) e.applyImpulse({ x: dx * B.push, y: 0, z: dz * B.push });
  } else if (queued(e, dx, dz)) send(e, dx ? 0 : middle(l.x) * 0.3, 0, dz ? 0 : middle(l.z) * 0.3);
  else send(e, dx * B.speed + (dx ? 0 : middle(l.x) * 0.3), 0, dz * B.speed + (dz ? 0 : middle(l.z) * 0.3));
}
/** Nothing gets on at the end: what comes next waits behind it. True for what has to wait, but not for the first one. */
function queued(e, dx, dz) {
  const l = e.location, end = !free(e, dx, dz, 0.1) && wall(e.dimension, { x: l.x, y: l.y + 0.1, z: l.z }, { x: dx, y: 0, z: dz }, 0.3);
  if (end) { still.set(e.id, { ...l, dim: e.dimension.id, tick: system.currentTick }); waits(e); return false; }
  const x = l.x + dx * 0.35, z = l.z + dz * 0.35;
  for (const [id, s] of still) if (id !== e.id && s.dim === e.dimension.id && Math.abs(s.y - l.y) < 0.4 && Math.hypot(s.x - x, s.z - z) < 0.25) {
    still.set(e.id, { ...l, dim: e.dimension.id, tick: system.currentTick }); waits(e); return true;
  }
  return false;
}
function lift(e, n, nodes) {
  const [dx, dz] = way(n), l = e.location, me = e.typeId === "minecraft:player", item = e.typeId === "minecraft:item", at = n.at, y = l.y - Math.floor(l.y);
  const kin = dy => nodes.get(`${n.dim},${at.x},${at.y + dy},${at.z}`)?.k === "elevator";
  const top = !kin(1), low = !kin(-1); let up = n.mode !== 1;
  const exit = () => free(e, dx, dz, 0.03) && (item || free(e, dx, dz, 1));
  if (me) {
    const look = e.getRotation().x;
    if (look >= B.look) up = false; else if (look <= -B.look) up = true;
    if (e.isSneaking) up = false;
    const out = up && top && exit(), want = !up ? 2 : top && (y >= 0.6 || out && y >= 0.05) ? 3 : 1, was = riding.get(e.id);
    if (was?.want !== want || system.currentTick % 40 === 0) {
      if (was?.want !== want) { e.removeEffect("levitation"); e.removeEffect("slow_falling"); }
      if (want === 1) e.addEffect("levitation", 100, { amplifier: Math.round(B.lift / 0.045) - 1, showParticles: false });
      if (want === 2) e.addEffect("slow_falling", 100, { amplifier: 0, showParticles: false });
    }
    riding.set(e.id, { want, tick: system.currentTick });
    const v = e.getVelocity();
    if (want === 3 && out) return e.applyImpulse({ x: dx ? dx * B.speed - v.x : 0, y: 0, z: dz ? dz * B.speed - v.z : 0 });
    // a gentle pull to the middle, weak enough to walk out on any floor
    return void (Math.hypot(middle(l.x), middle(l.z)) > 0.12 && e.applyImpulse({ x: middle(l.x) * 0.04, y: 0, z: middle(l.z) * 0.04 }));
  }
  let x = middle(l.x) * 0.3, z = middle(l.z) * 0.3, rise = up ? !top || y < 0.56 ? B.lift + 0.04 : 0.04 : low ? 0 : -B.lift;
  if ((up ? top && y >= 0.2 : low) && exit()) { if (dx) x = dx * B.speed; if (dz) z = dz * B.speed; }
  send(e, x, rise, z);
}
function step() {
  const { nodes } = network();
  if (system.currentTick % 20 === 0) { ways.clear(); dims = new Set(); for (const n of nodes.values()) if (n.k === "conveyor" || n.k === "elevator") dims.add(n.dim); }
  for (const id of dims) {
    const dim = world.getDimension(id);
    for (const e of dim.getEntities({ excludeTypes: STAY, excludeFamilies: ["wl_car"] })) attempt(() => {
      const l = e.location, n = nodes.get(key(id, l.x, l.y + 0.01, l.z));
      if (n?.k === "conveyor") { if (l.y - n.at.y > 0.3) ride(e, n); } else if (n?.k === "elevator") lift(e, n, nodes);
    });
  }
  for (const [id, s] of still) if (system.currentTick - s.tick > 1) still.delete(id);
  for (const [id, r] of riding) if (r.tick !== system.currentTick) {
    riding.delete(id);
    const p = world.getAllPlayers().find(q => q.id === id);
    if (p) attempt(() => { p.removeEffect("levitation"); p.removeEffect("slow_falling"); });
  }
}

const turned = (b, face) => b.setPermutation(b.permutation.withState(FACE, face));
const click = b => b.dimension.playSound("random.lever_click", b.center(), { pitch: 1.2 });
/** Somebody taps a belt. True if that was all. */
export function tapBelt(p, n, block, held, { machineAt, keep, show }) {
  if (n.k !== "conveyor" && n.k !== "elevator") return false;
  if (held === "wl:cable") { say(p, "§eIt needs no power"); return true; }
  if (held === "wl:repair_kit") return false;
  const [dx, dz] = way(n);
  if (held === block.typeId) {
    // the next piece of a conveyor goes on at its end, the next one of an elevator on top
    let b = block;
    for (let i = 0; i < 64 && b?.typeId === block.typeId; i++) b = n.k === "elevator" ? b.above() : b.offset({ x: dx, y: 0, z: dz });
    if (!b?.isAir) { say(p, n.k === "elevator" ? "§eNo room up there" : "§eSomething is in the way"); return true; }
    if (p.getGameMode() !== "Creative") take(p, n.k, 1);
    b.setPermutation(block.permutation.withState("wl:hurt", 0));
    b.dimension.playSound("dig.wood", b.center());
    const m = machineAt(b); if (m) { m.mode = n.mode; keep(m); }
    return true;
  }
  click(block); ways.clear();
  if (n.k === "conveyor") { turned(block, FACES[(FACES.indexOf(block.permutation.getState(FACE)) + 1) % 4]); say(p, "§aTurned the belt"); return true; }
  // all of a shaft goes the same way
  const to = n.mode === 1 ? 0 : 1;
  for (const dir of [1, -1]) for (let b = block; b?.typeId === "wl:elevator"; b = dir > 0 ? b.above() : b.below()) { const m = machineAt(b); m.mode = to; m.on = !!to; keep(m); show(m, b); }
  say(p, to ? "§aThe elevator goes down" : "§aThe elevator goes up");
  return true;
}
export function startBelts() { system.runInterval(() => attempt(step), 1); }
