import { EntityDamageCause, ItemStack, system, world } from "@minecraft/server";
import { CAR_RULES, DEVICES, FOES, MOBS, POWER, RULES } from "./config.js";
import { damageCar } from "./cars.js";
import { hurt } from "./guns.js";
import { withHorde } from "./beasts.js";
import { hitBarricade, stepOnTraps, wired } from "./defense.js";
import { expel, safe } from "./havens.js";
import { alarmed } from "./power.js";
import { all, due, fair, playersNear } from "./roster.js";
import { quiet } from "./skills.js";
import { bossThink } from "./boss.js";
import { roper, startRope, swimmer } from "./rope.js";
import { blocked, wall } from "./util.js";

// Zombies think twice a second. They only break blocks while they are after a player and stuck.
const mind = new Map();        // entity id -> what it remembers
const cracks = new Map();      // damaged blocks, forgotten after 10 seconds
const shots = [], pools = [];
const attempt = (f, fallback) => { try { return f(); } catch { return fallback; } };
const roll = (a, b) => a + Math.floor(Math.random() * (b - a + 1));
const add = (a, x, y, z) => ({ x: a.x + x, y: a.y + y, z: a.z + z });
const dist = (a, b) => Math.hypot(a.x - b.x, a.y - b.y, a.z - b.z);

// ---- blocks ----
const HOLDS = /^minecraft:(obsidian|bedrock|barrier|allow|deny|border_block|invisible_bedrock|.*command_block|structure_block|structure_void|jigsaw|end_portal.*|end_gateway|portal|light_block.*|moving_block|reinforced_deepslate|unknown)$/;
const THROUGH = /torch|_carpet$|sapling|flower|tulip|orchid|allium|bluet|daisy|lily|dandelion|poppy|grass$|^minecraft:.*(fern|vine|ladder|rail|button|pressure_plate|sign|banner|redstone_wire|trip_wire|tripwire_hook|web|lever|reeds|_mushroom|snow_layer|deadbush|seagrass|kelp|fire|crop|wheat|carrots|potatoes|beetroot|_roots$|sprouts)$/;
const SOFT = /leaves|wool$|glass|^minecraft:(.*ice|iron_bars|hay_block|.*bed|snow|sponge|scaffolding|cactus|melon_block|.*pumpkin|glowstone|sea_lantern|slime|honey_block|bamboo)$/;
const HARD = /deepslate|^minecraft:(iron_block|iron_door|iron_trapdoor|.*anvil|ancient_debris|netherite_block|diamond_block|emerald_block|gold_block|.*copper(_block)?)$/;
export const passable = b => b.isAir || b.isLiquid || !!DEVICES[b.typeId]?.floor || b.typeId === "wl:tripwire" || b.typeId === "wl:gate" && b.permutation.getState("wl:on") === 1 || THROUGH.test(b.typeId);
const toughness = b => RULES.tough[HARD.test(b.typeId) || b.hasTag("minecraft:iron_tier_destructible") || b.hasTag("minecraft:diamond_tier_destructible") ? "hard" : SOFT.test(b.typeId) ? "soft"
  : b.hasTag("minecraft:is_axe_item_destructible") || b.hasTag("minecraft:is_shovel_item_destructible") || b.hasTag("wood") || b.hasTag("dirt") || b.hasTag("sand") ? "wood" : "stone"];

/** Hits the block at a place. Returns true if there was something to hit. */
function dig(dim, at, power) {
  const b = attempt(() => dim.getBlock(at));
  if (!b || passable(b) || HOLDS.test(b.typeId) || wired(b) || safe(dim, at)) return false;
  const c = b.center(), l = b.location, wood = DEVICES[b.typeId];
  dim.playSound("mob.zombie.wood", c, { volume: 0.5, pitch: 0.8 });
  if (wood) { hitBarricade(b, power); return true; }
  const key = `${dim.id},${l.x},${l.y},${l.z}`, crack = cracks.get(key)?.type === b.typeId ? cracks.get(key) : { type: b.typeId, damage: 0 };
  crack.damage += power;
  crack.at = system.currentTick;
  if (crack.damage < toughness(b)) {
    cracks.set(key, crack);
    attempt(() => dim.spawnParticle("minecraft:basic_smoke_particle", c));
    return true;
  }
  cracks.delete(key);
  dim.runCommand(`setblock ${l.x} ${l.y} ${l.z} air destroy`);
  return true;
}

