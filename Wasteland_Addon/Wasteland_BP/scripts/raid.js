import { EntityDamageCause, ItemStack, system, world } from "@minecraft/server";
import { CARS, DROP, SUPPLY, HUNTER as H, RAIDERS } from "./config.js";
import { damageCar } from "./cars.js";
import { hurt } from "./guns.js";
import { safe } from "./havens.js";
import { fair, playersNear } from "./roster.js";
import { gain } from "./skills.js";
import { passable } from "./undead.js";
import { blocked } from "./util.js";
import { contents } from "./world.js";

// Supply drops of four kinds with guards, and the helicopter that hunts people. There is at most one of each at a time.
const attempt = (f, fallback) => { try { return f(); } catch { return fallback; } };
const roll = (a, b) => a + Math.floor(Math.random() * (b - a + 1)), clamp = (v, lo, hi) => Math.max(lo, Math.min(hi, v));
const flat = (a, b) => Math.hypot(a.x - b.x, a.z - b.z), ow = () => world.getDimension("overworld");
const ground = (x, z) => attempt(() => { const t = ow().getTopmostBlock({ x: Math.floor(x), z: Math.floor(z) }); return t && !t.isLiquid && t.location.y < 280 ? t.location : undefined; });
const WAYS = ["south", "south-west", "west", "north-west", "north", "north-east", "east", "south-east"];
const way = (a, b) => WAYS[Math.round(((Math.atan2(-(b.x - a.x), b.z - a.z) / Math.PI * 180 + 360) % 360) / 45) % 8];
const tell = (at, r, text) => { for (const p of ow().getPlayers()) if (flat(p.location, at) < r) p.sendMessage(typeof text === "string" ? text : text(p)); };
const people = () => ow().getPlayers().filter(p => fair(p) && !safe(p.dimension, p.location));

// ---- supply drops: a crate under a parachute, or one of three aircraft that crashed. SUPPLY says who guards which ----
const GUARD = "wl_guard", COLOR = { green: "§a", yellow: "§e", gold: "§6", red: "§c" };
const anyKind = () => { let n = Math.random() * Object.values(SUPPLY).reduce((a, d) => a + d.weight, 0); return Object.keys(SUPPLY).find(k => (n -= SUPPLY[k].weight) < 0) ?? "crate"; };
let drop, squad = new Set();
export const theDrop = () => drop;
const where = p => `§f${Math.round(flat(p.location, drop) / 10) * 10} blocks ${way(p.location, drop)}§7 of you (x ${drop.x}, z ${drop.z})`;

/** Sends one. `now` is for the test commands: it doesn't wait for somebody to come close, and one that is still on its way makes room. */
export function callDrop(p, near = DROP.near, far = DROP.far, now = false, kind = anyKind()) {
  if (drop && !drop.done && !(now && drop.stage === "far")) return false;
  for (let i = 0; i < 20; i++) {
    const a = Math.random() * Math.PI * 2, r = roll(near, far), at = { x: Math.floor(p.location.x + Math.cos(a) * r), z: Math.floor(p.location.z + Math.sin(a) * r), y: p.location.y };
    if (safe(ow(), at, 40)) continue;
    dismiss();
    drop = { ...at, kind, stage: "far", until: system.currentTick + DROP.stay * 20 };
    const d = SUPPLY[kind];
    tell(at, 400, q => `§6§l${d.name}!§r§7 ${d.text} ${where(q)}. ${d.who}. Danger: ${COLOR[d.color]}${d.danger}`);
    for (const q of ow().getPlayers()) if (flat(q.location, at) < 400) q.playSound(d.wreck ? "wl.boom" : "wl.prop", d.wreck ? { volume: 0.6, pitch: 0.6 } : { volume: 0.8 });
    if (now) arrive();
    return true;
  }
  return false;
}
const dismiss = () => { for (const id of squad) attempt(() => world.getEntity(id)?.remove()); squad.clear(); };

