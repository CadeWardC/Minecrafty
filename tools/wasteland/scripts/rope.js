import { system, world } from "@minecraft/server";
import { RULES } from "./config.js";
import { fair } from "./roster.js";
import { safe } from "./havens.js";

// The Roper's rope, and how everything undead swims.
const ropes = new Map(), wet = new Map();          // player id -> the rope around them; entity id -> who it swims after
const attempt = (f, fallback) => { try { return f(); } catch { return fallback; } };
const alive = e => !!e?.isValid && attempt(() => e.getComponent("minecraft:health").currentValue > 0, false);
const tell = (p, text) => attempt(() => p.onScreenDisplay.setActionBar(text));
let passable = () => true, sees = () => true;
export const roped = p => ropes.get(p.id);

// ---- the throw: half a second to get behind something ----
export function roper(e, p, m, d, sight, speed) {
  const R = RULES.rope, can = () => alive(e) && alive(p) && !ropes.has(p.id) && !attempt(() => p.getComponent("minecraft:riding")) && sight(e, p);
  if (m.wait > 0 || m.roping || d < R.low || d > R.high || !can()) return;
  m.wait = R.wait;
  e.dimension.playSound("random.bow", e.location, { volume: 1.5, pitch: 0.5 });
  attempt(() => e.dimension.spawnParticle("minecraft:critical_hit_emitter", e.getHeadLocation()));
  system.runTimeout(() => attempt(() => {
    const a = e.location, b = p.location, far = Math.hypot(b.x - a.x, b.y - a.y, b.z - a.z);
    if (!can() || far > R.high + 1) return;
    const line = e.dimension.spawnEntity("wl:rope", { x: a.x, y: a.y + 1.2, z: a.z });
    m.roping = true;
    ropes.set(p.id, { e, p, m, line, speed, len: far, left: R.hold, lost: 0 });
    e.getComponent("minecraft:movement").setCurrentValue(0);
    e.dimension.playSound("leashknot.place", b, { volume: 1.5, pitch: 0.8 });
    tell(p, "§cRoped! Shoot the Roper, or get behind something");
  }), R.windup);
}

function cut(id, r) {
  ropes.delete(id);
  r.m.roping = false;
  attempt(() => r.line.remove());
  if (alive(r.e)) attempt(() => r.e.getComponent("minecraft:movement").setCurrentValue(r.speed()));
  if (r.p.isValid) { tell(r.p, "§aThe rope is off"); attempt(() => r.p.dimension.playSound("leashknot.break", r.p.location)); }
}

function reel(id, r) {
  const R = RULES.rope, { e, p } = r;
  if (--r.left <= 0 || !alive(e) || !alive(p) || !r.line.isValid || e.dimension.id !== p.dimension.id || !fair(p) || safe(p.dimension, p.location) || e.getEffect("slowness") || p.getComponent("minecraft:riding")) return cut(id, r);
  const a = e.location, b = p.location, dx = b.x - a.x, dy = b.y - a.y, dz = b.z - a.z, flat = Math.hypot(dx, dz), far = Math.hypot(flat, dy);
  if (far < R.near || far > R.far) return cut(id, r);
  if (r.left % 5 === 0) { r.lost = sees(e, p) ? 0 : r.lost + 5; if (r.lost >= R.lost) return cut(id, r); }
  r.len = Math.max(R.near, r.len - R.reel);
  // whoever stands further away than the rope is long gets pulled. Shooting and walking about still work
  if (far > r.len && flat > 0.3) {
    const by = far > r.len + 1.5 ? R.hard : R.pull, v = p.getVelocity(), nx = -dx / flat, nz = -dz / flat, now = v.x * nx + v.z * nz, deep = p.isInWater;
    const add = Math.max(0, Math.min(by, by - now));                      // no faster than the rope goes
    p.applyImpulse({ x: nx * add, y: deep ? -dy / far * by * 0.5 : Math.abs(v.y) < 0.1 && step(p, nx, nz) ? 0.5 : 0, z: nz * add });
  }
  if (r.left % 20 === 0) p.playSound("leashknot.place", { volume: 0.4, pitch: 0.5 });
  const rise = dy - 0.3;
  r.line.teleport({ x: a.x + dx / 2, y: a.y + 1.2 + rise / 2, z: a.z + dz / 2 }, { rotation: { x: 0, y: Math.atan2(-dx, dz) * 180 / Math.PI } });
  r.line.setProperty("wl:far", Math.min(34, flat));
  r.line.setProperty("wl:rise", Math.max(-34, Math.min(34, rise)));
  r.line.setProperty("wl:sag", Math.min(1, Math.max(0, r.len - far) * 0.3));
}
/** One block in the way, with room above it. */
function step(p, nx, nz) {
  const at = y => { const b = attempt(() => p.dimension.getBlock({ x: p.location.x + nx * 0.6, y: p.location.y + y, z: p.location.z + nz * 0.6 })); return !b || passable(b); };
  return !at(0.1) && at(1.1) && at(2.1);
}