export const digAt = dig;
const big = e => e.typeId === "wl:tank" || !!FOES.BOSSES[e.typeId.slice(3)];

/** Works out which block is in the way: up, down or straight on, then a little to each side. */
function digWay(e, prey, power) {
  const a = e.location, b = prey.location, dim = e.dimension, tank = big(e), yaw = Math.atan2(b.z - a.z, b.x - a.x), reach = tank ? 1.1 : 0.9;
  const at = (turn, up, r = reach) => add(a, Math.cos(yaw + turn) * r, up + 0.1, Math.sin(yaw + turn) * r);
  const spots = [];
  if (b.y - a.y >= 1.5) spots.push(at(0, 2, 0), at(0, 2), at(0, 1));
  if (b.y - a.y <= -1.5 && Math.hypot(b.x - a.x, b.z - a.z) < 1.6) spots.push(add(a, 0, -0.5, 0));
  for (const turn of [0, 0.87, -0.87]) for (const up of tank ? [3, 2, 1, 0] : [1, 0]) spots.push(at(turn, up));
  if (e.typeId === "wl:bomber") return spots.some(s => { const k = attempt(() => dim.getBlock(s)); return k && !passable(k) && !HOLDS.test(k.typeId) && !wired(k); }) && light(e);
  return spots.some(s => dig(dim, s, power));
}

// ---- special moves ----
export function sees(e, p) {
  return !blocked(e.dimension, e.getHeadLocation(), p.getHeadLocation());
}

export const launchAt = (e, p, kind, turn) => launch(e, p, kind, turn);
function launch(e, p, kind, turn = 0) {
  const from = add(e.getHeadLocation(), 0, -0.3, 0), to = kind === "wl:spit" ? p.location : p.getHeadLocation(), d = dist(from, to);
  const it = e.dimension.spawnEntity(kind, from);
  shots.push({ it, kind, dim: e.dimension, at: from, dir: { x: ((to.x - from.x) * Math.cos(turn) - (to.z - from.z) * Math.sin(turn)) / d, y: (to.y - from.y) / d, z: ((to.x - from.x) * Math.sin(turn) + (to.z - from.z) * Math.cos(turn)) / d }, left: 44 });
}

function flyShots() {
  for (let i = shots.length - 1; i >= 0; i--) {
    const s = shots[i], next = add(s.at, s.dir.x * 0.9, s.dir.y * 0.9, s.dir.z * 0.9);
    const stop = wall(s.dim, s.at, s.dir, 0.9);
    if (--s.left > 0 && !stop && !playersNear(s.dim, add(next, 0, -0.9, 0), 1.3).length) { s.at = next; attempt(() => s.it.teleport(next)); continue; }
    shots.splice(i, 1);
    attempt(() => s.it.remove());
    if (s.kind === "wl:spit") {
      s.dim.playSound("mob.slime.small", s.at, { volume: 1, pitch: 0.7 });
      let at = s.at;
      for (let n = 0; n < 6 && attempt(() => passable(s.dim.getBlock(add(at, 0, -0.6, 0))), false); n++) at = add(at, 0, -1, 0);
      at = { x: at.x, y: Math.floor(at.y - 0.6) + 1, z: at.z };
      pools.push({ it: attempt(() => s.dim.spawnEntity("wl:pool", at)), dim: s.dim, at, left: 12 });
    } else {
      s.dim.playSound("random.explode", s.at, { volume: 0.6, pitch: 1.5 });
      attempt(() => s.dim.spawnParticle("minecraft:large_explosion", s.at));
      for (const p of playersNear(s.dim, add(next, 0, -0.9, 0), 2)) p.applyDamage(RULES.rock.damage, { cause: EntityDamageCause.fallingBlock });
      if (stop && world.gameRules.mobGriefing) dig(s.dim, stop.block.location, RULES.rock.dig);
    }
  }
}

function burnPools() {
  for (let i = pools.length - 1; i >= 0; i--) {
    const a = pools[i];
    if (--a.left <= 0) { attempt(() => a.it.remove()); pools.splice(i, 1); continue; }
    for (const p of playersNear(a.dim, a.at, 2.6)) p.applyDamage(RULES.spit.damage, { cause: EntityDamageCause.contact });
  }
}