function arrive() {
  // the lowest of a few places, so it lands in the street and not on a skyscraper
  const spots = [[0, 0], [9, 0], [-9, 0], [0, 9], [0, -9], [7, 7], [-7, -7], [7, -7], [-7, 7]].map(([x, z]) => ground(drop.x + x, drop.z + z)).filter(Boolean).sort((a, b) => a.y - b.y);
  if (!spots.length) return;
  const l = spots[0], dim = ow();
  const d = SUPPLY[drop.kind], near = people().filter(p => flat(p.location, drop) < 64).length, all = Object.entries(d.guards).flatMap(([k, n]) => Array(n).fill(k));
  Object.assign(drop, { x: l.x, z: l.z, ground: l.y + 1, y: d.wreck ? l.y + 1 : Math.min(l.y + 1 + DROP.height, 316), stage: "falling" });
  if (d.wreck) { if (!land()) return; crashed(d, l); } else drop.crate = dim.spawnEntity("wl:crate", { x: l.x + 0.5, y: drop.y, z: l.z + 0.5 });
  for (let i = 1; i < near; i++) for (let k = 0; k < d.more[1] && all.length < d.most; k++) all.push(d.more[0]);
  all.forEach((k, i) => attempt(() => {
    const a = (i + Math.random() * 0.6) / all.length * Math.PI * 2, r = 4 + Math.random() * 4, g = ground(l.x + Math.cos(a) * r, l.z + Math.sin(a) * r), at = g && Math.abs(g.y - l.y) < 6 ? g : l, e = dim.spawnEntity(`wl:${k}`, { x: at.x + 0.5, y: at.y + 1, z: at.z + 0.5 });
    squad.add(e.id); e.addTag(GUARD);
    if (!RAIDERS[e.typeId]) e.triggerEvent("wl:stay");
  }));
}
/** The aircraft next to its barrel, nose away from it, where the ground is about as high. */
function crashed(d, l) {
  const spots = [0, 90, 180, 270].map(yaw => { const x = l.x - Math.round(Math.sin(yaw / 180 * Math.PI) * d.off), z = l.z + Math.round(Math.cos(yaw / 180 * Math.PI) * d.off); return { yaw, x, z, y: ground(x, z)?.y ?? 999 }; }).sort((a, b) => Math.abs(a.y - l.y) - Math.abs(b.y - l.y));
  const s = Math.abs(spots[0].y - l.y) <= 2 ? spots[0] : { ...l, yaw: 0 }, at = { x: s.x + 0.5, y: s.y + 1 - d.sink, z: s.z + 0.5 };
  attempt(() => {
    const e = ow().spawnEntity(`wl:${d.loot}`, at, { initialRotation: s.yaw });
    e.setRotation({ x: 0, y: s.yaw }); e.setProperty("wl:pitch", d.pitch); e.setProperty("wl:roll", d.roll); e.setProperty("wl:on", 0); e.addTag(GUARD); squad.add(e.id);
    drop.wreck = at;
    ow().spawnParticle("minecraft:huge_explosion_emitter", at); ow().playSound("wl.boom", at, { volume: 4, pitch: 0.8 });
  });
}
function fall() {
  drop.y -= 0.22;
  if (drop.y > drop.ground && drop.crate.isValid) { attempt(() => drop.crate.teleport({ x: drop.x + 0.5, y: drop.y, z: drop.z + 0.5 })); return; }
  attempt(() => drop.crate.remove());
  if (land()) ow().playSound("random.anvil_land", { x: drop.x, y: drop.ground, z: drop.z }, { volume: 1.5, pitch: 0.7 });
}
/** The barrel with the loot. */
function land() {
  const dim = ow(), at = { x: drop.x, y: drop.ground, z: drop.z }, b = attempt(() => dim.getBlock(at));
  if (!b) { drop.stage = "far"; drop.crate = undefined; dismiss(); return false; }                               // everybody left before it was down
  b.setType("minecraft:barrel");
  b.setPermutation(b.permutation.withState("facing_direction", 1));
  const box = b.getComponent("minecraft:inventory").container;
  contents(SUPPLY[drop.kind].loot).forEach((it, i) => box.setItem((i * 7 + 3) % box.size, it));
  drop.stage = "down";
  return true;
}
/** Nobody came for these: the raiders took what was in them. A place that isn't loaded waits. */
const OLD = "wl:olddrops", missed = () => JSON.parse(world.getDynamicProperty(OLD) ?? "[]");
function clear() {
  const all = missed(), left = all.filter(at => {
    const b = attempt(() => ow().getBlock(at));
    if (b?.typeId === "minecraft:barrel") { b.getComponent("minecraft:inventory").container.clearAll(); b.setType("minecraft:air"); }
    return !b;
  });
  if (left.length < all.length) world.setDynamicProperty(OLD, left.length ? JSON.stringify(left) : undefined);
}
function dropSecond() {
  clear();
  if (!drop) return;
  const now = system.currentTick;
  if (drop.done) { if (now > drop.done + 6000 || !people().some(p => flat(p.location, drop) < 64)) { dismiss(); drop = undefined; } return; }
  if (now > drop.until && drop.stage !== "falling") {
    if (drop.stage === "down") world.setDynamicProperty(OLD, JSON.stringify([...missed(), { x: drop.x, y: drop.ground, z: drop.z }]));
    dismiss(); tell(drop, 400, SUPPLY[drop.kind].wreck ? `§7Nothing is left of the ${SUPPLY[drop.kind].the}.` : "§7The air drop is gone."); drop = undefined; return; }
  if (drop.stage === "far" && world.getDifficulty() !== "Peaceful" && people().some(p => flat(p.location, drop) < (SUPPLY[drop.kind].wreck ? DROP.seen : DROP.close))) arrive();
  if (drop.stage === "down") {
    const b = attempt(() => ow().getBlock({ x: drop.x, y: drop.ground, z: drop.z }));
    if (b && b.typeId !== "minecraft:barrel") drop.done = now;
    if (b) for (let i = 1; i < 14; i += 2) attempt(() => b.dimension.spawnParticle("minecraft:campfire_tall_smoke_particle", { x: drop.x + 0.5, y: drop.ground + i, z: drop.z + 0.5 }));
    const w = drop.wreck;
    if (b && w) for (let i = 0; i < 5; i++) attempt(() => b.dimension.spawnParticle(i ? "minecraft:basic_flame_particle" : "minecraft:campfire_smoke_particle", { x: w.x + (Math.random() - 0.5) * 3, y: w.y + 0.6 + Math.random() * 1.4, z: w.z + (Math.random() - 0.5) * 3 }));
  }
}
function looted(p, l) {
  if (drop?.stage !== "down" || drop.done || l.x !== drop.x || l.z !== drop.z || l.y !== drop.ground) return;
  drop.done = system.currentTick;
  gain(p, "scavenging", SUPPLY[drop.kind].xp);
  tell(drop, 400, SUPPLY[drop.kind].wreck ? `§6${p.name} cleaned out the ${SUPPLY[drop.kind].the}.` : `§6${p.name} got the air drop.`);
}

