import { ItemStack, system, world } from "@minecraft/server";
import { hurt } from "./guns.js";
import { DEVICES, POWER, RULES, SKILL_RULES } from "./config.js";
import { all, playersNear } from "./roster.js";
import { gain, lucky } from "./skills.js";
import { hunt, unaware } from "./undead.js";
import { count, give, take } from "./util.js";

// Every machine is a point, every cable joins two of them. Once a second each network adds up what is made and what is used.
const nodes = new Map();       // "dimension,x,y,z" -> { key, dim, at, k, on, fuel, store, dry, cables }
const cables = new Map();      // number -> { id, a, b, bites }
const attempt = (f, fallback) => { try { return f(); } catch { return fallback; } };
const hand = p => p.getComponent("minecraft:equippable")?.getEquipment("Mainhand")?.typeId;
const say = (p, text) => p.onScreenDisplay.setActionBar(text);
const DIRS = { x: [[1, 0, 0], [-1, 0, 0]], y: [[0, 1, 0], [0, -1, 0]], z: [[0, 0, 1], [0, 0, -1]] };
const spot = (dim, l) => `${dim.id ?? dim},${Math.floor(l.x)},${Math.floor(l.y)},${Math.floor(l.z)}`;
const spec = k => k === "turret" ? POWER.turret : POWER.machines[k];
const middle = (n, up = 0.5) => ({ x: n.at.x + 0.5, y: n.at.y + up, z: n.at.z + 0.5 });
const from = new Map();        // player id -> the machine they are running a cable from
let next = 1, ready = false;

// ---- saved in the world, one entry for each machine and cable ----
const keep = n => world.setDynamicProperty(`wl:pn:${n.key}`, JSON.stringify([n.k, +n.on, n.fuel, Math.round(n.store), +n.dry]));
export function load() {
  for (const id of world.getDynamicPropertyIds()) {
    if (id.startsWith("wl:pn:")) attempt(() => { const [k, on, fuel, store, dry] = JSON.parse(world.getDynamicProperty(id)); add(id.slice(6), k, { on: !!on, fuel, store, dry: !!dry }); });
  }
  for (const id of world.getDynamicPropertyIds()) {
    if (id.startsWith("wl:pc:")) attempt(() => { const [a, b, bites] = JSON.parse(world.getDynamicProperty(id)); tie(+id.slice(6), a, b, bites); });
  }
  ready = true;
}
function add(key, k, rest = {}) {
  const [dim, x, y, z] = key.split(","), n = { key, dim, at: { x: +x, y: +y, z: +z }, k, on: k === "switch" || k === "pole", fuel: 0, store: 0, dry: false, cables: new Set(), ...rest };
  nodes.set(key, n);
  return n;
}
function tie(id, a, b, bites) {
  if (!nodes.has(a) || !nodes.has(b)) return world.setDynamicProperty(`wl:pc:${id}`, undefined);
  const c = { id, a, b, bites };
  cables.set(id, c);
  nodes.get(a).cables.add(c);
  nodes.get(b).cables.add(c);
  next = Math.max(next, id + 1);
  return c;
}

/** The machine in this block. One that is not known yet, like in a copied structure, joins now. */
export function machineAt(block) {
  const k = block?.typeId.slice(3), key = block && spot(block.dimension, block.location);
  if (!block?.typeId.startsWith("wl:") || !POWER.machines[k]) return;
  let n = nodes.get(key);
  if (n && n.k !== k) { gone(n); n = undefined; }
  if (!n) { n = add(key, k); keep(n); show(n, block); }
  return n;
}

// ---- how it looks ----
const blockOf = n => attempt(() => world.getDimension(n.dim).getBlock(n.at));
function show(n, block = blockOf(n)) {
  if (n.k === "turret" || !block || block.typeId !== `wl:${n.k}` || block.permutation.getState("wl:on") === +n.on) return;
  block.setPermutation(block.permutation.withState("wl:on", +n.on));
}
function turn(n, on) { if (n.on !== on) { n.on = on; show(n); keep(n); } }