function light(e) {
  const m = mind.get(e.id);
  if (!m || m.fuse) return true;
  m.fuse = true;
  e.dimension.playSound("random.fuse", e.location, { volume: 1.5, pitch: 0.7 });
  system.runTimeout(() => {
    if (!e.isValid || !(e.getComponent("minecraft:health")?.currentValue > 0)) return;
    const at = e.location, dim = e.dimension;
    if (world.gameRules.mobGriefing) for (let x = -1; x <= 1; x++) for (let y = -1; y <= 2; y++) for (let z = -1; z <= 1; z++) dig(dim, add(at, x, y + 0.1, z), RULES.blast.dig);
    e.kill();          // dying is what sets off the blast
  }, 18);
  return true;
}

function blast(dim, at) {
  attempt(() => dim.spawnParticle("minecraft:huge_explosion_emitter", add(at, 0, 1, 0)));
  dim.playSound("random.explode", at, { volume: 3, pitch: 0.9 });
  for (const p of playersNear(dim, at, 4.5)) p.applyDamage(dist(p.location, at) < 2.8 ? RULES.blast.near : RULES.blast.far, { cause: EntityDamageCause.entityExplosion });
  for (const e of dim.getEntities({ location: at, maxDistance: 4, families: ["monster"] })) attempt(() => { if (e.getComponent("minecraft:health").currentValue > 0) hurt(e, RULES.blast.mobs); });
  for (const c of dim.getEntities({ location: at, maxDistance: 4, families: ["wl_car"] })) attempt(() => damageCar(c, CAR_RULES.hits.blast));
}

const MOVES = {
  "wl:spitter": (e, p, m, d) => { const r = RULES.spit; if (m.wait <= 0 && d >= r.low && d <= r.high && sees(e, p)) { m.wait = r.wait; e.dimension.playSound("mob.llama.spit", e.location, { volume: 1.5, pitch: 0.6 }); launch(e, p, "wl:spit"); } },
  "wl:tank": (e, p, m, d) => { const r = RULES.rock; if (m.wait <= 0 && d >= r.low && d <= r.high && sees(e, p)) { m.wait = r.wait; e.dimension.playSound("mob.irongolem.throw", e.location, { volume: 1.5, pitch: 0.6 }); launch(e, p, "wl:rock"); } },
  "wl:roper": (e, p, m, d) => roper(e, p, m, d, sees, () => speedNow(e)),
  "wl:bomber": (e, p, m, d) => { if (d < 2.2) light(e); },
  "wl:screamer": (e, p, m, d) => {
    const r = RULES.scream;
    if (m.screaming) {
      attempt(() => e.dimension.spawnParticle("minecraft:sonic_explosion", e.getHeadLocation()));
      if (m.wait > 0) return;
      m.screaming = false;
      m.wait = r.wait;
      for (const z of e.dimension.getEntities({ location: e.location, maxDistance: 48, families: ["wl_undead"] })) hunt(z, RULES.chase);
      gather(p, r.calls, 16);
    } else if (m.wait <= 0 && d <= r.range) {
      m.screaming = true;
      m.wait = r.windup;
      e.dimension.playSound("wl.scream", e.location, { volume: 3 });
      e.addEffect("slowness", 60, { amplifier: 6, showParticles: false });
    }
  },
};

