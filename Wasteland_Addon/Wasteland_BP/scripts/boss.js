import { EntityDamageCause, ItemStack, system, world } from "@minecraft/server";
import { ActionFormData } from "@minecraft/server-ui";
import { FOES, MOBS, RULES } from "./config.js";
import { all, fair, playersNear } from "./roster.js";
import { roper } from "./rope.js";
import { gain } from "./skills.js";
import { digAt, hunt, launchAt, MADE, passable, sees } from "./undead.js";
import { count, give, take } from "./util.js";
import { contents } from "./world.js";

// Bosses: summoned at a Soul Altar or waiting on top of a tower. Every one that was summoned makes the next one harder.
const { BOSSES, RANK: K, TRAITS, AURA: A, MOVES: X, HEART } = FOES;
const attempt = (f, fallback) => { try { return f(); } catch { return fallback; } };
const roll = (a, b) => a + Math.floor(Math.random() * (b - a + 1)), pick = a => a[roll(0, a.length - 1)];
const add = (a, x, y, z) => ({ x: a.x + x, y: a.y + y, z: a.z + z }), dist = (a, b) => Math.hypot(a.x - b.x, a.y - b.y, a.z - b.z);
const alive = e => !!e?.isValid && attempt(() => e.getComponent("minecraft:health").currentValue > 0, false);
const kindOf = e => e.typeId.slice(3), puff = (dim, id, at) => attempt(() => dim.spawnParticle(id, at));
const busy = new Map();         // entity id -> the move that is going on
const minds = new Map();        // entity id -> which move comes next
export const mindOf = e => minds.get(e.id);
const bolts = [];
export const summoned = () => world.getDynamicProperty("wl:summoned") ?? 0;

export function spawnBoss(kind, dim, at, rank = summoned()) {
  const b = BOSSES[kind], e = dim.spawnEntity("wl:" + kind, at), traits = Object.keys(TRAITS).sort(() => Math.random() - 0.5).slice(0, K.traits.filter(n => rank >= n).length);
  e.addTag(MADE); e.triggerEvent("wl:stay"); e.triggerEvent("wl:hp" + Math.min(K.most, rank)); e.triggerEvent("wl:dmg" + Math.min(K.top, rank));
  for (const t of traits) e.addTag("wl.t_" + t);
  e.setDynamicProperty("wl:rank", rank);
  e.setDynamicProperty("wl:res", K.tough.filter(n => rank >= n).length + traits.includes("armored"));
  e.nameTag = `§c§l${b.name}§r` + traits.map(t => "  " + TRAITS[t]).join("");
  system.runTimeout(() => attempt(() => { e.getComponent("minecraft:health").resetToMaxValue(); if (traits.includes("fast")) e.getComponent("minecraft:movement").setCurrentValue(b.speed * (1 + A.fast / 100)); }), 1);
  dim.playSound("wl.roar", at, { volume: 5, pitch: 0.7 });
  for (let i = 0; i < 12; i++) puff(dim, "minecraft:soul_particle", add(at, Math.random() * 2 - 1, Math.random() * 3, Math.random() * 2 - 1));
  return e;
}
/** How hard it hits: grows with its rank like its fists do. */
const power = e => BOSSES[kindOf(e)].damage * (1 + K.damage / 100 * Math.min(K.top, e.getDynamicProperty("wl:rank") ?? 0));
const free = (dim, at) => { const b = attempt(() => dim.getBlock(at)); return !!b && passable(b); };
const stop = (e, on) => attempt(() => { const m = e.getComponent("minecraft:movement"); m.setCurrentValue(on ? 0 : MOBS[e.typeId].speed * (e.hasTag("wl.t_fast") ? 1 + A.fast / 100 : 1)); });
const speed = e => MOBS[e.typeId].speed * (e.hasTag("wl.t_fast") ? 1 + A.fast / 100 : 1);