// ---- cables ----
export const height = n => spec(n.k).hook;
/** Where a cable is, part = 0 to 1 along the way. It hangs through a little. */
function shape(c) {
  const a = nodes.get(c.a), b = nodes.get(c.b), from = middle(a, height(a)), to = middle(b, height(b)), dx = to.x - from.x, dy = to.y - from.y, dz = to.z - from.z;
  const wide = Math.max(Math.abs(dx), Math.abs(dz)) + 0.4 * Math.min(Math.abs(dx), Math.abs(dz)), sag = wide * POWER.sag;
  return { from, dx, dy, dz, sag, at: t => ({ x: from.x + dx * t, y: from.y + dy * t - sag * 4 * t * (1 - t), z: from.z + dz * t }) };
}
function hang(c) {
  const dim = world.getDimension(nodes.get(c.a).dim), s = shape(c), e = dim.spawnEntity("wl:cable", { x: s.from.x + s.dx / 2, y: s.from.y + s.dy / 2, z: s.from.z + s.dz / 2 });
  e.setDynamicProperty("wl:id", c.id);
  e.setRotation({ x: 0, y: Math.atan2(-s.dx, s.dz) * 180 / Math.PI });
  e.setProperty("wl:far", Math.hypot(s.dx, s.dz));
  e.setProperty("wl:rise", s.dy);
  e.setProperty("wl:sag", s.sag);
  c.seen = system.currentTick;
}
function connect(a, b) {
  const c = tie(next, a.key, b.key, 0);
  world.setDynamicProperty(`wl:pc:${c.id}`, JSON.stringify([c.a, c.b, 0]));
  hang(c);
}
function cut(c) {
  cables.delete(c.id);
  for (const k of [c.a, c.b]) nodes.get(k)?.cables.delete(c);
  world.setDynamicProperty(`wl:pc:${c.id}`, undefined);
  for (const e of all("wl_cable")) attempt(() => { if (e.getDynamicProperty("wl:id") === c.id) e.remove(); });
}
/** The machine is not there any more: its cables and whole cans of fuel drop. */
function gone(n) {
  const dim = world.getDimension(n.dim), at = middle(n), drop = (k, many) => attempt(() => dim.spawnItem(new ItemStack(`wl:${k}`, many), at));
  for (const c of [...n.cables]) { cut(c); drop("cable", 1); }
  if (n.fuel >= POWER.can) drop("fuel_can", Math.floor(n.fuel / POWER.can));
  nodes.delete(n.key);
  for (const [id, key] of from) if (key === n.key) from.delete(id);
  world.setDynamicProperty(`wl:pn:${n.key}`, undefined);
}

function runCable(p, n) {
  const a = nodes.get(from.get(p.id));
  if (!a || a.dim !== n.dim || Math.hypot(a.at.x - n.at.x, a.at.y - n.at.y, a.at.z - n.at.z) > 64) {
    from.set(p.id, n.key);
    p.playSound("random.click");
    return say(p, `§eNow tap what to connect it to. Up to ${POWER.reach} blocks away`);
  }
  if (a === n) { from.delete(p.id); return say(p, "§7Put the cable away"); }
  const old = [...n.cables].find(c => c.a === a.key || c.b === a.key);
  if (old) {
    from.delete(p.id);
    cut(old);
    give(p, "cable", 1);
    say(p, "§eCable taken down");
  } else if (Math.hypot(a.at.x - n.at.x, a.at.y - n.at.y, a.at.z - n.at.z) > POWER.reach) return say(p, `§cToo far. A cable reaches ${POWER.reach} blocks, use a pole`);
  else {
    from.delete(p.id);
    take(p, "cable", 1);
    connect(a, n);
    p.dimension.playSound("random.anvil_use", middle(n), { volume: 0.4, pitch: 1.8 });
    say(p, "§aConnected");
  }
  second(false);
}

