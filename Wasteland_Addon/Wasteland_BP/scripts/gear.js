// Things that fly in a curve and blow up or burn, and the lights and red dots that guns make
import { EntityDamageCause, system, world } from "@minecraft/server";
import { damageCar } from "./cars.js";
import { BOMBS, CAR_RULES, GUNS, HEARD, MOBS, PARTS, RULES } from "./config.js";
import { heldGun, hurt } from "./guns.js";
import { all, playersNear } from "./roster.js";
import { gain } from "./skills.js";
import { asleep, hunt, lure, passable, shock, unaware, wake } from "./undead.js";
import { count, take, wall } from "./util.js";
import { safe } from "./havens.js";

const attempt = (f, fallback) => { try { return f(); } catch { return fallback; } };
const dist = (a, b) => Math.hypot(a.x - b.x, a.y - b.y, a.z - b.z);
const alive = e => (e.getComponent("minecraft:health")?.currentValue ?? 0) > 0;

// ---- noise ----
const loud = new Map();        // player id -> when the next shot can be heard
/** A few zombies that are not after anybody come to look. */
export function noise(p, range) {
  const now = system.currentTick;
  if ((loud.get(p.id) ?? 0) > now) return;
  loud.set(p.id, now + HEARD.every);
  if (p.getGameMode() === "Creative" || safe(p.dimension, p.location)) return;
  const ears = p.dimension.getEntities({ location: p.location, maxDistance: range, families: ["wl_undead"] }).filter(e => MOBS[e.typeId] && !asleep(e) && unaware(e)).sort((a, b) => dist(a.location, p.location) - dist(b.location, p.location));
  for (const e of ears.slice(0, HEARD.most)) hunt(e, RULES.chase * 3);
}