// ---- what they do. Each gives back whether it made sense from here ----
const DO = {
  hook(e, p, m, d) { m.rope ??= { wait: 0 }; m.rope.wait = 0; roper(e, p, m.rope, d, sees, () => speed(e)); return m.rope.wait > 0; },
  charge(e, p) { stop(e, true); busy.set(e.id, { e, k: "charge", left: X.charge.windup + X.charge.time, hit: new Set(), p }); e.dimension.playSound("wl.roar", e.location, { volume: 3, pitch: 1.1 }); return true; },
  slam(e) { stop(e, true); busy.set(e.id, { e, k: "slam", left: X.slam.windup }); e.dimension.playSound("mob.warden.sonic_charge", e.location, { volume: 3, pitch: 0.6 }); return true; },
  births(e, p) {
    const dim = e.dimension, at = e.location;
    if (dim.getEntities({ location: at, maxDistance: 32, families: ["wl_undead"] }).length >= X.births.most) return false;
    dim.playSound("mob.zombie_villager.unfect", at, { volume: 1.5, pitch: 0.6 });
    for (const [x, z] of [[1.6, 0], [-1.6, 0], [0, 1.6], [0, -1.6]].slice(0, X.births.n)) { const n = roll(1, 10); child(dim, add(at, x, 0.2, z), n < 6 ? "walker" : n < 9 ? "runner" : n < 10 ? "spitter" : "bomber"); }
    return true;
  },
  acid(e, p) { if (!sees(e, p)) return false; e.dimension.playSound("mob.llama.spit", e.location, { volume: 2, pitch: 0.4 }); for (const a of [-0.25, 0, 0.25]) launchAt(e, p, "wl:spit", a); return true; },
  rocks(e, p) { if (!sees(e, p)) return false; e.dimension.playSound("mob.irongolem.throw", e.location, { volume: 2, pitch: 0.5 }); for (const a of [-0.25, 0, 0.25]) launchAt(e, p, "wl:rock", a); return true; },
  storm(e) {
    const Q = X.storm, dim = e.dimension, s = () => (Math.random() * 2 - 1) * Q.spread;
    dim.playSound("ambient.weather.thunder", e.location, { volume: 3, pitch: 1.6 });
    for (const p of playersNear(dim, e.location, Q.high)) for (let i = 0; i < Q.n; i++) bolts.push({ dim, at: i ? add(p.location, s(), 0, s()) : p.location, left: Q.windup, by: e });
    return true;
  },
  blink(e, p) {
    const dim = e.dimension, y = p.getRotation().y * Math.PI / 180, to = add(p.location, Math.sin(y) * 2.6, 0.1, -Math.cos(y) * 2.6);
    puff(dim, "minecraft:dragon_breath_trail", add(e.location, 0, 1, 0)); dim.playSound("mob.endermen.portal", e.location, { volume: 2, pitch: 0.6 });
    if ([0, 1, 2].every(i => free(dim, add(to, 0, i, 0)))) e.teleport(to, { facingLocation: p.location });
    dim.playSound("mob.endermen.portal", e.location, { volume: 2, pitch: 0.8 });
    return true;
  },
};
function child(dim, at, k) { if (free(dim, at)) attempt(() => { const z = dim.spawnEntity("wl:" + k, at); z.addTag(MADE); z.addTag("wl.brood"); system.runTimeout(() => attempt(() => hunt(z, RULES.chase * 3)), 2); }); }

/** Twice a second, once it is after somebody. */
export function bossThink(e, p, m, d) {
  if (busy.has(e.id)) return;
  let q = minds.get(e.id);
  if (!q) minds.set(e.id, q = { next: 0, wait: 6 });
  if (q.rope?.roping || --q.wait > 0) return;
  const b = BOSSES[kindOf(e)], k = b.moves[q.next++ % b.moves.length], r = X[k], h = e.getComponent("minecraft:health");
  if (d < r.low || d > r.high || !DO[k](e, p, q, d)) { q.wait = 1; return; }
  q.wait = b.wait - (h.currentValue < h.effectiveMax / 2 ? 2 : 0); q.did = k;
}