// ---- the hunter ----
let hunter, wreck;
export const theHunter = () => hunter;
/** `test` is for the command: it comes for somebody in Creative too. */
export function callHunter(p, test = false) {
  if (hunter) return false;
  // with a short simulation distance the land that far out isn't there: then it comes in closer
  let x, z, g;
  for (let i = 0; i < 12 && !g; i++) { const a = Math.random() * Math.PI * 2, r = [38, 30, 22][i >> 2]; x = p.location.x + Math.cos(a) * r; z = p.location.z + Math.sin(a) * r; g = ground(x, z); }
  if (!g) return false;
  const y = Math.min(300, Math.max(p.location.y + H.height, g.y) + 10), e = ow().spawnEntity("wl:hunter", { x, y, z }), now = system.currentTick;
  hunter = { e, test, prey: p, side: Math.random() < 0.5 ? 1 : -1, seen: now, until: now + H.stay, next: now + 60, left: 0, sound: 0, was: e.location, up: 0 };
  tell(p.location, 100, `§4A helicopter is hunting §f${p.name}§4. Shoot it down or hide inside!`);
  return true;
}
const fits = (p, at) => attempt(() => p.isValid && p.dimension.id === "minecraft:overworld" && (fair(p) || hunter?.test && hunter.prey === p) && !safe(p.dimension, p.location) && p.getComponent("minecraft:health").currentValue > 0 && flat(p.location, at) < 90, false);