// ---- after dark: faster, they see farther, and more of the special kinds ----
let dark = false, said = "";
export const night = () => dark;
/** A zombie that is not after anybody. */
export const unaware = e => !!MOBS[e.typeId] && !mind.get(e.id)?.hunting && !attempt(() => e.target);
const changed = new Map();                                                 // zombies that know what time it is: entity id -> dark or not
// ---- sleepwalkers see and hear nothing. A light or a blow wakes them ----
const AWAKE = "wl.awake";
export const asleep = e => e.typeId === "wl:sleeper" && !e.hasTag(AWAKE);
export function wake(e) {
  if (!asleep(e)) return;
  e.addTag(AWAKE);
  attempt(() => e.triggerEvent("wl:wake"));
  e.getComponent("minecraft:movement").setCurrentValue(speedNow(e));
  changed.set(e.id, dark);
  e.dimension.playSound("mob.zombie_villager.say", e.location, { volume: 1.5, pitch: 0.6 });
  attempt(() => e.dimension.spawnParticle("minecraft:villager_angry", add(e.location, 0, 1.9, 0)));
  if (playersNear(e.dimension, e.location, RULES.awake.near * 2).length) hunt(e, RULES.chase * 3); else calm(e);
}
// ---- riot zombies: bullets from the front hit the shield, unless something stuns them ----
export function shielded(e, dir) {
  if (e.typeId !== "wl:riot" || attempt(() => e.getEffect("slowness")?.amplifier) === RULES.shield.stun) return false;
  const y = e.getRotation().y * Math.PI / 180, flat = Math.hypot(dir.x, dir.z) || 1;
  return (Math.sin(y) * dir.x - Math.cos(y) * dir.z) / flat >= Math.cos(RULES.shield.front * Math.PI / 180);
}
export function shock(e) {
  attempt(() => e.addEffect("slowness", RULES.shield.time, { amplifier: big(e) ? 1 : RULES.shield.stun, showParticles: false }));
  attempt(() => e.dimension.spawnParticle("minecraft:critical_hit_emitter", add(e.location, 0, 1, 0)));
  attempt(() => e.dimension.playSound("wl.zap", e.location, { volume: 0.7 }));
}
const speedNow = e => (e.typeId === "wl:sleeper" && !asleep(e) ? RULES.awake.speed : MOBS[e.typeId].speed) * (dark ? 1 + RULES.night.speed / 100 : 1) * (e.hasTag("wl.t_fast") ? 1 + FOES.AURA.fast / 100 : 1);
const calm = e => e.triggerEvent(dark ? "wl:calm_down_night" : "wl:calm_down");
export function clockwork() {
  const N = RULES.night, t = world.getTimeOfDay(), part = t >= N.start && t < N.end ? "night" : t >= N.dusk && t < N.start ? "dusk" : "day";
  dark = part === "night";
  if (part !== said) {
    // nothing is said when the world starts, or in peaceful
    if (said && world.getDifficulty() !== "Peaceful") for (const p of world.getDimension("overworld").getPlayers()) {
      if (part === "dusk") p.sendMessage("§6The sun is going down. Get inside.");
      if (part === "night") { p.sendMessage("§4Night. They are faster now, and they see farther."); p.playSound("wl.horde", { volume: 0.4, pitch: 0.8 }); }
      if (part === "day" && said === "night") p.sendMessage("§eMorning. They slow down.");
    }
    said = part;
  }
  for (const e of all("wl_undead")) if (changed.get(e.id) !== dark) attempt(() => {
    if (asleep(e) || mind.get(e.id)?.roping) return;         // a Roper with somebody on its rope stands still. Its turn comes when the rope is off
    e.getComponent("minecraft:movement").setCurrentValue(speedNow(e));
    if (!mind.get(e.id)?.hunting) calm(e);
    changed.set(e.id, dark);
  });
}

// ---- thinking ----
export function hunt(e, time) {
  if (asleep(e)) return;
  const m = mind.get(e.id) ?? { chase: 0, wait: 0, at: e.location };
  mind.set(e.id, m);
  if (!m.hunting) { m.hunting = true; if (!m.lured) attempt(() => e.triggerEvent("wl:hunt")); }
  m.chase = Math.max(m.chase, time);
}
/** Something that beeps is more interesting than anybody around, for so many ticks. */
export function lure(e, time) {
  if (asleep(e) || !MOBS[e.typeId]) return;
  const m = mind.get(e.id) ?? { chase: 0, wait: 0, at: e.location };
  mind.set(e.id, m);
  if (!m.lured) attempt(() => e.triggerEvent("wl:lure"));
  attempt(() => e.addEffect("speed", 20, { amplifier: 1, showParticles: false }));
  m.lured = system.currentTick + time + 5;
}

function think(e) {
  let m = mind.get(e.id);
  if (!m) mind.set(e.id, m = { chase: 0, wait: 0, at: e.location });
  m.seen = system.currentTick;
  if (asleep(e)) return;
  if (m.lured) {
    if (m.lured > m.seen) return;
    m.lured = 0;
    if (m.hunting) attempt(() => e.triggerEvent("wl:hunt")); else calm(e);
  }
  if (m.wait > 0) m.wait--;
  if (m.chase > 0 && --m.chase === 0) { m.hunting = false; calm(e); return; }
  const reach = RULES.night.sight[+dark], target = playersNear(e.dimension, e.location, m.hunting ? 64 : reach).find(p => m.hunting || dist(e.location, p.location) <= reach * (1 - quiet(p)));
  if (!target) return;
  // seeing its player keeps it going. That is checked every 5 seconds, so hiding long enough works
  if (m.chase <= RULES.chase - 10 && sees(e, target)) hunt(e, RULES.chase);
  if (m.chase <= 0) return;
  const here = e.location, d = dist(here, target.location);
  swimmer(e, target);
  if (FOES.BOSSES[e.typeId.slice(3)]) bossThink(e, target, m, d);
  MOVES[e.typeId]?.(e, target, m, d);
  if (dist(here, m.at) < 0.35 && world.gameRules.mobGriefing && !e.hasTag("wl.tread")) digWay(e, target, MOBS[e.typeId].dig);
  m.at = here;
}