// ---- adding it all up ----
const here = n => n.here;
/** Everything joined to this machine. An open switch belongs to the first side that finds it and lets nothing through. */
function reach(n, seen) {
  const net = [], todo = [n];
  seen.add(n);
  while (todo.length) {
    const m = todo.pop();
    net.push(m);
    if (m.k === "switch" && !m.on) continue;
    const near = [...m.cables].map(c => nodes.get(c.a === m.key ? c.b : c.a));
    if (m.k === "fence" || m.k === "pole") for (const [x, y, z] of m.k === "pole" ? DIRS.y : [...DIRS.x, ...DIRS.y, ...DIRS.z]) {
      const o = nodes.get(`${m.dim},${m.at.x + x},${m.at.y + y},${m.at.z + z}`);
      if (o?.k === m.k) near.push(o);
    }
    for (const o of near) if (o && here(o) && !seen.has(o)) { seen.add(o); todo.push(o); }
  }
  return net;
}
const sum = net => {
  const s = { make: 0, use: 0, store: 0, banks: 0, dry: false };
  for (const m of net) {
    if (m.k === "bank") { s.banks++; s.store += m.store; s.dry ||= m.dry; }
    else if (spec(m.k).make) s.make += m.on ? spec(m.k).make : 0;
    else s.use += spec(m.k).use;
  }
  return s;
};

const open = n => attempt(() => world.getDimension(n.dim).getTopmostBlock({ x: n.at.x, z: n.at.z })?.location.y === n.at.y, false);
function look(turrets) {
  for (const n of [...nodes.values()]) {
    const block = blockOf(n);
    n.here = !!block;
    if (!block) continue;
    if (n.k === "turret" ? turrets.has(n.key) : block.typeId === `wl:${n.k}`) { n.lost = 0; continue; }
    if (n.k !== "turret" || (n.lost = (n.lost ?? 0) + 1) > 2) gone(n);
  }
}
/** Once a second, and at once after somebody changed something. Only a real second uses fuel and moves charge. */
function second(real = true) {
  look(new Set(all("wl_turret").map(t => spot(t.dimension, t.location))));
  const time = world.getTimeOfDay(), day = time < RULES.night.dusk, beat = Math.floor(system.currentTick / 20);
  for (const n of nodes.values()) {
    if (!here(n)) continue;
    if (n.k === "solar") turn(n, n.dim === "minecraft:overworld" && day && open(n));
    if (real && n.k === "generator" && n.on) run(n, beat);
  }
  const seen = new Set();
  for (const n of nodes.values()) {
    if (!here(n) || seen.has(n)) continue;
    const net = reach(n, seen), s = sum(net), enough = s.make >= s.use;
    let on = enough;
    if (s.banks) {
      let store = s.store + (real ? s.make : 0), dry = s.dry;
      if (dry && !enough) { if (store >= POWER.back) dry = false; }
      else { if (real) store -= s.use; dry = store <= 0 && !enough; on = !dry; }
      const each = Math.max(0, Math.min(POWER.bank, store / s.banks));
      for (const m of net) if (m.k === "bank") { m.store = each; m.dry = dry; if (m.on !== each > 0) turn(m, each > 0); else if (real && beat % 10 === 0 && (s.make || s.use)) keep(m); }
    }
    on &&= s.make > 0 || s.banks > 0;
    for (const m of net) if (spec(m.k).use) turn(m, on);
  }
}
function run(n, beat) {
  const dim = world.getDimension(n.dim), at = middle(n, 1);
  if (--n.fuel <= 0) { n.fuel = 0; turn(n, false); dim.playSound("random.fizz", at); return; }
  dim.playSound("wl.engine", at, { volume: 0.8, pitch: 0.8 });
  attempt(() => dim.spawnParticle("minecraft:basic_smoke_particle", { x: at.x, y: at.y + 0.3, z: at.z }));
  if (beat % 10) return;
  keep(n);
  // loud: whoever hears it comes to look
  if (!playersNear(dim, at, 48).length) return;
  const N = POWER.noise, ears = dim.getEntities({ location: at, maxDistance: N.range, families: ["wl_undead"] }).filter(unaware);
  for (let i = 0; i < N.most && ears.length; i++) hunt(ears.splice(Math.floor(Math.random() * ears.length), 1)[0], RULES.chase * 3);
}