// ---- bombs ----
const flying = [], fires = [], next = new Map();
/** Sends one on its way, the way the player looks. */
export function send(p, kind) {
  const r = p.getRotation(), from = p.getHeadLocation(), it = p.dimension.spawnEntity("wl:" + kind + "_flying", from);
  flying.push({ it, kind, dim: p.dimension, at: from, pitch: r.x, yaw: r.y, left: BOMBS.fly, by: p });
}
function toss(p, kind) {
  if ((next.get(p.id) ?? 0) > system.currentTick || !count(p, kind)) return;
  next.set(p.id, system.currentTick + BOMBS.wait);
  if (p.getGameMode() !== "Creative") take(p, kind, 1);
  p.dimension.playSound("random.bow", p.location, { volume: 0.6, pitch: 0.6 });
  send(p, kind);
}
function fly() {
  for (let i = flying.length - 1; i >= 0; i--) {
    if (flying[i].fuse !== undefined) { if (tick(flying[i])) flying.splice(i, 1); continue; }
    const b = flying[i], d = BOMBS.kinds[b.kind], p = b.pitch * Math.PI / 180, y = b.yaw * Math.PI / 180, dir = { x: -Math.sin(y) * Math.cos(p), y: -Math.sin(p), z: Math.cos(y) * Math.cos(p) };
    const go = t => ({ x: b.at.x + dir.x * t, y: b.at.y + dir.y * t, z: b.at.z + dir.z * t });
    const stop = wall(b.dim, b.at, dir, d.speed), end = stop ? Math.max(0, stop.far - 0.2) : d.speed;
    let hit = !!stop;
    for (const t of d.speed > 1 ? [d.speed / 2, d.speed] : [d.speed]) {
      if (t > end + 0.2) break;
      const at = go(t);
      if (attempt(() => b.dim.getEntities({ location: { x: at.x, y: at.y - 0.9, z: at.z }, maxDistance: 1.2, families: ["monster"] }).some(alive), false)) { b.at = at; hit = true; break; }
      if (t === d.speed && !stop) b.at = at;
    }
    if (stop && hit && dist(b.at, go(end)) > 0) b.at = go(Math.min(end, d.speed));
    b.pitch = Math.min(88, b.pitch + d.drop);
    if (!hit && --b.left > 0) { attempt(() => b.it.teleport(b.at)); if (system.currentTick % 2) attempt(() => b.dim.spawnParticle("minecraft:basic_smoke_particle", b.at)); continue; }
    if (hit && d.fuse) { b.fuse = d.fuse; continue; }
    flying.splice(i, 1);
    attempt(() => b.it.remove());
    if (hit) attempt(() => land(b, d));
  }
}
/** It lies on the ground and beeps, quicker and quicker, and zombies run to it. True when it is over. */
function tick(b) {
  const d = BOMBS.kinds[b.kind], under = attempt(() => b.dim.getBlock({ x: b.at.x, y: b.at.y - 0.45, z: b.at.z })), n = b.fuse--;
  if (under) b.at = { ...b.at, y: passable(under) ? b.at.y - 0.45 : under.location.y + 1.02 };
  if (!b.it.isValid) { b.it = attempt(() => b.dim.spawnEntity("wl:" + b.kind + "_flying", b.at), b.it); }
  attempt(() => b.it.teleport(b.at));
  if (n % (n > 50 ? 12 : n > 20 ? 6 : 3) === 0) attempt(() => {
    b.dim.playSound("note.bit", b.at, { volume: 2, pitch: 2 });
    b.dim.spawnParticle("minecraft:redstone_wire_dust_particle", { x: b.at.x, y: b.at.y + 0.4, z: b.at.z });
  });
  if (n % 10 === 0) attempt(() => b.dim.getEntities({ location: b.at, maxDistance: d.lure, closest: d.crowd, families: ["wl_undead"] }).forEach(e => attempt(() => lure(e, n))));
  if (n > 0) return false;
  attempt(() => b.it.remove());
  attempt(() => land(b, d));
  return true;
}
/** A bomb that somebody lets go somewhere else. */
export function dropBomb(p, dim, at, kind) { flying.push({ it: dim.spawnEntity("wl:" + kind + "_flying", at), kind, dim, at, pitch: 88, yaw: 0, left: BOMBS.fly, by: p }); }
export function blast(dim, at, by, d) { land({ dim, at, by }, d); }
function land(b, d) {
  const { dim, at } = b, by = b.by?.isValid ? b.by : undefined;
  if (by) attempt(() => noise(by, d.heard));
  if (d.last) {
    dim.playSound("random.glass", at, { volume: 1.5, pitch: 0.8 });
    dim.playSound("mob.ghast.fireball", at, { volume: 1, pitch: 0.7 });
    fires.push({ dim, at, by, left: d.last, d });
    return;
  }
  attempt(() => dim.spawnParticle("minecraft:huge_explosion_emitter", at));
  dim.playSound("random.explode", at, { volume: 4, pitch: 0.9 });
  let xp = 0;
  for (const e of dim.getEntities({ location: at, maxDistance: d.radius, families: ["monster"] })) attempt(() => {
    if (!alive(e)) return;
    const n = dist(e.location, at) <= d.radius / 2 ? d.near : d.far;
    xp += Math.min(n, e.getComponent("minecraft:health").currentValue);
    if (e.typeId === "wl:riot") shock(e);                    // a blast knocks the shield out of the way
    hurt(e, n, by);
  });
  for (const p of playersNear(dim, at, d.radius)) attempt(() => p.applyDamage(dist(p.location, at) <= d.radius / 2 ? d.self : Math.floor(d.self / 2), { cause: EntityDamageCause.entityExplosion }));
  for (const c of dim.getEntities({ location: at, maxDistance: d.radius, families: ["wl_car"] })) attempt(() => damageCar(c, CAR_RULES.hits.blast));
  if (xp && by) gain(by, "gunplay", Math.max(1, Math.floor(xp)));
}
/** Twice a second: the ground burns, and whoever stands in it. */
function burn() {
  for (let i = fires.length - 1; i >= 0; i--) {
    const f = fires[i], R = f.d.radius;
    if (--f.left <= 0) { fires.splice(i, 1); continue; }
    const below = attempt(() => f.dim.getBlock({ x: f.at.x, y: f.at.y - 1, z: f.at.z }));
    if (below?.isAir) f.at = { ...f.at, y: f.at.y - 1 };
    const y = Math.floor(f.at.y) + 0.2;
    for (let n = 0; n < 14; n++) { const a = Math.random() * 6.3, r = Math.sqrt(Math.random()) * R; attempt(() => f.dim.spawnParticle("minecraft:mobflame_single", { x: f.at.x + Math.cos(a) * r, y, z: f.at.z + Math.sin(a) * r })); }
    f.dim.playSound("fire.fire", f.at, { volume: 1 });
    const from = { x: f.at.x, y: f.at.y - 0.5, z: f.at.z };
    for (const e of f.dim.getEntities({ location: from, maxDistance: R, families: ["monster"] })) attempt(() => { if (!alive(e)) return; e.setOnFire(f.d.burn, false); hurt(e, f.d.hurt, f.by?.isValid ? f.by : undefined); });
    for (const p of playersNear(f.dim, from, R)) attempt(() => p.applyDamage(f.d.self, { cause: EntityDamageCause.fire }));
  }
}

