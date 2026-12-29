import { EntityDamageCause, system, world } from "@minecraft/server";
import { SURVIVOR } from "./config.js";
import { asleep } from "./undead.js";
import { blocked } from "./util.js";
import { contents } from "./world.js";

// Survivors in the cities: they shoot what comes close, talk, and give something away once
const any = list => list[Math.floor(Math.random() * list.length)];
const attempt = f => { try { return f(); } catch { /* gone */ } };

export function holdOut(dim, at) { return dim.spawnEntity("wl:survivor", at); }

const busy = new Map();
export function talk(p, e) {
  if (!e.isValid || system.currentTick - (busy.get(p.id) ?? -99) < 10) return;            // a click can arrive in more than one way
  busy.set(p.id, system.currentTick);
  const first = !e.getDynamicProperty("wl:gave");
  p.sendMessage(`§e<Survivor>§f ${any(first ? SURVIVOR.first : SURVIVOR.lines)}`);
  attempt(() => e.dimension.playSound("mob.villager.idle", e.location, { volume: 0.7, pitch: 0.85 }));
  if (!first) return;
  e.setDynamicProperty("wl:gave", true);
  for (const it of contents("survivor")) e.dimension.spawnItem(it, p.location);
}
/** The nearest monster in sight gets shot. The game's own way of aiming often didn't start, and did nothing to a zombie right in front of them. */
const next = new Map();
function defend(e) {
  const dim = e.dimension, at = e.location, eye = e.getHeadLocation();
  const foe = dim.getEntities({ location: at, maxDistance: SURVIVOR.range, families: ["monster"], closest: 6 }).find(q => !asleep(q) && !blocked(dim, eye, q.getHeadLocation()));
  if (!foe) return;
  const to = foe.location, x = to.x - eye.x, z = to.z - eye.z, far = Math.hypot(x, z), now = system.currentTick;
  e.setRotation({ x: 0, y: Math.atan2(-x, z) * 180 / Math.PI });
  if (now < (next.get(e.id) ?? 0)) return;
  next.set(e.id, now + SURVIVOR.wait[0] + Math.random() * (SURVIVOR.wait[1] - SURVIVOR.wait[0]));
  if (far < 2.5) { dim.playSound("wl.rifle", eye, { volume: 2, pitch: 0.9 }); foe.applyDamage(SURVIVOR.damage * 2, { cause: EntityDamageCause.entityAttack, damagingEntity: e }); return; }
  const y = foe.getHeadLocation().y - 0.4 + 0.039 * (far / 2.6) ** 2 - eye.y, d = Math.hypot(x, y, z), c = dim.spawnEntity("wl:bullet", { x: eye.x + x / d * 0.7, y: eye.y + y / d * 0.7, z: eye.z + z / d * 0.7 }).getComponent("minecraft:projectile");
  c.owner = e;
  c.shoot({ x: x / d * 2.6, y: y / d * 2.6, z: z / d * 2.6 }, { uncertainty: 3 });
}
function look() {
  const dim = world.getDimension("overworld"), who = dim.getPlayers(), seen = new Set();
  for (const p of who) for (const e of dim.getEntities({ type: "wl:survivor", location: p.location, maxDistance: SURVIVOR.near })) if (!seen.has(e.id)) { seen.add(e.id); attempt(() => defend(e)); }
  for (const id of next.keys()) if (!seen.has(id)) next.delete(id);
}
export function startSurvivors() {
  system.runInterval(() => attempt(look), 8);
  world.afterEvents.entitySpawn.subscribe(({ entity: e }) => attempt(() => { if (e.typeId === "wl:survivor" && !e.getDynamicProperty("wl:look")) { const n = 1 + Math.floor(Math.random() * SURVIVOR.looks); e.setDynamicProperty("wl:look", n); e.setProperty("wl:look", n); e.nameTag ||= "Survivor"; } }));
  world.beforeEvents.playerInteractWithEntity.subscribe(e => { if (e.target.typeId !== "wl:survivor") return; e.cancel = true; system.run(() => attempt(() => talk(e.player, e.target))); });
  world.afterEvents.entityHitEntity.subscribe(({ damagingEntity: p, hitEntity: e }) => attempt(() => { if (e?.typeId === "wl:survivor" && p.typeId === "minecraft:player") talk(p, e); }));
  world.afterEvents.dataDrivenEntityTrigger.subscribe(({ entity: e }) => attempt(() => { const p = e.dimension.getPlayers({ location: e.location, maxDistance: 7, closest: 1 })[0]; if (p) talk(p, e); }), { entityTypes: ["wl:survivor"], eventTypes: ["wl:talk"] });
  world.afterEvents.playerLeave.subscribe(({ playerId }) => busy.delete(playerId));
}