// ---- tapping a machine ----
function tell(p, n) {
  if (!n.here) return;
  const s = sum(reach(n, new Set())), own = n.k === "generator" ? (n.on ? `§aRunning§7, ` : n.fuel ? `§eOff§7, ` : "§cNo fuel   ") + (n.fuel ? `${Math.ceil(n.fuel / 60)} min of fuel   ` : "") : n.k === "switch" ? (n.on ? "§aOn   " : "§cOff   ") : "";
  const dark = s.make < s.use && (!s.banks || s.dry || s.store <= 0);
  say(p, `${own}§7Makes §f${s.make} W§7   needs ${dark ? "§c" : "§f"}${s.use} W${s.banks ? `§7   stored §f${Math.floor(s.store / s.banks / POWER.bank * 100)}%` : ""}${dark ? "   §cNot enough power" : ""}`);
}
function repair(p, block) {
  if (block.permutation.getState("wl:hurt") === 0) return say(p, "§eThis one is fine");
  if (!lucky(p, "keep_kit")) take(p, "repair_kit", 1);
  gain(p, "building", SKILL_RULES.xp.repair);
  block.setPermutation(block.permutation.withState("wl:hurt", 0));
  block.dimension.playSound("random.anvil_use", block.center(), { volume: 0.6, pitch: 1.3 });
  say(p, "§aRepaired");
}
/** A pole on a pole, or a fence on a fence: it goes on top. */
function stack(p, block) {
  let up = block;
  for (let i = 0; i < 8 && up?.typeId === block.typeId; i++) up = up.above();
  if (!up?.isAir) return say(p, "§eNo room up there");
  if (p.getGameMode() !== "Creative") take(p, block.typeId.slice(3), 1);
  up.setPermutation(block.permutation.withState("wl:hurt", 0).withState("wl:on", 0));
  up.dimension.playSound("dig.wood", up.center());
}

const used = new Map();
export function tapMachine(p, block) {
  // holding the button down counts once
  const last = used.get(p.id) ?? -99;
  used.set(p.id, system.currentTick);
  if (system.currentTick - last < 8) return;
  const n = machineAt(block), held = hand(p);
  if (!n) return;
  n.here = true;
  if (held === "wl:cable") return runCable(p, n);
  if (held === "wl:repair_kit") return repair(p, block);
  if (held === block.typeId && (n.k === "pole" || n.k === "fence")) return stack(p, block);
  if (n.k === "generator") {
    if (held === "wl:fuel_can") {
      if (POWER.tank - n.fuel < POWER.can / 2) return say(p, "§eThe tank is full");
      take(p, "fuel_can", 1);
      give(p, "empty_can", 1);
      n.fuel = Math.min(POWER.tank, n.fuel + POWER.can);
      p.dimension.playSound("bucket.empty_water", middle(n), { pitch: 0.8 });
      keep(n);
    } else if (n.on || n.fuel > 0) { turn(n, !n.on); p.dimension.playSound(n.on ? "random.click" : "random.fizz", middle(n)); }
  } else if (n.k === "switch") { turn(n, !n.on); p.dimension.playSound("random.click", middle(n), { pitch: n.on ? 1.2 : 0.8 }); }
  second(false);
  tell(p, n);
}
/** Somebody holds a cable at a turret. */
export function wireTurret(p, t) {
  const key = spot(t.dimension, t.location), n = nodes.get(key) ?? add(key, "turret");
  keep(n);
  n.here = true;
  runCable(p, n);
}
export const boosted = t => !!nodes.get(spot(t.dimension, t.location))?.on;

export const machineComponent = {
  onPlace({ block }) { if (ready) machineAt(block); },
  onPlayerInteract({ block, player }) { if (player) attempt(() => tapMachine(player, block)); },
};