// ---- swimming: straight at the player, up or down. Only where the water is deep enough to swim in ----
export function swimmer(e, target) { if (e.isInWater && !e.hasTag("wl.tread")) wet.set(e.id, { e, target, until: system.currentTick + 15 }); }
// water takes a sixth of every push
const SPEED = { "wl:runner": "fast", "wl:tank": "slow", "wl:riot": "slow" };
function swim(q) {
  const { e, target: p } = q, a = e.location, b = p.location, dim = e.dimension;
  if (!e.isInWater || p.dimension.id !== dim.id) return;
  const block = (x, y, z) => attempt(() => dim.getBlock({ x: a.x + x, y: a.y + y, z: a.z + z })), water = y => { const k = block(0, y, 0); return !!k && (k.isLiquid || k.isWaterlogged || /seagrass|kelp/.test(k.typeId)); };
  const deep = water(1.2) || water(-0.7);
  let d = { x: b.x - a.x, y: b.y - a.y, z: b.z - a.z };
  const far = Math.hypot(d.x, d.y, d.z), flat = Math.hypot(d.x, d.z);
  if (far < 1.3) return;
  const v = RULES.swim[deep ? SPEED[e.typeId] ?? "speed" : "wade"] * 1.2, free = (x, y, z) => { const k = block(x, y, z); return !k || passable(k); };
  if (!deep || d.y > 0 && !water(0.6)) d = { x: d.x, y: 0, z: d.z };                   // level with the surface
  const l = Math.hypot(d.x, d.y, d.z) || 1, go = { x: d.x / l * v, y: d.y / l * v, z: d.z / l * v };
  if (flat > 0.4) {
    const nx = d.x / flat * 0.75, nz = d.z / flat * 0.75;
    if (!free(nx, 0.1, nz) || !free(nx, 1.1, nz)) {
      if (free(nx, 1.1, nz) && free(nx, 2.1, nz) && !water(1.6)) { go.x = d.x / flat * v; go.z = d.z / flat * v; go.y = 0.36; }          // out of the water over an edge
      else if (free(0, 2.1, 0) && water(0.6)) go.y = v;                      // or up along a wall
    }
  }
  const now = e.getVelocity();
  e.applyImpulse({ x: go.x - now.x, y: go.y - now.y, z: go.z - now.z });
}

export function startRope(through, sight) {
  passable = through; sees = sight;
  world.afterEvents.entityLoad.subscribe(({ entity: e }) => { if (attempt(() => e.typeId) === "wl:rope") system.run(() => attempt(() => { if (![...ropes.values()].some(r => r.line.id === e.id)) e.remove(); })); });
  system.runInterval(() => {
    for (const [id, r] of ropes) { try { reel(id, r); } catch { cut(id, r); } }
    for (const [id, q] of wet) { if (q.until < system.currentTick || !alive(q.e) || !alive(q.target)) wet.delete(id); else attempt(() => swim(q)); }
  }, 1);
}