function seesPrey(from, p) {
  const to = p.getHeadLocation();
  return Math.hypot(to.x - from.x, to.y - from.y, to.z - from.z) <= H.range && !blocked(ow(), from, to);
}
function shoot(h, from) {
  const to = h.prey.getHeadLocation(), far = Math.hypot(to.x - from.x, to.y - from.y, to.z - from.z), aim = to.y - 0.4 + 0.039 * (far / 2.6) ** 2, d = Math.hypot(to.x - from.x, aim - from.y, to.z - from.z), b = ow().spawnEntity("wl:bullet", from), c = b.getComponent("minecraft:projectile");
  c.owner = h.e;
  c.shoot({ x: (to.x - from.x) / d * 2.6, y: (aim - from.y) / d * 2.6, z: (to.z - from.z) / d * 2.6 }, { uncertainty: 3 });
}
function hunt() {
  const h = hunter, now = system.currentTick, e = h.e;
  if (!e.isValid) { hunter = undefined; return; }
  const at = e.location, hp = e.getComponent("minecraft:health").currentValue;
  if (!(hp > 0)) return;
  if (!h.leaving && !fits(h.prey, at)) { const other = playersNear(ow(), at, 70).find(p => fits(p, at)); if (other) { h.prey = other; h.seen = now; } else leave(h); }
  if (!h.leaving && (now > h.until || now - h.seen > H.bored)) { tell(at, 100, "§7The helicopter gives up."); leave(h); }
  if (h.leaving && now > h.leaving) { e.remove(); hunter = undefined; return; }
  // round and round, not too close and not too far
  const to = h.prey.isValid && !h.leaving ? h.prey.location : h.last ?? at, d = Math.max(0.1, flat(at, to)), n = { x: (to.x - at.x) / d, z: (to.z - at.z) / d }, pull = h.leaving ? -1 : clamp((d - H.radius) / 10, -1, 1), turn = (1 - Math.abs(pull) * 0.7) * h.side * (h.leaving ? 0 : 1);
  h.last = to;
  let x = n.x * pull - n.z * turn, z = n.z * pull + n.x * turn;
  const len = Math.hypot(x, z) || 1, v = H.speed / 1000;
  x = x / len * v; z = z / len * v;
  if (now - (h.look ?? 0) >= 5) { h.look = now; h.floor = Math.max(...[0, 5, 10].map(k => ground(at.x + x / v * k, at.z + z / v * k)?.y ?? -64)); }
  if (now - (h.moved ?? now) >= 10 && flat(at, h.was) < v * 3) { h.side = -h.side; h.up = now + 25; }       // something is in the way
  if (now - (h.moved ?? 0) >= 10) { h.moved = now; h.was = at; }
  const want = h.leaving ? 310 : Math.max(to.y + H.height, h.floor + 6), y = now < h.up ? 0.4 : clamp((want - at.y) * 0.08, -0.35, 0.4);
  e.clearVelocity();
  e.applyImpulse({ x, y, z });
  const face = h.leaving ? Math.atan2(-x, z) : Math.atan2(-n.x, n.z);
  e.setRotation({ x: 0, y: face * 180 / Math.PI });
  if (now % 10 === 0) attempt(() => { e.setProperty("wl:pitch", h.leaving ? 12 : 8); e.setProperty("wl:roll", Math.round(-turn * 12)); });
  if (--h.sound <= 0) { h.sound = 14; e.dimension.playSound("wl.heli", at, { volume: 1.6, pitch: 0.85 }); }
  if (hp < H.hp * 0.35 && now % 4 === 0) attempt(() => e.dimension.spawnParticle("minecraft:campfire_smoke_particle", { x: at.x, y: at.y + 1.5, z: at.z }));
  // short bursts, with time to run in between
  if (h.leaving || now < h.next) return;
  const from = { x: at.x - Math.sin(face) * 2.4, y: at.y + 0.2, z: at.z + Math.cos(face) * 2.4 };
  if (!h.left) {
    if (!seesPrey(from, h.prey)) { h.next = now + 10; return; }
    h.left = H.shots; h.seen = now;
  }
  attempt(() => shoot(h, from));
  h.next = now + (--h.left ? H.gap : H.rest);
}
const leave = h => { h.leaving = system.currentTick + 140; };