/** Every tick a tenth of the zombies think and check for traps. */
function some() {
  for (const e of due("monster")) attempt(() => { if (!expel(e)) stepOnTraps(e); });
  for (const e of due("wl_undead")) attempt(() => think(e));
}

function half() {
  burnPools();
  const now = system.currentTick;
  if (now % 200 < 10) {
    for (const [k, c] of cracks) if (now - c.at > 200) cracks.delete(k);
    for (const [k, m] of mind) if (now - (m.seen ?? now) > 1200) { mind.delete(k); changed.delete(k); }
  }
}

// ---- hordes ----
export const MADE = "wl.made";     // brought in on purpose, so nothing else takes its place at night
export function randomKind() {
  let n = roll(dark ? RULES.night.kinds + 1 : 1, 1000);
  for (const [id, m] of Object.entries(MOBS)) if ((n -= m.weight) <= 0) return id;
}

// With a simulation distance of 4 the game removes monsters more than 44 blocks away at once, so nobody may arrive further out than this
const REACH = 42;

/** How many more zombies fit, here and in the whole world, before it gets too much for the server. */
let made = { at: -1, n: 0 };              // who came this very moment is not on the lists yet
export const room = (dim, at) => Math.min(RULES.limit.near - (at ? all("wl_undead").filter(e => e.dimension.id === dim.id && dist(e.location, at) < 64).length : 0), RULES.limit.all - all("wl_undead").length) - (made.at === system.currentTick ? made.n : 0);

/** Brings n zombies in from a random side and points them at the player. Returns how many found ground to stand on. */
export function gather(p, n, far, calm = false) {
  const a = Math.random() * Math.PI * 2, me = p.location, dim = p.dimension;
  let came = 0;
  n = Math.min(n, room(dim, me));
  for (let i = 0; i < n; i++) attempt(() => {
    let top;
    for (let r = Math.min(far, REACH - 8); r >= 10; r -= 4) {                        // closer if hills or valleys put it out of reach
      const x = me.x + Math.cos(a) * r + Math.random() * 14 - 7, z = me.z + Math.sin(a) * r + Math.random() * 14 - 7;
      top = dim.getTopmostBlock({ x: Math.floor(x), z: Math.floor(z) });
      if (top && !top.isLiquid && dist(top.location, me) < REACH) break;
      top = undefined;
    }
    if (!top) return;
    const kind = randomKind(), e = dim.spawnEntity(kind === "wl:sleeper" ? "wl:walker" : kind, {            // nobody walks in a horde asleep
      x: top.location.x + 0.5, y: top.location.y + 1, z: top.location.z + 0.5 });
    e.addTag(MADE);
    came++;
    if (made.at !== system.currentTick) made = { at: system.currentTick, n: 0 };
    made.n++;
    if (!calm) system.runTimeout(() => attempt(() => hunt(e, RULES.chase * 2)), 2);
  });
  return came;
}

export function startHorde(p) {
  // alone or with friends: everybody close by brings a few more
  const H = RULES.horde, friends = p.dimension.getPlayers({ location: p.location, maxDistance: H.near }).filter(fair).length - 1;
  const came = gather(p, Math.floor((roll(...H.size) + Math.max(0, friends) * H.friend) * (dark ? 1 + RULES.night.horde / 100 : 1)), H.distance);
  if (came) withHorde(p);
  if (came) for (const q of p.dimension.getPlayers({ location: p.location, maxDistance: 80 })) { q.playSound("wl.horde"); q.sendMessage("§4You hear a horde coming."); }
  return came;
}