// ---- twice a second: fences and spotlights ----
const shocked = new Map();     // monster id -> when it can be shocked again
function half() {
  const live = [...nodes.values()].filter(n => n.here && n.on && (n.k === "fence" || n.k === "spotlight"));
  if (!live.length) return;
  const now = system.currentTick, F = POWER.fence, L = POWER.light;
  if (now % 200 < 10) for (const [k, t] of shocked) if (t < now) shocked.delete(k);
  for (const n of live) if (n.k === "spotlight") {
    const face = blockOf(n)?.permutation.getState("minecraft:cardinal_direction"), [x, z] = { north: [0, -1], south: [0, 1], west: [-1, 0], east: [1, 0] }[face] ?? [0, 0];
    n.beam = { x: n.at.x + 0.5 + x * L.middle, y: n.at.y + 0.5, z: n.at.z + 0.5 + z * L.middle };
  }
  for (const e of all("monster")) attempt(() => {
    const a = e.location, dim = e.dimension.id, y = a.y + 0.9;
    for (const n of live) {
      if (n.dim !== dim) continue;
      if (n.k === "spotlight") { if (Math.hypot(a.x - n.beam.x, a.y - n.beam.y, a.z - n.beam.z) <= L.range) e.addEffect("slowness", 40, { amplifier: 1, showParticles: false }); continue; }
      if (Math.hypot(a.x - n.at.x - 0.5, a.z - n.at.z - 0.5) > F.range || Math.abs(y - n.at.y - 0.5) > F.range || (shocked.get(e.id) ?? 0) > now) continue;
      shocked.set(e.id, now + 20);
      e.addEffect("slowness", F.stun, { amplifier: 5, showParticles: false });
      e.dimension.playSound("random.fizz", a, { volume: 0.6, pitch: 1.8 });
      attempt(() => e.dimension.spawnParticle("minecraft:critical_hit_emitter", { x: a.x, y, z: a.z }));
      hurt(e, F.damage);
    }
  });
}

// ---- every two seconds: zombies chew on what they can reach, and every cable gets a look ----
function chew() {
  const zombies = world.gameRules.mobGriefing ? all("wl_undead").filter(e => !unaware(e)).map(e => ({ dim: e.dimension.id, at: e.location })) : [];
  if (!zombies.length) return;
  for (const c of [...cables.values()]) {
    const a = nodes.get(c.a), s = shape(c), m = s.at(0.5), close = zombies.filter(z => z.dim === a.dim && Math.hypot(z.at.x - m.x, z.at.y - m.y, z.at.z - m.z) < 12);
    if (!close.length) continue;
    const points = Array.from({ length: 17 }, (_, i) => s.at(i / 16));
    const bites = close.filter(z => points.some(q => Math.abs(q.x - z.at.x) < POWER.around && Math.abs(q.z - z.at.z) < POWER.around && q.y > z.at.y - 0.5 && q.y < z.at.y + POWER.bite)).length;
    if (!bites) continue;
    const dim = world.getDimension(a.dim);
    attempt(() => dim.playSound("mob.zombie.wood", m, { volume: 0.5, pitch: 1.6 }));
    if ((c.bites += bites) >= POWER.chew) { attempt(() => dim.playSound("random.break", m)); attempt(() => dim.spawnParticle("minecraft:critical_hit_emitter", m)); cut(c); }
    else world.setDynamicProperty(`wl:pc:${c.id}`, JSON.stringify([c.a, c.b, c.bites]));
  }
}
function tidy() {
  const found = new Set();
  for (const e of all("wl_cable")) attempt(() => { const id = e.getDynamicProperty("wl:id"); if (!cables.has(id) || found.has(id)) e.remove(); else { found.add(id); cables.get(id).seen = system.currentTick; } });
  for (const c of cables.values()) {
    const s = shape(c), a = nodes.get(c.a);
    if (!found.has(c.id) && system.currentTick - (c.seen ??= system.currentTick) > 100 && attempt(() => world.getDimension(a.dim).getBlock(s.at(0.5)))) attempt(() => hang(c));
  }
}

export function startPower() {
  system.run(load);
  system.runInterval(() => { if (ready && nodes.size) second(); }, 20);
  system.runInterval(() => { if (nodes.size) half(); }, 10);
  system.runInterval(() => { if (cables.size) chew(); if (ready) tidy(); }, 40);
  world.afterEvents.playerLeave.subscribe(({ playerId }) => { from.delete(playerId); used.delete(playerId); });
}
/** For the tests, like load. */
export const network = () => ({ nodes, cables });