function crash() {
  const w = wreck;
  w.v = Math.min(1.1, w.v + 0.035); w.at = { x: w.at.x + w.dx, y: w.at.y - w.v, z: w.at.z + w.dz }; w.yaw += 22;
  attempt(() => { w.e.teleport(w.at); w.e.setRotation({ x: 0, y: w.yaw % 360 }); });
  if (system.currentTick % 2) attempt(() => ow().spawnParticle("minecraft:campfire_smoke_particle", w.at));
  const under = attempt(() => ow().getBlock({ x: w.at.x, y: w.at.y - 0.6, z: w.at.z }));
  if (under && passable(under) && w.at.y > -60) return;
  wreck = undefined;
  const at = under ? { x: w.at.x, y: Math.floor(w.at.y - 0.6) + 1.2, z: w.at.z } : w.at, dim = ow();
  attempt(() => w.e.remove());
  attempt(() => dim.spawnParticle("minecraft:huge_explosion_emitter", at));
  attempt(() => dim.playSound("wl.boom", at, { volume: 4 }));
  for (const p of playersNear(dim, at, 4)) p.applyDamage(H.blast, { cause: EntityDamageCause.entityExplosion });
  attempt(() => { for (const m of dim.getEntities({ location: at, maxDistance: 5, families: ["monster"] })) hurt(m, 30); });
  for (const it of contents("hunter")) attempt(() => dim.spawnItem(it, at));
}

// ---- the clock ----
function count(name, rules, go) {
  const left = (world.getDynamicProperty(name) ?? roll(rules.low, rules.high)) - 1;
  // if it can't happen right now it tries again in 10 seconds
  world.setDynamicProperty(name, left > 0 ? left : go() ? roll(rules.low, rules.high) : 10);
}
/** The drop outlasts a restart. One that was falling starts again as soon as somebody is close. */
function remember() { world.setDynamicProperty("wl:airdrop", drop && !drop.done ? JSON.stringify([drop.x, drop.y, drop.z, drop.ground ?? 0, drop.stage === "down" ? 1 : 0, drop.until - system.currentTick, drop.kind, drop.wreck ?? 0]) : undefined); }
function recall() {
  const saved = world.getDynamicProperty("wl:airdrop");
  if (!saved || drop) return;
  const [x, y, z, ground, down, left, kind, w] = JSON.parse(saved);
  drop = { x, y, z, ground, kind: SUPPLY[kind] ? kind : "crate", wreck: w || undefined, stage: down ? "down" : "far", until: system.currentTick + left };
}
function second() {
  attempt(dropSecond);
  attempt(remember);
  const who = people();
  if (!who.length || world.getDifficulty() === "Peaceful") return;
  count("wl:drop", DROP, () => callDrop(who[roll(0, who.length - 1)]));
  // it leaves newcomers alone: only those who have been alive for a day are worth the fuel
  const old = who.filter(p => (p.getDynamicProperty("wl:lived") ?? 0) >= H.lived);
  if (old.length) count("wl:hunter", H, () => callHunter(old[roll(0, old.length - 1)]));
}