// ---- moves that take a while ----
function tickBusy(id, q) {
  const { e, k } = q, end = () => { busy.delete(id); stop(e, false); };
  if (!alive(e)) { busy.delete(id); return; }
  const dim = e.dimension, at = e.location; q.left--;
  if (k === "slam") {
    const R = X.slam.range;
    if (q.left > 0) { for (let i = 0; i < 6; i++) { const a = Math.random() * 6.28; puff(dim, "minecraft:basic_flame_particle", add(at, Math.cos(a) * R, 0.2, Math.sin(a) * R)); } return; }
    puff(dim, "minecraft:huge_explosion_emitter", add(at, 0, 0.5, 0)); for (let a = 0; a < 6.28; a += 0.8) puff(dim, "minecraft:large_explosion", add(at, Math.cos(a) * R * 0.6, 0.4, Math.sin(a) * R * 0.6));
    dim.playSound("random.explode", at, { volume: 3, pitch: 0.5 });
    // who jumps in time is fine
    for (const p of playersNear(dim, at, R)) if (p.isOnGround) { p.applyDamage(power(e) * X.slam.share, { cause: EntityDamageCause.entityAttack, damagingEntity: e }); p.applyImpulse({ x: 0, y: 0.8, z: 0 }); p.addEffect("slowness", 60, { amplifier: 1, showParticles: false }); }
    return end();
  }
  const C = X.charge, p = q.p;
  if (q.left >= C.time) { if (p.isValid) { const b = p.location, l = Math.hypot(b.x - at.x, b.z - at.z) || 1; q.dir = { x: (b.x - at.x) / l, z: (b.z - at.z) / l }; e.setRotation({ x: 0, y: Math.atan2(-q.dir.x, q.dir.z) * 180 / Math.PI }); } puff(dim, "minecraft:villager_angry", add(at, 0, 3, 0)); return; }
  if (q.left <= 0 || !q.dir) return end();
  const { x, z } = q.dir, front = y => add(at, x * 1.4, y, z * 1.4);
  if (world.gameRules.mobGriefing) for (const y of [0.1, 1, 2, 3]) for (const s of [-0.7, 0.7]) digAt(dim, add(at, x * 1.4 - z * s, y, z * 1.4 + x * s), 25);
  const now = e.getVelocity(), step = !free(dim, front(0.1)) && free(dim, front(1.1)) && free(dim, front(2.1));
  if (free(dim, front(1.1))) e.applyImpulse({ x: x * C.speed - now.x, y: step ? 0.45 - now.y : 0, z: z * C.speed - now.z });
  puff(dim, "minecraft:campfire_smoke_particle", at);
  for (const v of playersNear(dim, at, C.hit)) if (!q.hit.has(v.id)) { q.hit.add(v.id); v.applyDamage(power(e) * 1.1, { cause: EntityDamageCause.entityAttack, damagingEntity: e }); attempt(() => v.applyKnockback({ x: x * 2, z: z * 2 }, 0.6)); dim.playSound("mob.irongolem.hit", v.location, { volume: 2, pitch: 0.6 }); }
}
function tickBolts() {
  const Q = X.storm;
  for (let i = bolts.length - 1; i >= 0; i--) {
    const b = bolts[i]; b.left--;
    if (b.left % 3 === 0) for (let j = 0; j < 3; j++) { const a = Math.random() * 6.28; puff(b.dim, "minecraft:electric_spark_particle", add(b.at, Math.cos(a) * Q.range, 0.2, Math.sin(a) * Q.range)); }
    if (b.left > 0) continue;
    bolts.splice(i, 1);
    for (let y = 0; y < 16; y += 0.7) puff(b.dim, "minecraft:endrod", add(b.at, 0, y, 0));
    b.dim.playSound("ambient.weather.lightning.impact", b.at, { volume: 2 });
    for (const p of playersNear(b.dim, b.at, Q.range)) p.applyDamage(Q.damage, { cause: EntityDamageCause.lightning });
  }
}
function auras() {
  for (const e of all("wl_boss")) if (alive(e)) attempt(() => {
    const at = e.location, dim = e.dimension, on = t => e.hasTag("wl.t_" + t);
    if (on("burning")) { for (let i = 0; i < 5; i++) puff(dim, "minecraft:basic_flame_particle", add(at, Math.random() * 1.6 - 0.8, Math.random() * 3, Math.random() * 1.6 - 0.8)); for (const p of playersNear(dim, at, A.range)) p.applyDamage(A.fire, { cause: EntityDamageCause.fire }); }
    if (on("poison")) { for (let i = 0; i < 4; i++) puff(dim, "minecraft:villager_happy", add(at, Math.random() * 1.6 - 0.8, Math.random() * 3, Math.random() * 1.6 - 0.8)); for (const p of playersNear(dim, at, A.range)) p.addEffect("poison", A.poison, { amplifier: 0 }); }
    if (on("healing")) { const h = e.getComponent("minecraft:health"); h.setCurrentValue(Math.min(h.effectiveMax, h.currentValue + h.effectiveMax * A.heal / 100)); puff(dim, "minecraft:heart_particle", add(at, 0, 3.4, 0)); }
    if (on("leader") && system.currentTick % (A.pack * 20) < 20 && playersNear(dim, at, 40).length) { dim.playSound("wl.horde", at, { volume: 1, pitch: 1.2 }); for (const [x, z] of [[2, 0], [-2, 0], [0, 2]]) child(dim, add(at, x, 0.2, z), "runner"); }
  });
}

// ---- what is left of them ----
function died(e) {
  const kind = kindOf(e), b = BOSSES[kind], at = add(e.location, 0, 1, 0), dim = e.dimension, rank = e.getDynamicProperty("wl:rank") ?? 0, out = contents("boss");
  for (let n = Math.min(K.extra, Math.floor(rank / K.loot)) + Math.floor(b.souls / 5); n > 0; n--) out.push(...contents("boss_one"));
  if (Math.random() * 100 < b.found) out.push(...contents("boss_gun"));
  if (Math.random() * 100 < b.heart) out.push(new ItemStack("wl:dead_heart"));
  for (const it of out) attempt(() => dim.spawnItem(it, at));
  for (const p of dim.getPlayers({ location: at, maxDistance: 64 })) { if (fair(p)) { gain(p, "gunplay", b.souls * Math.floor(FOES.BOSS_XP / 3)); p.addExperience(200); } p.playSound("mob.enderdragon.death", { volume: 0.7, pitch: 1.4 }); }
  for (const p of dim.getPlayers({ location: at, maxDistance: 200 })) p.sendMessage(`§6${b.name} is dead.`);
  puff(dim, "minecraft:huge_explosion_emitter", at); for (let i = 0; i < 20; i++) puff(dim, "minecraft:soul_particle", add(at, Math.random() * 2 - 1, Math.random() * 2, Math.random() * 2 - 1));
  busy.delete(e.id); minds.delete(e.id);
}