/** An alarm with power hears them early. */
export function bringHorde(p) {
  if (!alarmed(p)) return startHorde(p);
  for (const q of p.dimension.getPlayers({ location: p.location, maxDistance: 80 })) q.sendMessage(`§cThe alarm! A horde will be here in ${POWER.alarm.lead} seconds.`);
  system.runTimeout(() => attempt(() => alarmed(p)), POWER.alarm.lead * 10);
  system.runTimeout(() => attempt(() => { if (fair(p) && !safe(p.dimension, p.location) && p.getComponent("minecraft:health").currentValue > 0) startHorde(p); }), POWER.alarm.lead * 20);
}

/** A few wander about by day too. They don't know where anybody is. */
let wait = RULES.day.every;
export function stroll(p) {
  const D = RULES.day;
  return all("wl_undead").filter(e => e.dimension.id === p.dimension.id && dist(e.location, p.location) < D.near).length < D.most ? gather(p, roll(...D.size), D.distance, true) : 0;
}
function daytime() {
  if (dark || --wait > 0) return;
  wait = RULES.day.every;
  if (world.getDifficulty() === "Peaceful" || !world.gameRules.doMobSpawning) return;
  for (const p of world.getDimension("overworld").getPlayers()) if (fair(p) && !safe(p.dimension, p.location)) attempt(() => stroll(p));
}

export function second() {
  const targets = world.getDimension("overworld").getPlayers().filter(p => fair(p) && !safe(p.dimension, p.location));
  if (!targets.length || world.getDifficulty() === "Peaceful") return;
  const left = (world.getDynamicProperty("wl:horde") ?? roll(RULES.horde.low, RULES.horde.high)) - 1;
  world.setDynamicProperty("wl:horde", left > 0 ? left : roll(RULES.horde.low, RULES.horde.high));
  if (left > 0) return;
  // one horde for every few players, but never two at the same base
  const picked = [];
  for (let n = Math.ceil(targets.length / RULES.horde.share); n > 0 && targets.length; n--) {
    const [p] = targets.splice(roll(0, targets.length - 1), 1);
    if (picked.some(at => dist(at, p.location) < RULES.horde.near)) { n++; continue; }
    picked.push(p.location);
    if (bringHorde(p) === 0) world.setDynamicProperty("wl:horde", 60);          // deep down or high up: it tries again in a minute
  }
}

export function startUndead() {
  // acid and rocks from before the place was closed
  world.afterEvents.entityLoad.subscribe(({ entity: e }) => { if (["wl:pool", "wl:spit", "wl:rock"].includes(attempt(() => e.typeId))) system.run(() => attempt(() => { if (![...shots, ...pools].some(s => s.it?.id === e.id)) e.remove(); })); });
  system.runInterval(some, 1);
  system.runInterval(half, 10);
  system.runInterval(flyShots, 1);
  startRope(passable, sees);
  system.runInterval(() => { attempt(clockwork); attempt(second); attempt(daytime); }, 20);
  // walkers that turn up by themselves after dark: some are of the special kinds instead
  world.afterEvents.entitySpawn.subscribe(({ entity: e, cause }) => {
    if (!dark || cause !== "Spawned" || attempt(() => e.typeId) !== "wl:walker" || e.hasTag(MADE) || Math.random() * MOBS["wl:walker"].weight >= RULES.night.kinds) return;
    const kind = randomKind();
    if (kind !== "wl:walker") attempt(() => { e.dimension.spawnEntity(kind, e.location); e.remove(); });
  });
  world.afterEvents.entitySpawn.subscribe(({ entity }) => attempt(() => { if (entity.typeId === "wl:tank") entity.dimension.playSound("wl.roar", entity.location, { volume: 3 }); }));
  world.afterEvents.entityHurt.subscribe(({ hurtEntity: e }) => attempt(() => { if (e.isValid && e.getComponent("minecraft:health").currentValue > 0) wake(e); }), { entityTypes: ["wl:sleeper"] });
  world.afterEvents.entityDie.subscribe(({ deadEntity: e }) => {
    const m = attempt(() => MOBS[e.typeId]);
    if (!m) return;
    const at = e.location, dim = e.dimension;
    mind.delete(e.id);
    changed.delete(e.id);
    if (e.typeId === "wl:bomber") blast(dim, at);
    if (world.gameRules.doMobLoot) for (const l of m.loot) if (Math.random() < l.chance) dim.spawnItem(new ItemStack(l.item, roll(l.min, l.max)), at);
  });
}