export const whereDrop = p => drop && !drop.done ? `§7The ${SUPPLY[drop.kind].the} is ${where(p)}` : "§7There is no air drop right now";

const SHOTS = ["wl:bullet", "wl:slug"];
/** Raiders' bullets start a block in front of them, so they would fly right through whoever stands closer than that. */
function pointBlank(b) {
  const by = b.getComponent("minecraft:projectile").owner, at = b.location, r = RAIDERS[by?.typeId];
  if (!r) return;
  const foe = b.dimension.getEntities({ location: by.location, maxDistance: 2.2, excludeFamilies: ["inanimate", "wl_raider"] }).find(e => e.id !== by.id && (e.typeId !== "minecraft:player" || fair(e)) && flat(e.location, at) < 0.9 && at.y > e.location.y - 0.2 && at.y < e.location.y + 2.2);
  if (!foe) return;
  b.remove(); foe.applyDamage(r.hit, { cause: EntityDamageCause.entityAttack, damagingEntity: by });
}
export function startRaids() {
  system.runInterval(() => attempt(second), 20);
  system.runInterval(() => { if (hunter) attempt(hunt); if (wreck) attempt(crash); if (drop?.stage === "falling") attempt(fall); }, 1);
  world.afterEvents.entitySpawn.subscribe(({ entity: e }) => {
    if (!SHOTS.includes(attempt(() => e.typeId))) return;
    e.dimension.playSound("wl.rifle", e.location, { volume: 2, pitch: 0.9 });
    attempt(() => pointBlank(e));
    system.runTimeout(() => attempt(() => e.remove()), 40);
  });
  world.afterEvents.projectileHitEntity.subscribe(ev => attempt(() => { const c = ev.getEntityHit()?.entity; if (SHOTS.includes(ev.projectile.typeId) && ev.source?.typeId !== "wl:survivor" && CARS[c?.typeId]) damageCar(c, 2); }));
  world.afterEvents.playerInteractWithBlock.subscribe(({ player, block }) => attempt(() => looted(player, block.location)));
  world.afterEvents.playerBreakBlock.subscribe(({ player, block }) => attempt(() => looted(player, block.location)));
  // left over from before a restart
  world.afterEvents.worldLoad.subscribe(() => attempt(recall));
  const guards = e => squad.has(e.id) || drop?.stage === "down" && !drop.done && flat(e.location, drop) < 64 && !!squad.add(e.id);
  const mine = { "wl:raider": guards, "wl:heavy": guards, "wl:crate": e => drop?.crate?.id === e.id, "wl:hunter": e => hunter?.e.id === e.id, "wl:wreck": e => wreck?.e.id === e.id };
  world.afterEvents.entityLoad.subscribe(({ entity: e }) => system.run(() => attempt(() => { const ok = mine[e.typeId] ?? (e.hasTag(GUARD) ? guards : undefined); if (ok && !ok(e)) e.remove(); })));
  world.afterEvents.entityDie.subscribe(({ deadEntity: e, damageSource }) => {
    const id = attempt(() => e.typeId), by = damageSource.damagingEntity;
    squad.delete(attempt(() => e.id));
    if (RAIDERS[id]) {
      for (const l of RAIDERS[id].loot) if (Math.random() < l.chance) attempt(() => e.dimension.spawnItem(new ItemStack(l.item, roll(l.min, l.max)), e.location));
    }
    if (id !== "wl:hunter") return;
    const at = e.location, yaw = e.getRotation().y;
    hunter = undefined;
    attempt(() => { wreck = { e: ow().spawnEntity("wl:wreck", at), at, yaw, v: 0.05, dx: (Math.random() - 0.5) * 0.2, dz: (Math.random() - 0.5) * 0.2 }; });
    attempt(() => e.remove());
    tell(at, 120, by?.typeId === "minecraft:player" ? `§6${by.name} shot down the helicopter!` : "§6The helicopter was shot down!");
    for (const p of ow().getPlayers({ location: at, maxDistance: 64 })) if (fair(p)) gain(p, "gunplay", H.xp);
  });
}