// ---- the Soul Altar ----
const rites = new Map();
const bar = (p, text) => p.onScreenDisplay.setActionBar(text);
export async function openAltar(p, block) {
  const at = block.location, n = count(p, "soul"), kinds = Object.entries(BOSSES);
  const form = new ActionFormData().title("Soul Altar").body(`§7You carry §b${n} Human Souls§7. Bandits carry them. Raiders sometimes do too.\n\nBosses summoned so far: §c${summoned()}§7. Every one makes the next one harder, and what it leaves behind better.\n`);
  for (const [, b] of kinds) form.button(`§4${b.name}: ${b.souls} Souls\n§8${b.tell}`);
  const r = await form.show(p);
  if (r.canceled || !p.isValid || dist(p.location, at) > 9 || block.typeId !== "wl:altar") return;
  summon(p, block, kinds[r.selection][0]);
}
export function summon(p, block, kind) {
  const b = BOSSES[kind], dim = block.dimension, at = block.location;
  if (world.getDifficulty() === "Peaceful") return bar(p, "§eNothing answers on Peaceful");
  if (rites.size || dim.getEntities({ location: at, maxDistance: 100, families: ["wl_boss"], tags: ["wl.called"] }).length) return bar(p, "§eOne at a time");
  if (fair(p)) { if (count(p, "soul") < b.souls) return bar(p, `§cYou need ${b.souls} Human Souls`); take(p, "soul", b.souls); }
  for (const q of dim.getPlayers({ location: at, maxDistance: 100 })) q.sendMessage(`§4§l${b.name} is coming.`);
  dim.playSound("block.end_portal.spawn", at, { volume: 3, pitch: 0.6 });
  const id = system.runInterval(() => { for (let i = 0; i < 4; i++) { puff(dim, "minecraft:blue_flame_particle", add(at, Math.random(), 1.2, Math.random())); puff(dim, "minecraft:soul_particle", add(at, Math.random() * 4 - 1.5, 1 + Math.random(), Math.random() * 4 - 1.5)); } }, 2);
  rites.set(id, kind);
  system.runTimeout(() => {
    system.clearRun(id); rites.delete(id);
    attempt(() => {
      const c = add(at, 0.5, 1, 0.5), to = [[0, 3], [3, 0], [-3, 0], [0, -3]].map(([x, z]) => [0, -1].map(y => add(c, x, y, z)).filter(s => [0, 1, 2].every(i => free(dim, add(s, 0, i, 0)))).pop()).find(Boolean) ?? c;
      const e = spawnBoss(kind, dim, to); e.addTag("wl.called"); hunt(e, RULES.chase * 4);
      world.setDynamicProperty("wl:summoned", summoned() + 1);
    });
  }, 80);
}

// ---- a Dead Heart: more health for good ----
const hearts = p => p.getDynamicProperty("wl:hearts") ?? 0;
const beat = p => { const n = hearts(p); if (n && p.getEffect("health_boost")?.amplifier !== n - 1) p.addEffect("health_boost", 20000000, { amplifier: n - 1, showParticles: false }); };
export function eatHeart(p) {
  if (hearts(p) >= HEART.most) { give(p, "dead_heart", 1); return bar(p, `§eYour body takes no more than ${HEART.most}`); }
  p.setDynamicProperty("wl:hearts", hearts(p) + 1); beat(p);
  system.runTimeout(() => attempt(() => p.getComponent("minecraft:health").resetToMaxValue()), 1);
  p.dimension.playSound("mob.warden.heartbeat", p.location, { volume: 2 }); bar(p, "§cTwo more hearts, for good");
}

export function startBosses() {
  system.runInterval(() => { for (const [id, q] of busy) { try { tickBusy(id, q); } catch { busy.delete(id); stop(q.e, false); } } attempt(tickBolts); }, 1);
  system.runInterval(() => { attempt(auras); for (const p of world.getAllPlayers()) attempt(() => beat(p)); }, 20);
  world.afterEvents.entityDie.subscribe(({ deadEntity: e }) => attempt(() => { if (BOSSES[e.typeId.slice(3)]) died(e); }));
  world.afterEvents.itemCompleteUse.subscribe(({ source, itemStack }) => { if (itemStack.typeId === "wl:dead_heart") attempt(() => eatHeart(source)); });
}
