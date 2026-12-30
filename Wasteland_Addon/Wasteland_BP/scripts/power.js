import { tapBelt } from "./belts.js";
import { isSorter, placedFeed, tapSorter } from "./sort.js";
import { openAltar } from "./boss.js";
import { BlockPermutation, ItemStack, system, world } from "@minecraft/server";
import { openChem } from "./bench.js";
import { broken, fuel, full, health, state, tank } from "./cars.js";
import { hurt } from "./guns.js";
import { CARS, DEVICES, IDS, NAMES, NUKE, POWER, RULES, SKILL_RULES } from "./config.js";
import { askCode, feedReactor, fixGrid, listen, newCode, openVault, reactorGone, startNuclear, streetLights } from "./nuclear.js";
import { all, playersNear } from "./roster.js";
import { chargeBags, openCams, poleGone, rideZip, tapZip } from "./gadgets.js";
import { gain, lucky } from "./skills.js";
import { asleep, hunt, unaware, wake } from "./undead.js";
import { count, give, take } from "./util.js";

// Every machine is a point, every cable joins two of them. Once a second each network adds up what is made and what is used.
const nodes = new Map();       // "dimension,x,y,z" -> { key, dim, at, k, on, fuel, store, dry, mode, item, many, cables }
const cables = new Map();      // number -> { id, a, b, bites }
const attempt = (f, fallback) => { try { return f(); } catch { return fallback; } };
const hand = p => p.getComponent("minecraft:equippable")?.getEquipment("Mainhand")?.typeId;
const say = (p, text) => p.onScreenDisplay.setActionBar(text);
const DIRS = { x: [[1, 0, 0], [-1, 0, 0]], y: [[0, 1, 0], [0, -1, 0]], z: [[0, 0, 1], [0, 0, -1]] };
const spot = (dim, l) => `${dim.id ?? dim},${Math.floor(l.x)},${Math.floor(l.y)},${Math.floor(l.z)}`;
const spec = k => k === "turret" ? POWER.turret : POWER.machines[k];
export const middle = (n, up = 0.5) => ({ x: n.at.x + 0.5, y: n.at.y + up, z: n.at.z + 0.5 });
const from = new Map();        // player id -> the machine they are running a cable from
let next = 1, ready = false;