// ---- flashlight and laser: light blocks where the beam goes, forgotten when it moves on ----
const lights = new Map();      // "dimension,x,y,z" -> when it goes out
const off = new Set();         // players who switched it off
const LIGHT = /^minecraft:light_block/, SAVED = "wl:lights";
const remember = () => world.setDynamicProperty(SAVED, lights.size ? JSON.stringify([...lights.keys()].slice(0, 400)) : undefined);
export const lamps = () => lights.size;
export function switchLight(p) {
  const on = off.has(p.id);
  if (on) off.delete(p.id); else off.add(p.id);
  p.dimension.playSound("random.click", p.location, { volume: 0.5, pitch: 1.6 });
  p.onScreenDisplay.setActionBar(on ? "§eLight on" : "§7Light off");
}
function shine(dim, at) {
  const b = attempt(() => dim.getBlock(at));
  if (!b) return;
  const l = b.location, key = `${dim.id},${l.x},${l.y},${l.z}`;
  if (!lights.has(key)) { if (!b.isAir) return; b.setType("minecraft:light_block_13"); lights.set(key, 0); remember(); }
  lights.set(key, system.currentTick + 6);
}
function goOut() {
  const n = lights.size;
  for (const [key, until] of lights) if (until <= system.currentTick) {
    const [dim, x, y, z] = key.split(","), b = attempt(() => world.getDimension(dim).getBlock({ x: +x, y: +y, z: +z }));
    if (!b) { lights.set(key, system.currentTick + 40); continue; }              // not loaded: later
    if (LIGHT.test(b.typeId)) b.setType("minecraft:air");
    lights.delete(key);
  }
  if (lights.size !== n) remember();
}
function beams() {
  for (const p of world.getAllPlayers()) attempt(() => {
    const g = heldGun(p);
    if (!g || g.rail === "none" || g.rail === "launcher" || g.rail === "flashlight" && off.has(p.id)) return;
    const dim = p.dimension, from = p.getHeadLocation(), dir = p.getViewDirection(), at = t => ({ x: from.x + dir.x * t, y: from.y + dir.y * t, z: from.z + dir.z * t });
    const reach = PARTS[g.rail].reach, stop = wall(dim, from, dir, reach);
    let len = stop ? stop.far : reach;
    if (g.rail === "laser") {
      const e = attempt(() => dim.getEntitiesFromRay(from, dir, { maxDistance: len, ignoreBlockCollision: true, families: ["monster"] }), []).sort((a, b) => a.distance - b.distance)[0];
      if (e) len = Math.min(len, e.distance);
      if (e || stop) dim.spawnParticle("wl:laser", at(Math.max(0.5, len - 0.08)));
      return;
    }
    for (const t of [5, 12]) if (t < len - 1) shine(dim, at(t));
    shine(dim, at(Math.max(0, len - 0.6)));
    for (const e of dim.getEntities({ location: from, maxDistance: reach + 3, type: "wl:sleeper" })) attempt(() => {
      if (!asleep(e)) return;
      const a = e.location, v = { x: a.x - from.x, y: a.y + 0.9 - from.y, z: a.z - from.z }, t = v.x * dir.x + v.y * dir.y + v.z * dir.z, step = [4, 9, 14, 20].find(q => t <= q);
      if (t > 0 && t < len + 1 && step && Math.hypot(v.x - dir.x * t, v.y - dir.y * t, v.z - dir.z * t) <= 0.7 + PARTS.flashlight.wide * step) wake(e);
    });
  });
}

export function startGear() {
  // lights left over from when the world was closed go out as soon as their place is loaded
  // bombs that were in the air when their place was closed
  world.afterEvents.entityLoad.subscribe(({ entity: e }) => { if (/^wl:\w+_flying$/.test(attempt(() => e.typeId))) system.run(() => attempt(() => { if (!flying.some(b => b.it.id === e.id)) e.remove(); })); });
  world.afterEvents.worldLoad.subscribe(() => attempt(() => { for (const k of JSON.parse(world.getDynamicProperty(SAVED) ?? "[]")) if (!lights.has(k)) lights.set(k, 0); }));
  world.afterEvents.itemUse.subscribe(({ source, itemStack }) => { const k = itemStack?.typeId.slice(3); if (BOMBS.thrown.includes(k)) attempt(() => toss(source, k)); });
  world.afterEvents.playerLeave.subscribe(({ playerId }) => { loud.delete(playerId); next.delete(playerId); off.delete(playerId); });
  system.runInterval(fly, 1);
  system.runInterval(burn, 10);
  system.runInterval(() => { beams(); if (lights.size) goOut(); }, 2);
}