// ---- saved in the world, one entry for each machine and cable ----
const keep = n => world.setDynamicProperty(`wl:pn:${n.key}`, JSON.stringify([n.k, +n.on, n.fuel, Math.round(n.store), +n.dry, n.mode, n.item, n.many, +n.hand, n.sort]));
export function load() {
  for (const id of world.getDynamicPropertyIds()) {
    if (id.startsWith("wl:pn:")) attempt(() => { const [k, on, fuel, store, dry, mode = 0, item, many = 0, held = 0, sort] = JSON.parse(world.getDynamicProperty(id)); add(id.slice(6), k, { on: !!on, fuel, store, dry: !!dry, mode, item, many, hand: !!held, sort: sort ?? undefined }); });
  }
  for (const id of world.getDynamicPropertyIds()) {
    if (id.startsWith("wl:pc:")) attempt(() => { const [a, b, bites] = JSON.parse(world.getDynamicProperty(id)); tie(+id.slice(6), a, b, bites); });
  }
  ready = true;
}
function add(key, k, rest = {}) {
  const [dim, x, y, z] = key.split(","), n = { key, dim, at: { x: +x, y: +y, z: +z }, k, on: k === "switch" || k === "pole", fuel: 0, store: 0, dry: false, mode: 0, item: undefined, many: 0, hand: false, cables: new Set(), ...rest };
  if (k === "gas_pump" && rest.fuel === undefined) { const [lo, hi] = POWER.pump.start; n.fuel = POWER.can * (lo + Math.floor(Math.random() * (hi - lo + 1))); }
  if (k === "keypad" && !n.mode) n.mode = newCode();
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
  const looks = +!!(n.k === "gate" ? n.open : n.on);
  if (n.k === "turret" || !block || block.typeId !== `wl:${n.k}` || block.permutation.getState("wl:on") === looks) return;
  block.setPermutation(block.permutation.withState("wl:on", looks));
}
/** An oil pump nobody has rebuilt yet. */
const broke = n => n.k === "oil_pump" && !n.mode;
/** Gas pumps close to a working power station need no cable. */
const cityPower = n => { for (const m of nodes.values()) if (m.k === "grid" && m.on && m.dim === n.dim && Math.hypot(m.at.x - n.at.x, m.at.y - n.at.y, m.at.z - n.at.z) <= NUKE.grid.range) return true; return false; };
function turn(n, on) { if (n.k === "gas_pump" && !on) on = cityPower(n); if (broke(n)) on = false; if (n.on !== on) { n.on = on; show(n); keep(n); } }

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
/** Also where nobody is right now: a place can stay loaded without anyone in it. */
const wires = () => ["overworld", "nether", "the_end"].flatMap(d => attempt(() => world.getDimension(d).getEntities({ type: "wl:cable" }), []));
function cut(c) {
  cables.delete(c.id);
  for (const k of [c.a, c.b]) nodes.get(k)?.cables.delete(c);
  world.setDynamicProperty(`wl:pc:${c.id}`, undefined);
  for (const e of wires()) attempt(() => { if (e.getDynamicProperty("wl:id") === c.id) e.remove(); });
}
/** The machine is not there any more: its cables and whole cans of fuel drop. */
function gone(n) {
  const dim = world.getDimension(n.dim), at = middle(n), drop = (k, many) => attempt(() => dim.spawnItem(new ItemStack(`wl:${k}`, many), at));
  for (const c of [...n.cables]) { cut(c); drop("cable", 1); }
  if (n.k === "treadmill") free(n);
  if (n.k === "pole") poleGone(n);
  if (n.many) attempt(() => dim.spawnItem(new ItemStack(IDS[n.item][0], n.many), at));
  if (n.many && POWER.canned.includes(n.item)) drop("empty_can", Math.floor(n.many / job(n.item)[1]));
  if (n.k === "oil_pump") attempt(() => n.jack?.remove());
  if (n.k === "reactor") reactorGone(n, at);
  else if (n.k !== "treadmill" && n.k !== "gas_pump" && n.k !== "oil_pump" && n.fuel >= POWER.can) drop("fuel_can", Math.floor(n.fuel / POWER.can));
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
const SENSOR = new Set(["tripwire", "motion"]), TOUCH = new Set(["fence", "gate", "tripwire"]), LINE = new Set(POWER.line);                                  // pieces next to each other are joined
/** Everything joined to this machine. An open switch, or a sensor that sees nothing, belongs to the first side that finds it and lets nothing through. */
export function reach(n, seen) {
  const net = [], todo = [n];
  seen.add(n);
  while (todo.length) {
    const m = todo.pop();
    net.push(m);
    if ((m.k === "switch" || SENSOR.has(m.k)) && !m.on) continue;
    const near = [...m.cables].map(c => nodes.get(c.a === m.key ? c.b : c.a));
    if (TOUCH.has(m.k) || m.k === "pole") for (const [x, y, z] of m.k === "pole" ? DIRS.y : [...DIRS.x, ...DIRS.y, ...DIRS.z]) {
      const o = nodes.get(`${m.dim},${m.at.x + x},${m.at.y + y},${m.at.z + z}`);
      if (o?.k === m.k) near.push(o);
    }
    // belts, sorters and all that hand power on to each other, also one step up or down
    if (LINE.has(m.k)) for (let y = -1; y < 2; y++) for (const [x, z] of [[0, 0], [1, 0], [-1, 0], [0, 1], [0, -1]]) {
      const o = nodes.get(`${m.dim},${m.at.x + x},${m.at.y + y},${m.at.z + z}`);
      if (o && LINE.has(o.k)) near.push(o);
    }
    for (const o of near) if (o && here(o) && !seen.has(o)) { seen.add(o); todo.push(o); }
  }
  return net;
}
const sum = net => {
  const s = { make: 0, use: 0, store: 0, banks: 0, dry: false, need: { guard: 0, light: 0, work: 0 } };
  for (const m of net) {
    if (m.k === "bank") { s.banks++; s.store += m.store; s.dry ||= m.dry; }
    else if (spec(m.k).make) s.make += m.on ? spec(m.k).make : 0;
    else if (!broke(m)) { s.use += spec(m.k).use; if (spec(m.k).use) s.need[spec(m.k).group] += spec(m.k).use; if (m.k === "fusebox") s.box ??= m.mode; }
  }
  return s;
};

/** Not enough for everything: which groups a fuse box still gives power to, and how much they take. */
function ration(s) {
  const fed = new Set(); let used = 0;
  if (s.box !== undefined) for (const g of POWER.orders[s.box]) if (s.need[g] && used + s.need[g] <= s.make) { fed.add(g); used += s.need[g]; }
  return { fed, used };
}
const open = n => attempt(() => world.getDimension(n.dim).getTopmostBlock({ x: n.at.x, z: n.at.z })?.location.y === n.at.y, false);
function look(turrets) {
  const seen = new Set(world.getAllPlayers().map(p => p.dimension.id));
  for (const n of [...nodes.values()]) {
    const block = blockOf(n);
    n.here = !!block;
    if (!block) continue;
    if (n.k === "turret" ? turrets.has(n.key) : block.typeId === `wl:${n.k}`) { n.lost = 0; continue; }
    if (n.k !== "turret" || seen.has(n.dim) && (n.lost = (n.lost ?? 0) + 1) > 2) gone(n);
  }
}
/** Once a second, and at once after somebody changed something. Only a real second uses fuel and moves charge. */
function second(real = true) {
  look(new Set(all("wl_turret").map(under)));
  const time = world.getTimeOfDay(), day = time < RULES.night.dusk, beat = Math.floor(system.currentTick / 20);
  for (const n of nodes.values()) {
    if (!here(n)) continue;
    if (n.k === "solar") turn(n, n.dim === "minecraft:overworld" && day && open(n));
    if (!real || !n.on) continue;
    if (n.k === "generator") run(n, beat);
    if (n.k === "treadmill") wear(n, beat);
    if (n.k === "lift") attempt(() => lift(n, beat));
    if (n.k === "charger") attempt(() => charge(n, beat));
    if (n.k === "gas_pump") attempt(() => serve(n, beat));
    if (n.k === "oil_pump") attempt(() => pumpOil(n, beat));
    if (n.k === "reactor") attempt(() => burn(n, beat));
    if (n.k === "vault_lock" && !n.mode) attempt(() => openVault(n, keep));
    if (n.k === "grid" && beat % 2 === 0) streetLights(n);
    if (n.k === "crusher") attempt(() => crush(n, beat));
    if (n.k === "refinery") attempt(() => crush(n, beat));
    if (n.k === "medstation" && beat % 2 === 0) attempt(() => treat(n));
    if (n.k === "alarm" && beat % POWER.alarm.every === 0) attempt(() => { if (all("wl_undead").some(e => e.dimension.id === n.dim && !unaware(e) && !e.hasTag(TREAD) && far(e.location, middle(n)) <= POWER.alarm.near)) ring(n); });
  }
  const seen = new Set();
  for (const n of nodes.values()) {
    if (!here(n) || seen.has(n)) continue;
    const net = reach(n, seen), s = sum(net), enough = s.make >= s.use;
    let on = enough;
    if (s.banks) {
      let store = s.store + (real ? s.make : 0), dry = s.dry;
      if (dry && !enough) { if (real) store -= ration(s).used; if (store >= POWER.back) dry = false; }
      else { if (real) store -= s.use; dry = store <= 0 && !enough; on = !dry; }
      const each = Math.max(0, Math.min(POWER.bank, store / s.banks));
      for (const m of net) if (m.k === "bank") { m.store = each; m.dry = dry; if (m.on !== each > 0) turn(m, each > 0); else if (real && beat % 10 === 0 && (s.make || s.use)) keep(m); }
    }
    on &&= s.make > 0 || s.banks > 0;
    const { fed } = on ? {} : ration(s);
    for (const m of net) if (m.k === "fusebox") turn(m, on); else if (spec(m.k).use) turn(m, on || fed.has(spec(m.k).group));
  }
}
/** The reactor: like a generator, without the noise. */
function burn(n, beat) {
  const dim = world.getDimension(n.dim), at = middle(n, 1);
  if (--n.fuel <= 0) { n.fuel = 0; turn(n, false); dim.playSound("random.fizz", at, { pitch: 0.6 }); return; }
  if (beat % 5 === 0) dim.playSound("beacon.ambient", at, { volume: 0.7, pitch: 0.6 });
  if (beat % 10 === 0) keep(n);
}
const loud = n => {
  const dim = world.getDimension(n.dim), at = middle(n, 1);
  const N = POWER.noise, ears = dim.getEntities({ location: at, maxDistance: N.range, families: ["wl_undead"] }).filter(e => unaware(e) && !asleep(e));
  for (let i = 0; i < N.most && ears.length; i++) hunt(ears.splice(Math.floor(Math.random() * ears.length), 1)[0], RULES.chase * 3);
};
function run(n, beat) {
  const dim = world.getDimension(n.dim), at = middle(n, 1);
  if (--n.fuel <= 0) { n.fuel = 0; turn(n, false); dim.playSound("random.fizz", at); return; }
  dim.playSound("wl.engine", at, { volume: 0.8, pitch: 0.8 });
  attempt(() => dim.spawnParticle("minecraft:basic_smoke_particle", { x: at.x, y: at.y + 0.3, z: at.z }));
  if (beat % 10) return;
  keep(n);
  // loud: whoever hears it comes to look
  if (!playersNear(dim, at, 48).length) return;
  loud(n);
}


// ---- oil pumps ----
const FACE = { north: [0, -1], south: [0, 1], west: [-1, 0], east: [1, 0] };
function pumpOil(n, beat) {
  const dim = world.getDimension(n.dim), at = middle(n, 1), O = POWER.oil;
  if (n.fuel < O.most * POWER.can && (n.busy = (n.busy ?? 0) + 1) >= O.every) { n.busy = 0; n.fuel += POWER.can; keep(n); }
  if (beat % (POWER.jack.time / 20) === 0) dim.playSound("tile.piston.out", at, { volume: 0.5, pitch: 0.5 });
  if (beat % 2) dim.playSound("wl.engine", at, { volume: 0.5, pitch: 0.6 });
  attempt(() => dim.spawnParticle("minecraft:basic_smoke_particle", { x: at.x, y: at.y + 0.7, z: at.z }));
  if (beat % 10 === 0 && playersNear(dim, at, 48).length) loud(n);
}
function fixPump(p, n) {
  const free = p.getGameMode() === "Creative", need = Object.entries(POWER.oil.needs);
  if (!free && need.some(([k, x]) => count(p, k) < x)) return say(p, "§eBroken. Bring " + need.map(([k, x]) => `${x} ${NAMES[k]}`).join(", "));
  if (!free) for (const [k, x] of need) take(p, k, x);
  n.mode = 1;
  keep(n);
  p.dimension.playSound("random.anvil_use", middle(n), { pitch: 0.7 });
  gain(p, "building", SKILL_RULES.xp.repair * 5);
  second(false);
  say(p, n.on ? "§aRebuilt. It is pumping" : `§aRebuilt. §eNow it needs ${spec(n.k).use} W, run a cable to it`);
}
/** Its beam is an entity: it is made when it is missing and goes when the pump is gone. */
function jacks() {
  const found = new Set(), J = POWER.jack;
  for (const d of ["overworld", "nether", "the_end"]) for (const e of attempt(() => world.getDimension(d).getEntities({ type: "wl:oil_jack" }), [])) attempt(() => {
    const id = e.getDynamicProperty("wl:id"), n = nodes.get(id);
    if (n?.k !== "oil_pump" || found.has(id)) return e.remove();
    found.add(id); n.jack = e; n.seen = system.currentTick;
  });
  for (const n of nodes.values()) if (n.k === "oil_pump") attempt(() => {
    if (!n.here) return n.seen = undefined;
    const run = n.on ? 2 : n.mode ? 1 : 0;
    if (!found.has(n.key)) {
      if (system.currentTick - (n.seen ??= system.currentTick) < 60) return;       // it may still be loading
      const [x, z] = FACE[blockOf(n).permutation.getState("minecraft:cardinal_direction")], dim = world.getDimension(n.dim), at = { x: n.at.x + 0.5 - x * J.away, y: n.at.y + J.up, z: n.at.z + 0.5 - z * J.away };
      if (!dim.getBlock(at)) return;
      const e = dim.spawnEntity("wl:oil_jack", at);
      e.setDynamicProperty("wl:id", n.key); e.setRotation({ x: 0, y: Math.atan2(x, -z) * 180 / Math.PI }); n.jack = e; n.seen = system.currentTick;
    }
    if (n.jack.getProperty("wl:run") !== run) n.jack.setProperty("wl:run", run);
  });
}
/** Rigs from before there were pumps get one, seen from one of their barrels. */
export function oldRig(barrel) {
  const at = (x, z, y = 0) => barrel.offset({ x, y, z }), clear = b => b && (b.isAir || b.typeId.endsWith("dry_grass") || b.typeId === "minecraft:deadbush");
  for (const [mid, tank, pump, [x, z]] of POWER.oldRigs) {
    if (at(...mid, POWER.rigLamp)?.typeId !== "minecraft:redstone_lamp" || !/^minecraft:(white|brown)_terracotta$/.test(at(...tank)?.typeId ?? "")) continue;
    const row = i => at(pump[0] + x * i, pump[1] + z * i);
    if (![0, 1, 3, 6].every(i => clear(row(i))) || !clear(row(3).above()) || !clear(row(3).above(2))) return;
    const front = Object.keys(FACE).find(k => FACE[k][0] === -x && FACE[k][1] === -z);
    for (const i of [1, 6]) row(i).setType("minecraft:polished_blackstone");
    for (let i = 0; i < 3; i++) row(3).above(i).setType("minecraft:iron_bars");
    row(0).setPermutation(BlockPermutation.resolve("wl:oil_pump", { "minecraft:cardinal_direction": front }));
    return true;
  }
}

// ---- zombies on treadmills ----
const TREAD = "wl.tread", far = (a, b) => Math.hypot(a.x - b.x, a.y - b.y, a.z - b.z);
const alive = e => e?.isValid && e.getComponent("minecraft:health")?.currentValue > 0;
function free(n) {
  const e = n.runner;
  n.runner = undefined;
  if (alive(e)) { e.removeTag(TREAD); e.triggerEvent("wl:leave"); }
}
/** Four times a second: whoever steps on one is stuck in the middle of it, running. */
function treadmills() {
  for (const n of nodes.values()) if (n.k === "treadmill" && n.here) attempt(() => {
    const dim = world.getDimension(n.dim), at = middle(n, 0.4);
    if (!alive(n.runner)) {
      const near = dim.getEntities({ location: at, maxDistance: 1.4, families: ["wl_undead"] }).filter(e => e.typeId !== "wl:tank" && alive(e) && Math.hypot(e.location.x - at.x, e.location.z - at.z) <= POWER.tread.range && Math.abs(e.location.y - at.y) < 1);
      n.runner = near.find(e => e.hasTag(TREAD)) ?? near[0];
      if (!n.runner) return turn(n, false);
      if (!n.runner.hasTag(TREAD)) { n.fuel = POWER.tread.last; n.runner.addTag(TREAD); n.runner.triggerEvent("wl:stay"); dim.playSound("random.click", at); }
      turn(n, true);
    }
    const [x, z] = facing(n);
    n.runner.teleport(at, { rotation: { x: 0, y: Math.atan2(-x, z) * 180 / Math.PI } });
  });
}
const facing = n => ({ north: [0, -1], south: [0, 1], west: [-1, 0], east: [1, 0] })[blockOf(n)?.permutation.getState("minecraft:cardinal_direction")] ?? [0, 0];
/** It does not last forever. */
function wear(n, beat) {
  if (--n.fuel <= 0) { n.fuel = 0; const e = n.runner; n.runner = undefined; if (alive(e)) e.kill(); turn(n, false); }
  else if (beat % 10 === 0) keep(n);
}

// ---- gates and tripwires ----
const together = n => { const net = [], seen = new Set([n]), todo = [n]; while (todo.length) { const m = todo.pop(); net.push(m); for (const [x, y, z] of [...DIRS.x, ...DIRS.y, ...DIRS.z]) { const o = nodes.get(`${m.dim},${m.at.x + x},${m.at.y + y},${m.at.z + z}`); if (o?.k === n.k && !seen.has(o)) { seen.add(o); todo.push(o); } } } return net; };
/** Twice a second: all pieces that touch open and close as one. */
function gates() {
  const all_ = [...nodes.values()].filter(n => n.k === "gate" && n.here), done = new Set();
  if (!all_.length) return;
  const people = world.getAllPlayers().filter(p => p.getGameMode() !== "Spectator").map(p => ({ dim: p.dimension.id, at: { x: p.location.x, y: p.location.y + 0.5, z: p.location.z }, r: attempt(() => CARS[p.getComponent("minecraft:riding")?.entityRidingOn?.typeId]) ? POWER.gate.car : POWER.gate.near }));
  for (const n of all_) {
    if (done.has(n)) continue;
    const net = together(n);
    for (const m of net) { done.add(m); if (m.on && m.hand) { m.hand = false; keep(m); } }
    let want = net.some(m => m.hand || m.on && people.some(q => q.dim === m.dim && far(q.at, middle(m)) <= q.r));
    if (!want && net.some(m => m.open) && all("wl_car").some(c => c.dimension.id === n.dim && net.some(m => far(c.location, middle(m, 0)) < 2.5))) want = true;      // never on a car
    if (net.some(m => m.open !== undefined && m.open !== want)) attempt(() => world.getDimension(n.dim).playSound(want ? "open.iron_door" : "close.iron_door", middle(n)));
    for (const m of net) { m.open = want; show(m); }
  }
}

// ---- sensors ----
/** Twice a second. One that sees a zombie works like a switch that is on, for a while after the last one. */
function sensors() {
  const mine = [...nodes.values()].filter(n => SENSOR.has(n.k) && n.here), now = system.currentTick, done = new Set();
  if (!mine.length) return;
  const mobs = all("monster").filter(e => !e.hasTag(TREAD)).map(e => ({ dim: e.dimension.id, at: e.location }));
  let changed = false;
  for (const n of mine) {
    if (done.has(n)) continue;
    const net = n.k === "tripwire" ? together(n) : [n];
    for (const m of net) done.add(m);
    if (mobs.some(e => e.dim === n.dim && net.some(m => m.k === "motion" ? far(e.at, middle(m)) <= POWER.sense.range : Math.abs(e.at.x - m.at.x - 0.5) < 0.8 && Math.abs(e.at.z - m.at.z - 0.5) < 0.8 && e.at.y > m.at.y - 1 && e.at.y < m.at.y + 1))) for (const m of net) m.until = now + POWER.sense.hold * 20;
    const on = net.some(m => (m.until ?? 0) > now);
    if (on && net.some(m => !m.on)) attempt(() => world.getDimension(n.dim).playSound("random.click", middle(n), { pitch: 1.6 }));
    for (const m of net) if (m.on !== on) { turn(m, on); changed = true; }
  }
  if (changed) second(false);
}

// ---- machines that work ----
/** Repairs and fills up the nearest vehicle that stands still. */
function lift(n, beat) {
  const L = POWER.lift, at = middle(n), dim = world.getDimension(n.dim);
  const c = all("wl_car").filter(q => q.dimension.id === n.dim && far(q.location, at) <= L.range && !state.get(q.id)?.spd && (health(q) < full(q) || n.fuel > 0 && !CARS[q.typeId].electric && fuel(q) < tank(q))).sort((a, b) => far(a.location, at) - far(b.location, at))[0];
  if (!c) return;
  if (health(c) < full(c)) { c.setDynamicProperty("wl:hp", Math.min(full(c), Math.max(0, health(c)) + L.fix)); attempt(() => dim.spawnParticle("minecraft:critical_hit_emitter", { x: c.location.x, y: c.location.y + 1, z: c.location.z })); if (beat % 3 === 0) dim.playSound("random.anvil_use", c.location, { volume: 0.3, pitch: 1.6 }); }
  if (n.fuel > 0 && !CARS[c.typeId].electric && fuel(c) < tank(c)) flow(n, c, beat);
}
/** Fuel from a machine into a car. */
function flow(n, c, beat) {
  const p = Math.min(n.fuel, POWER.can / POWER.lift.pump);
  n.fuel -= p;
  c.setDynamicProperty("wl:fuel", Math.min(tank(c), fuel(c) + CARS[c.typeId].can * p / POWER.can));
  if (beat % 2) c.dimension.playSound("bucket.empty_water", c.location, { volume: 0.3, pitch: 0.7 });
  keep(n);
}
/** Whatever is parked next to it, the nearest first. */
const parked = (n, range, f) => all("wl_car").filter(q => q.dimension.id === n.dim && far(q.location, middle(n)) <= range && !state.get(q.id)?.spd && !broken(q) && f(q)).sort((a, b) => far(a.location, middle(n)) - far(b.location, middle(n)))[0];
const electric = q => !!CARS[q.typeId].electric;
function charge(n, beat) {
  chargeBags(n);
  const C = POWER.charger, c = parked(n, C.range, q => electric(q) && fuel(q) < tank(q));
  if (!c) return;
  c.setDynamicProperty("wl:fuel", Math.min(tank(c), fuel(c) + tank(c) / C.time));
  attempt(() => c.dimension.spawnParticle("minecraft:critical_hit_emitter", { x: c.location.x, y: c.location.y + 1, z: c.location.z }));
  if (beat % 10 === 0) c.dimension.playSound("beacon.ambient", c.location, { volume: 0.5, pitch: 0.9 });
}
/** Fuel comes up from below while the pump has power, and goes into whatever is parked next to it. */
function serve(n, beat) {
  const P = POWER.pump, most = P.most * POWER.can;
  if (n.fuel < most && (n.busy = (n.busy ?? 0) + 1) >= P.every) { n.busy = 0; n.fuel = Math.min(most, n.fuel + POWER.can); keep(n); }
  const c = n.fuel > 0 && parked(n, P.range, q => !electric(q) && fuel(q) < tank(q));
  if (c) flow(n, c, beat);
}
/** Whoever stands next to a medical station gets better. */
function treat(n) {
  const M = POWER.medic, [id, strength, time] = M.effect, dim = world.getDimension(n.dim);
  for (const p of playersNear(dim, middle(n), M.range)) attempt(() => {
    const h = p.getComponent("minecraft:health");
    if (h.currentValue >= h.effectiveMax || h.currentValue <= 0) return;
    p.addEffect(id, time, { amplifier: strength, showParticles: false });
    dim.spawnParticle("minecraft:heart_particle", { x: p.location.x, y: p.location.y + 2.1, z: p.location.z });
  });
}
const job = key => [...POWER.crush, ...POWER.refine].find(r => r[0] === key);
function crush(n, beat) {
  if (!n.many) return;
  const dim = world.getDimension(n.dim), at = middle(n, 1.4), [, need, out, many] = job(n.item);
  const oil = n.k === "refinery";
  if (oil) { dim.playSound("block.blastfurnace.fire_crackle", at, { volume: 0.7, pitch: 0.7 }); attempt(() => dim.spawnParticle("minecraft:basic_smoke_particle", at)); }
  else if (beat % 2) dim.playSound("block.grindstone.use", at, { volume: 0.5, pitch: 0.6 });
  if ((n.busy = (n.busy ?? 0) + 1) < (oil ? POWER.refineTime : POWER.crushTime)) return;
  n.busy = 0;
  n.many -= need;
  const e = dim.spawnItem(new ItemStack(IDS[out][0], many), at);
  e.clearVelocity();
  if (n.item === POWER.plasticFrom) dim.spawnItem(new ItemStack("wl:plastic", POWER.plastic), at).clearVelocity();
  if (n.many < need) n.many = 0;
  keep(n);
}
function feed(p, n, r) {
  if (n.many && n.item !== r[0]) return say(p, `§eIt is still busy with ${NAMES[n.item]}`);
  const canned = POWER.canned.includes(r[0]), cans = canned ? count(p, "empty_can") : 64;
  if (!cans) return say(p, `§eBring an ${NAMES.empty_can} for every ${r[1]} ${NAMES[r[0]]}`);
  const many = Math.min(cans, Math.floor(Math.min(count(p, r[0]), 64 - n.many) / r[1])) * r[1];
  if (many <= 0) return say(p, n.many ? "§eIt is full" : `§eIt takes ${r[1]} at a time`);
  take(p, r[0], many);
  if (canned) take(p, "empty_can", many / r[1]);
  n.item = r[0];
  n.many += many;
  keep(n);
  p.dimension.playSound("random.anvil_land", middle(n), { volume: 0.3, pitch: 1.6 });
  tell(p, n);
}
/** Is a bench with power close enough? Then the Ammo tab makes more. */
export const benchNear = p => [...nodes.values()].some(n => n.k === "power_bench" && n.on && n.dim === p.dimension.id && far(middle(n, 0), p.location) <= POWER.ammo.range);
const ring = n => world.getDimension(n.dim).playSound("wl.alarm", middle(n), { volume: 3 });
/** Rings the alarms around a player. False when there is none with power. */
export function alarmed(p) {
  const near = [...nodes.values()].filter(n => n.k === "alarm" && n.on && n.here && n.dim === p.dimension.id && far(middle(n), p.location) <= POWER.alarm.range);
  for (const n of near) attempt(() => ring(n));
  return near.length > 0;
}

// ---- tapping a machine ----
const min = n => `${Math.ceil(n.fuel / 60)} min`;
const extra = n => SENSOR.has(n.k) ? (n.on ? "§cZombies! §7Power is on   " : "§aQuiet   ") : n.k === "fusebox" ? `§eFirst ${POWER.orders[n.mode].map(g => POWER.groups[g]).join(", then ")}   ` : n.k === "treadmill" ? (n.on ? `§aRunning§7, ${min(n)} left   ` : "§eNeeds a zombie   ") : n.k === "crusher" ? (n.many ? `§f${n.many} ${NAMES[n.item]}§7 left   ` : "§eHold ore, scrap or old tires   ") : n.k === "refinery" ? (n.many ? `§f${n.many} ${NAMES[n.item]}§7 left   ` : "§eHold Crude Oil, or Coal and Empty Cans   ") : n.k === "gas_pump" ? `§f${Math.floor(n.fuel / POWER.can)}§7 cans left   ` : n.k === "oil_pump" ? `§f${Math.floor(n.fuel / POWER.can)}§7 cans of oil in it   ` : n.k === "charger" ? (c => c ? `§7Battery §f${Math.floor(fuel(c) / tank(c) * 100)}%   ` : "§ePark an electric car or bike next to it, or carry a drone here   ")(parked(n, POWER.charger.range, electric)) : n.k === "lift" ? `§f${Math.ceil(n.fuel / POWER.can)}§7 cans in it   ` : "";
function tell(p, n) {
  if (!n.here) return;
  const s = sum(reach(n, new Set())), own = n.k === "reactor" && !n.fuel ? "§eNeeds a Fuel Rod   " : n.k !== "generator" && n.k !== "reactor" && n.k !== "switch" ? extra(n) : n.k !== "switch" ? (n.on ? `§aRunning§7, ` : n.fuel ? `§eOff§7, ` : "§cNo fuel   ") + (n.fuel ? `${Math.ceil(n.fuel / 60)} min of fuel   ` : "") : n.on ? "§aOn   " : "§cOff   ";
  const dark = s.make < s.use && (!s.banks || s.dry || s.store <= 0);
  say(p, `${own}§7Makes §f${s.make} W§7   needs ${dark ? "§c" : "§f"}${s.use} W${s.banks ? `§7   stored §f${Math.ceil(s.store / s.banks / POWER.bank * 100)}%` : ""}${dark ? "   §cNot enough power" : ""}`);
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
export function tapMachine(p, block, hit) {
  // holding the button down counts once
  const last = used.get(p.id) ?? -99;
  used.set(p.id, system.currentTick);
  if (system.currentTick - last < 8) return;
  const n = machineAt(block), held = hand(p);
  if (!n) return;
  n.here = true;
  if (tapBelt(p, n, block, held, { machineAt, keep, show })) return;
  if (held === "wl:cable") return runCable(p, n);
  // a Repair Kit can be sorted too, when there is nothing to repair
  if (held === "wl:repair_kit" && !(isSorter(n) && block.permutation.getState("wl:hurt") === 0)) return repair(p, block);
  if (isSorter(n) || n.k === "unloader") return tapSorter(p, n, block, held, hit, keep);
  if (n.k === "pole" && held === "wl:zip_line") return tapZip(p, n);
  if (n.k === "pole" && !held && rideZip(p, n)) return;
  if (held === block.typeId && (n.k === "pole" || n.k === "fence" || n.k === "gate")) return stack(p, block);
  if (n.k === "gas_pump" && held === "wl:empty_can") {
    second(false);
    if (!n.on) return say(p, "§eThe pump needs power. Run a cable to it");
    if (n.fuel < POWER.can) return say(p, "§eEmpty. While it has power, more comes up");
    n.fuel -= POWER.can;
    keep(n);
    take(p, "empty_can", 1);
    give(p, "fuel_can", 1);
    p.dimension.playSound("bucket.fill_water", middle(n), { pitch: 0.7 });
    return tell(p, n);
  }
  if (broke(n)) return fixPump(p, n);
  if (n.k === "oil_pump" && held === "wl:empty_can") {
    if (n.fuel < POWER.can) { second(false); return say(p, n.on ? `§eNothing yet. A can comes up every ${POWER.oil.every / 60} minutes` : `§eEmpty. It pumps when it has ${spec(n.k).use} W`); }
    n.fuel -= POWER.can;
    keep(n);
    take(p, "empty_can", 1);
    give(p, "crude_oil", 1);
    p.dimension.playSound("bucket.fill_lava", middle(n), { pitch: 0.7 });
    return tell(p, n);
  }
  if (n.k === "monitor") { second(false); if (n.on) return openCams(p, n); }
  if (n.k === "altar") { second(false); return void openAltar(p, block).catch(e => console.error("altar: " + e)); }
  if (n.k === "keypad") return void askCode(p, n, m => turn(m, true), loud).catch(e => console.error("keypad: " + e));
  if (n.k === "grid" && !n.on) { fixGrid(p, n, turn); return second(false); }
  if (n.k === "radio") { second(false); return listen(p, n); }
  if (n.k === "reactor") {
    if (held === "wl:uranium_rod") { if (!feedReactor(p, n, keep, middle)) return; }
    else if (n.on || n.fuel > 0) { turn(n, !n.on); p.dimension.playSound(n.on ? "random.click" : "random.fizz", middle(n)); }
  }
  if (n.k === "chem") { second(false); if (n.on) return void openChem(p, block).catch(e => console.error("chem: " + e)); }
  const r = held && ({ crusher: POWER.crush, refinery: POWER.refine })[n.k]?.find(q => IDS[q[0]].includes(held));
  if (r) return feed(p, n, r);
  if (n.k === "gate" && !n.on) {
    const up = !n.open;
    for (const m of together(n)) { m.hand = up; keep(m); }
    gates();
    return say(p, `§eNo power. You ${up ? "push it open" : "pull it shut"} by hand`);
  }
  if (n.k === "fusebox") { n.mode = (n.mode + 1) % POWER.orders.length; keep(n); p.dimension.playSound("random.click", middle(n)); }
  if (n.k === "generator" || n.k === "lift" && held === "wl:fuel_can") {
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
/** The place of a turret. On something flat, like a solar panel, it stands inside that block, but it counts as the one above. */
const under = t => spot(t.dimension, { ...t.location, y: t.location.y + 0.65 });
/** Somebody holds a cable at a turret. */
export function wireTurret(p, t) {
  const key = under(t), n = nodes.get(key) ?? add(key, "turret");
  keep(n);
  n.here = true;
  runCable(p, n);
}
/** Does this turret get power right now? Without it, it does nothing. */
export const boosted = t => { const n = nodes.get(under(t)); return n?.k === "turret" && n.on; };
/** Is there power on this machine right now? */
export const powered = block => !!nodes.get(spot(block.dimension, block.location))?.on;

export const machineComponent = {
  onPlace({ block, previousBlock }) {
    // another one stood here a moment ago: a new sorter knows nothing yet
    const old = previousBlock.type.id !== block.typeId && nodes.get(spot(block.dimension, block.location));
    if (old?.sort) { old.sort = undefined; keep(old); }
    if (ready) machineAt(block);
    if (block.typeId === "wl:unloader" && previousBlock.type.id !== "wl:unloader") attempt(() => placedFeed(block));
  },
  onPlayerInteract({ block, player, face, faceLocation }) { if (player) attempt(() => tapMachine(player, block, { face, faceLocation })); },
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
    if (e.hasTag(TREAD)) return;
    const a = e.location, dim = e.dimension.id, y = a.y + 0.9;
    for (const n of live) {
      if (n.dim !== dim) continue;
      if (n.k === "spotlight") { if (Math.hypot(a.x - n.beam.x, a.y - n.beam.y, a.z - n.beam.z) <= L.range) { e.addEffect("slowness", 40, { amplifier: 1, showParticles: false }); if (asleep(e)) wake(e); } continue; }
      if (Math.hypot(a.x - n.at.x - 0.5, a.z - n.at.z - 0.5) > F.range || Math.abs(y - n.at.y - 0.5) > F.range || (shocked.get(e.id) ?? 0) > now) continue;
      shocked.set(e.id, now + 20);
      e.addEffect("slowness", F.stun, { amplifier: 5, showParticles: false });
      e.dimension.playSound("random.fizz", a, { volume: 0.6, pitch: 1.1 });
      attempt(() => e.dimension.spawnParticle("minecraft:critical_hit_emitter", { x: a.x, y, z: a.z }));
      hurt(e, F.damage);
    }
  });
}

// ---- every two seconds: zombies chew on what they can reach, and every cable gets a look ----
function chew() {
  const zombies = world.gameRules.mobGriefing ? all("wl_undead").filter(e => !unaware(e) && !e.hasTag(TREAD)).map(e => ({ dim: e.dimension.id, at: e.location })) : [];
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
  for (const e of wires()) attempt(() => { const id = e.getDynamicProperty("wl:id"); if (!cables.has(id) || found.has(id)) e.remove(); else { found.add(id); cables.get(id).seen = system.currentTick; } });
  for (const c of cables.values()) {
    const s = shape(c), a = nodes.get(c.a);
    if (!found.has(c.id) && system.currentTick - (c.seen ??= system.currentTick) > 100 && attempt(() => world.getDimension(a.dim).getBlock(s.at(0.5)))) attempt(() => hang(c));
  }
}

export function startPower() {
  startNuclear(() => [...nodes.values()]);
  world.beforeEvents.playerBreakBlock.subscribe(e => {
    if (e.block.typeId !== "wl:reactor" || !nodes.get(spot(e.block.dimension, e.block.location))?.on) return;
    e.cancel = true;
    const p = e.player;
    system.run(() => say(p, "§cIt is running. Tap it to switch it off first"));
  });
  system.run(load);
  system.runInterval(() => { if (ready && nodes.size) second(); }, 20);
  system.runInterval(() => { if (nodes.size) half(); }, 10);
  system.runInterval(() => { if (ready && nodes.size) { attempt(sensors); attempt(gates); } }, 10);
  system.runInterval(() => { if (ready && nodes.size) treadmills(); }, 5);
  system.runInterval(() => { if (cables.size) chew(); if (ready) { tidy(); jacks(); } }, 40);
  world.afterEvents.playerLeave.subscribe(({ playerId }) => { from.delete(playerId); used.delete(playerId); });
}
/** For the tests, like load. */
export const network = () => ({ nodes, cables });
