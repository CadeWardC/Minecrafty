import { ButtonState, EquipmentSlot, InputButton, ItemStack, system, world } from "@minecraft/server";
import { CARS, CAR_RULES as R, GUNS, MOBS, NAMES, SKILL_RULES, UP } from "./config.js";
import { hurt } from "./guns.js";
import { safe } from "./havens.js";
import { all } from "./roster.js";
import { gain, perk, tail } from "./skills.js";
import { passable, shielded } from "./undead.js";
import { blocked, count, give, take } from "./util.js";

// Every tick this file works out where a car goes and pushes it there, with the same rules as on Java. Speeds are in 1/1000 blocks per tick and angles in 1/10 degree.
const HP = "wl:hp", FUEL = "wl:fuel", FAR = "wl:far", ROUNDS = "wl:rounds";
export const state = new Map(); const struck = new Map();
export const attempt = (f, fallback) => { try { return f(); } catch { return fallback; } };
export const hand = p => p.getComponent("minecraft:equippable")?.getEquipment(EquipmentSlot.Mainhand);
export const health = c => c.getDynamicProperty(HP) ?? CARS[c.typeId].hp;
/** Does it have this upgrade? They are properties of the entity, so everybody sees them. */
export const has = (c, k) => CARS[c.typeId].kind === "car" && c.getProperty("wl:" + k) === true;
export const full = c => CARS[c.typeId].hp * (has(c, "armor_plates") ? 1 + UP.plates : 1);
export const rounds = c => c.getDynamicProperty(ROUNDS) ?? 0;
export const fuel = c => c.getDynamicProperty(FUEL) ?? 0;                    // in blocks
export const tank = c => CARS[c.typeId].can * CARS[c.typeId].cans;
export const riders = c => c.getComponent("minecraft:rideable")?.getRiders() ?? [];
export const say = (p, t) => p.onScreenDisplay.setActionBar(t);
const percent = (c, n = Math.max(0, health(c)) / full(c)) => Math.ceil(n * 100);
export const status = c => { const f = percent(c, fuel(c) / tank(c)), h = percent(c); return `§7${CARS[c.typeId].electric ? "Battery" : "Fuel"} ${f <= 15 ? "§c" : "§f"}${f}%    §7${CARS[c.typeId].kind === "car" ? "Car" : "Body"} ${h <= 25 ? "§c" : "§f"}${h}%${has(c, "roof_gun") ? `    §7Gun ${rounds(c) ? "§f" : "§c"}${rounds(c)}` : ""}`; };

/** Electric ones are found like this: nobody can use them before the repair. */
export const broken = c => !!R.needs[c.typeId] && c.getDynamicProperty("wl:broken") === true;
export function wreck(c) { c.setDynamicProperty("wl:broken", true); c.setDynamicProperty(HP, Math.floor(CARS[c.typeId].hp * R.broken.hp)); c.setDynamicProperty(FUEL, 0); }
/** One tap repairs it, for whoever has everything. */
function revive(p, c) {
  if (system.currentTick - (used.get(p.id) ?? -9) < 4) return;
  used.set(p.id, system.currentTick);
  const d = CARS[c.typeId], needs = Object.entries(R.needs[c.typeId]), free = p.getGameMode() === "Creative";
  if (!free && needs.some(([k, n]) => count(p, k) < n)) return say(p, `§eBroken. To repair it, bring ${needs.map(([k, n]) => `${n}x ${NAMES[k]}`).join(", ")}, then tap it`);
  if (!free) for (const [k, n] of needs) take(p, k, n);
  c.setDynamicProperty("wl:broken", undefined);
  c.setDynamicProperty(HP, Math.max(health(c), Math.floor(d.hp * R.broken.after)));
  c.setDynamicProperty(FUEL, Math.floor(tank(c) * R.broken.charge));
  gain(p, "mechanics", R.broken.xp);
  c.dimension.playSound("random.anvil_use", c.location, { volume: 0.8, pitch: 1.1 });
  c.dimension.playSound("beacon.activate", c.location, { volume: 0.7, pitch: 1.6 });
  attempt(() => c.dimension.spawnParticle("minecraft:critical_hit_emitter", { x: c.location.x, y: c.location.y + 1, z: c.location.z }));
  say(p, "§aIt runs again! Tap it to get in");
}

export function damageCar(c, n) {
  const before = health(c), now = Math.max(0, before - n);
  c.setDynamicProperty(HP, now);
  if (before > 0 && now <= 0) {
    c.dimension.playSound("wl.crash", c.location, { volume: 1.5, pitch: 0.7 });
    attempt(() => c.dimension.spawnParticle("minecraft:large_explosion", c.location));
  }
}

// ---- driving ----
/** Moves o[key] towards a goal. The change builds up by jerk a tick to at most `by`, and fades out before it gets there. The same sums as car/ease on Java. */
export function ease(o, key, rate, to, by, jerk, near) {
  const d = to - o[key]; let want = Math.floor(d / near), r = o[rate] ?? 0;
  if (d > 0 && want < 1) want = 1;
  want = Math.max(-by, Math.min(by, want));
  r += Math.max(-jerk, Math.min(jerk, want - r));
  if (d >= 0 && r > d || d <= 0 && r < d) r = d;
  o[rate] = r;
  o[key] += r;
}
/** The pedals for one tick. Forward and back speed up gently, against the way it rolls they brake, and without them it rolls out. */
export function pedals(o, key, push, top, d) {
  const v = o[key];
  if (push > 0 && v >= 0 && v <= top) return ease(o, key, "acc", top, d.accel, d.jerk, R.near);
  if (push < 0 && v <= 0) return ease(o, key, "acc", -R.reverse, d.accel, d.jerk, R.near);
  o.acc = 0;
  if (push > 0 && v > 0) o[key] = Math.max(top, v - R.soften);
  else o[key] = Math.sign(v) * Math.max(0, Math.abs(v) - (push ? d.brake : R.drag + Math.floor(Math.abs(v) / R.roll)));
}
export const angle = a => ((a + 1800) % 3600 + 3600) % 3600 - 1800;
/** How far it can turn in a tick: hardly when it crawls, and wider when it is fast. */
export const grip = (v, turn) => Math.floor(Math.abs(v) > R.grip ? turn * R.grip / Math.abs(v) : Math.min(turn, Math.abs(v) / 6));
/** Turns towards an angle that is `a` away. The turn builds up and fades out like everything else. Gives back how far it turned. */
export function steer(s, a, rate, turn, swing = Math.max(2, Math.floor(turn / 6)), near = 6) {
  const o = { y: 0, r: s.str ?? 0 };
  ease(o, "y", "r", a, rate, swing, near);
  s.str = o.r;
  s.yaw = angle(s.yaw + o.y);
  return o.y;
}
/** Anything solid right in front? A nose that points down to land is fine: how hard it touches the ground is up to touch() in fly.js. */
export function nose(c, s, d) {
  const yaw = s.yaw * Math.PI / 1800, pit = d.kind === "plane" ? Math.min(s.pit, 50) * Math.PI / 1800 : 0, far = d.nose + s.spd / 1000, a = c.location;
  for (const x of [-0.6, 0, 0.6]) {
    const f = far * Math.cos(pit) + 1.3 * Math.sin(pit), at = { x: a.x - Math.sin(yaw) * f + Math.cos(yaw) * x, y: a.y + 1.3 * Math.cos(pit) - far * Math.sin(pit), z: a.z + Math.cos(yaw) * f + Math.sin(yaw) * x };
    const b = attempt(() => c.dimension.getBlock(at));
    if (b && !passable(b)) return true;
  }
  return false;
}
// ---- the Drill Rig: everything in front of it, layer by layer. Straight on, or a block up or down where the driver looks ----
const ROCK = /^minecraft:((infested_|smooth_|polished_)?(stone|deepslate|cobblestone|mossy_cobblestone|cobbled_deepslate|granite|diorite|andesite|basalt|blackstone|sandstone|red_sandstone)|tuff|calcite|dripstone_block|pointed_dripstone|dirt|coarse_dirt|dirt_with_roots|grass_block|podzol|mycelium|grass_path|farmland|gravel|clay|mud|sand|red_sand|suspicious_sand|suspicious_gravel|soul_sand|soul_soil|snow|snow_layer|powder_snow|ice|packed_ice|blue_ice|netherrack|end_stone|magma|amethyst_block|budding_amethyst|hardened_clay|\w*terracotta|\w*_ore|raw_\w+_block|ancient_debris|\w*leaves\w*)$|^wl:\w+_ore$/, TOUGH = /deepslate|_ore$|ancient|basalt/;
let pick;
function mined(b) { try { return world.getLootTableManager().generateLootFromBlock(b, pick ??= new ItemStack("minecraft:diamond_pickaxe")) ?? []; } catch { return []; } }
/** What came out goes to the driver, then into the trunk, and what doesn't fit lies on the ground. */
function stow(c, driver, items) {
  const bags = [driver.getComponent("minecraft:inventory")?.container, c.getComponent("minecraft:inventory")?.container];
  for (let it of items) { for (const b of bags) if (it && b) it = b.addItem(it); if (it) c.dimension.spawnItem(it, driver.location); }
}
/** Gives back the most speed it may have while it drills. */
function drill(c, s, d, driver, go) {
  const D = R.drill, dim = c.dimension;
  const spin = on => { if (s.spin !== on) { s.spin = on; attempt(() => c.setProperty("wl:on", +on)); } };
  if (s.dig > 0 && --s.dig > 0) return s.slow ? D.slow : D.speed;
  if (!go || !driver || safe(dim, c.location, 4)) { spin(false); return 0; }
  const a = c.location, yaw = s.yaw * Math.PI / 1800, look = keys.look(driver).x, rows = look >= D.steep ? [2.1, 1.1, 0.1, -0.9] : look <= -D.steep ? [1.1, 2.1, 3.1] : [0.1, 1.1, 2.1], got = [];
  let n = 0, hard = 0;
  for (const z of [0.1, D.to * 0.55, D.to]) for (const y of rows) for (const w of [-1, -0.5, 0, 0.5, 1]) attempt(() => {
    const f = d.nose + z, x = w * D.wide, b = dim.getBlock({ x: a.x - Math.sin(yaw) * f + Math.cos(yaw) * x, y: a.y + y, z: a.z + Math.cos(yaw) * f + Math.sin(yaw) * x });
    if (!b || b.isAir || !ROCK.test(b.typeId)) return;
    n++; if (TOUGH.test(b.typeId)) hard++;
    got.push(...mined(b));
    if (n % 3 === 1) attempt(() => dim.spawnParticle("minecraft:basic_smoke_particle", b.center()));
    b.setType("minecraft:air");
  });
  if (!n) { spin(false); return 0; }
  spin(true); stow(c, driver, got);
  s.dig = hard ? D.hard : D.every; s.slow = hard > 0;
  c.setDynamicProperty(FUEL, Math.max(0, fuel(c) - n * D.fuel));
  s.bore = (s.bore ?? 0) + n;
  if (s.bore >= D.wear) { damageCar(c, Math.floor(s.bore / D.wear)); s.bore %= D.wear; }
  dim.playSound("block.grindstone.use", a, { volume: 0.7, pitch: 0.6 }); dim.playSound("dig.stone", a, { volume: 1, pitch: 0.6 });
  return s.slow ? D.slow : D.speed;
}
const busy = new Map();                                                    // cars with a driver, or still rolling

function drive(c) {
  const d = CARS[c.typeId], driver = riders(c).find(p => p.typeId === "minecraft:player"), here = c.location;
  if (d.electric && broken(c)) {                                                       // however they got in: out again, and hear what it needs
    c.getComponent("minecraft:rideable").ejectRiders();
    busy.delete(c.id);
    if (driver) revive(driver, c);
    return;
  }
  let s = state.get(c.id);
  if (!s) state.set(c.id, s = { spd: 0, acc: 0, str: 0, yaw: c.getRotation().y * 10, px: here.x, pz: here.z, was: 0, sound: 0, trip: 0 });
  if (s.spd === 0 && !s.moving) {
    s.yaw = c.getRotation().y * 10;
    if (!driver) { s.was = 0; busy.delete(c.id); return; }                             // parked
  }
  const hp = health(c), gas = fuel(c), works = !!driver && hp > 0 && gas > 0, input = driver ? keys.read(driver) : { x: 0, y: 0 };
  const went = Math.hypot(here.x - s.px, here.z - s.pz) * 1000;
  let top = hp <= 0 ? 0 : d.max * (1 + (driver ? perk(driver, "speed") : 0)) * (hp <= full(c) / 4 ? 0.6 : 1);
  if (c.isInWater) top = Math.min(top, 150);
  // did it get as far as it should have? Then nothing was in the way
  if (went > 3000) s.spd = s.acc = 0;                                                  // teleported
  else if (s.moving && Math.abs(s.spd) > 60) {
    if (went < Math.abs(s.spd) * 0.45) { if (++s.held > 1) crash(c, s, driver); }
    else { s.held = 0; if (went < Math.abs(s.spd) * 0.77) s.spd *= 0.93; }
  } else s.held = 0;
  if (d.drill) { const most = drill(c, s, d, driver, works && input.y > 0.1); if (most) { top = Math.min(top, most); s.spd = Math.min(s.spd, top); } }
  if (s.spd > 0 && nose(c, s, d)) crash(c, s, driver);

  // the car comes around to where the driver looks, and to the side the stick is held to
  const push = !works ? 0 : input.y > 0.1 ? 1 : input.y < -0.1 ? -1 : 0, side = driver && push >= 0 && Math.abs(input.x) > 0.2 ? input.x : 0;
  // nitro: jump, or let go of forward and push it again right away
  if (driver && has(c, "nitro")) {
    const f = push > 0;
    if (f && !s.nit && (s.again > 0 && !s.fwd || keys.up(driver))) { s.nit = UP.nitro.last; s.again = 0; c.dimension.playSound("wl.crash", here, { volume: 0.5, pitch: 2 }); c.dimension.playSound("random.fizz", here, { volume: 1, pitch: 0.7 }); }
    s.again = s.fwd && !f ? UP.nitro.twice : Math.max(0, (s.again ?? 0) - 1);
    s.fwd = f;
  }
  const boost = s.nit > 0;
  if (boost) {
    top *= UP.nitro.top;
    const back = d.nose + 0.4, r = s.yaw * Math.PI / 1800;
    attempt(() => c.dimension.spawnParticle("minecraft:basic_flame_particle", { x: here.x + Math.sin(r) * back, y: here.y + 0.6, z: here.z - Math.cos(r) * back }));
    if (--s.nit === 0) s.nit = -UP.nitro.rest;
  } else if (s.nit < 0) s.nit++;
  let a = 0;
  if (push || side) a = angle(keys.look(driver).y * 10 - (side ? Math.max(-600, Math.min(600, Math.atan2(side, Math.max(0, input.y)) * 1800 / Math.PI)) : 0) - s.yaw);
  if (Math.abs(a) > (side ? 1500 : 1000)) a = 0;                                       // looking back over the shoulder
  if (push > 0 && Math.abs(a) > 300) top = Math.min(top, Math.max(R.corner, top * 0.55));     // slows down for a sharp turn
  pedals(s, "spd", push, top, boost ? { ...d, accel: d.accel * UP.nitro.push, jerk: d.jerk * UP.nitro.push } : d);
  if (s.spd === 0) s.str = 0; else steer(s, a, grip(s.spd, d.turn), d.turn);

  // off it goes. The push wipes out the game's own pull down, so falling is worked out here
  s.fall = c.isOnGround ? 0.08 : c.isInWater ? 0.05 : Math.min(3, ((s.fall ?? 0) + 0.08) * 0.98);
  if (s.spd !== 0 || s.moving) {
    const r = s.yaw * Math.PI / 1800;
    c.clearVelocity();
    c.applyImpulse({ x: -Math.sin(r) * s.spd / 1000, y: -s.fall, z: Math.cos(r) * s.spd / 1000 });
    c.setRotation({ x: 0, y: s.yaw / 10 });
  }
  s.moving = s.spd !== 0; s.px = here.x; s.pz = here.z;

  // fuel, wear, experience, running things over, sound and dashboard
  const v = Math.abs(s.spd);
  s.was = v;
  if (push && v) c.setDynamicProperty(FUEL, Math.max(0, gas - v / 1000 * (boost ? UP.nitro.burn : 1) * (1 - perk(driver, "fuel"))));
  s.far = (s.far ?? c.getDynamicProperty(FAR) ?? 0) + v / 1000;
  if (s.far >= R.wear) { s.far = 0; damageCar(c, 1); }
  if (!driver) return;
  s.trip += v / 1000;
  if (s.trip >= SKILL_RULES.xp.trip) { s.trip -= SKILL_RULES.xp.trip; gain(driver, "driving", SKILL_RULES.xp.drive); }
  if (v >= R.ram && system.currentTick % 2) s.spd *= ram(c, driver, v);
  if (works && (s.sound -= 1 + v / 900) <= 0) { s.sound = 18; c.dimension.playSound(d.electric ? "wl.whine" : "wl.engine", here, { volume: d.electric ? 0.35 : 0.7, pitch: 0.75 * (1 + v / 900) }); }
  if (system.currentTick % 4 === 0 && !GUNS[hand(driver)?.typeId]) say(driver, hp <= 0 ? "§cBroken down. Fix it with a Repair Kit, steel or scrap" : gas <= 0 && d.electric ? "§cThe battery is empty. Park it at a Charging Station, or use a Car Battery on it" : gas <= 0 ? "§cOut of fuel. Get out and use a Fuel Can on it" : `§e${Math.round(v * 0.072)} km/h    ${status(c)}${has(c, "nitro") ? s.nit ? "    §8Nitro" : "    §bNitro" : ""}${tail(driver)}`);
}
function crash(c, s, driver) {
  const v = Math.abs(s.spd);
  s.spd = s.acc = s.str = s.held = 0;
  if (v < R.bump.hurts) return;                                                       // just a bump
  damageCar(c, Math.floor((v - R.bump.free) / R.bump.per * (1 - (driver ? perk(driver, "crash") : 0))));
  c.dimension.playSound("wl.crash", c.location, { volume: 1.5 });
}
// a phone only reports sneak as a short tap, however long the finger stays down: a tap counts for a while
const sneaks = new Map(), TAP = 12;
world.afterEvents.playerButtonInput.subscribe(({ player }) => sneaks.set(player.id, system.currentTick), { buttons: [InputButton.Sneak], state: ButtonState.Pressed });
world.afterEvents.playerLeave.subscribe(({ playerId }) => sneaks.delete(playerId));
/** Which way the driver pushes: y is forward. */
export const keys = { read: p => p.inputInfo.getMovementVector(), up: p => p.inputInfo.getButtonState(InputButton.Jump) === ButtonState.Pressed, down: p => p.inputInfo.getButtonState(InputButton.Sneak) === ButtonState.Pressed || system.currentTick - (sneaks.get(p.id) ?? -99) < TAP, look: p => p.getRotation() };

/** Runs over what is in front. Gives back how much of its speed it keeps. */
export function ram(c, driver, speed) {
  let keep = 1;
  const spare = has(c, "spiked_ram") ? UP.ram.spare : 1, harder = spare > 1 ? UP.ram.damage : 1;
  const a = c.location, v = c.getVelocity(), n = Math.hypot(v.x, v.z), r = c.getRotation().y * Math.PI / 180, dir = n > 0.05 ? { x: v.x / n, z: v.z / n } : { x: -Math.sin(r), z: Math.cos(r) };
  for (const e of c.dimension.getEntities({ location: { x: a.x + dir.x * 1.3, y: a.y + 0.3, z: a.z + dir.z * 1.3 }, maxDistance: 2, families: ["monster"] })) attempt(() => {
    if (system.currentTick - (struck.get(e.id) ?? -99) < 10 || !(e.getComponent("minecraft:health")?.currentValue > 0)) return;
    struck.set(e.id, system.currentTick);
    const big = e.typeId === "wl:tank";
    c.dimension.playSound("wl.ram", e.location, { volume: 1.2 });
    hurt(e, Math.floor(speed * CARS[c.typeId].ram * harder / 1000), driver);
    if (!big) attempt(() => e.applyKnockback({ x: dir.x * speed / 500, z: dir.z * speed / 500 }, 0.45));
    damageCar(c, Math.floor((big ? R.hits.ram_tank : R.hits.ram) / spare));
    gain(driver, "driving", (big ? R.hits.ram_tank : R.hits.ram) * SKILL_RULES.xp.ram);
    keep *= 1 - (big ? 0.55 : 0.06) / spare;
  });
  return keep;
}

// ---- twice a second: zombies pull a car with people in it apart, unless it is on the move ----
function half() {
  for (const [id, t] of struck) if (system.currentTick - t > 40) struck.delete(id);
  each(c => {
    const people = riders(c), a = c.location;
    for (const p of people) p.addEffect("resistance", 40, { amplifier: 1, showParticles: false });
    if (people.length && health(c) > 0 && (state.get(c.id)?.was ?? 0) < R.ram) {
      const n = c.dimension.getEntities({ location: a, maxDistance: 2.6, families: ["wl_undead"] }).reduce((q, e) => q + (MOBS[e.typeId]?.dig ?? 1), 0);
      if (n) { damageCar(c, n); c.dimension.playSound("mob.zombie.wood", a, { volume: 0.6, pitch: 0.7 }); }
    }
    if (people.length && health(c) > 0 && rounds(c) > 0 && has(c, "roof_gun")) shoot(c);
    if (broken(c) || health(c) <= full(c) / 4) attempt(() => c.dimension.spawnParticle(health(c) <= 0 ? "minecraft:campfire_smoke_particle" : "minecraft:basic_smoke_particle", { x: a.x, y: a.y + 1.3, z: a.z }));
  });
}
/** The gun on the roof picks its own targets, like a turret. */
function shoot(c) {
  const dim = c.dimension, a = c.location, yaw = c.getRotation().y, r = yaw * Math.PI / 180, [up, fore] = UP.gun.at[c.typeId], from = { x: a.x - Math.sin(r) * fore, y: a.y + up, z: a.z + Math.cos(r) * fore };
  const near = dim.getEntities({ location: a, maxDistance: UP.gun.range, families: ["monster"], excludeTags: ["wl.tread"] }).filter(e => e.getComponent("minecraft:health")?.currentValue > 0).map(e => { const to = e.getHeadLocation(); return { e, to, d: Math.hypot(to.x - from.x, to.y - from.y, to.z - from.z) }; }).sort((p, q) => p.d - q.d).slice(0, 6);
  const t = near.find(q => !shielded(q.e, { x: q.to.x - from.x, y: 0, z: q.to.z - from.z }) && !blocked(dim, from, q.to, 0.4));
  if (!t) return;
  c.setDynamicProperty(ROUNDS, rounds(c) - 1);
  c.setProperty("wl:aim", Math.round(angle(Math.atan2(from.x - t.to.x, t.to.z - from.z) * 1800 / Math.PI - yaw * 10) / 10));
  dim.playSound("wl.turret", from, { volume: 2 });
  attempt(() => dim.spawnParticle("minecraft:critical_hit_emitter", t.to));
  hurt(t.e, UP.gun.damage);
}
export function each(f, family = "wl_car") { for (const c of all(family)) attempt(() => f(c)); }

// ---- using things on it ----
const used = new Map();
const useful = (id, c) => id === "wl:fuel_can" || id in R.fix || id in UP.names || id === "wl:ammo_rifle" && has(c, "roof_gun") || id === "wl:battery" && !!CARS[c.typeId].electric;
/** Fuel and repairs. A click can arrive in more than one way, so only the first in a moment counts. */
export function useCar(p, c) {
  if (system.currentTick - (used.get(p.id) ?? -9) < 4) return;
  used.set(p.id, system.currentTick);
  const held = hand(p)?.typeId, d = CARS[c.typeId], key = held?.slice(3);
  if (held === "wl:battery" && d.electric) {
    if (fuel(c) > tank(c) * (1 - R.charge)) return say(p, "§eThe battery is full");
    take(p, key, 1);
    c.setDynamicProperty(FUEL, fuel(c) + tank(c) * R.charge);
    c.dimension.playSound("beacon.activate", c.location, { volume: 0.6, pitch: 1.8 });
  } else if (held === "wl:fuel_can") {
    if (d.electric) return say(p, "§eIt runs on electricity. Park it at a Charging Station");
    if (tank(c) - fuel(c) < d.can / 2) return say(p, "§eThe tank is full");
    take(p, key, 1);
    give(p, "empty_can", 1);
    c.setDynamicProperty(FUEL, Math.min(tank(c), fuel(c) + d.can));
    c.dimension.playSound("bucket.empty_water", c.location, { pitch: 0.8 });
  } else if (held in UP.names) {
    if (!UP.names[held].fits.includes(c.typeId)) return say(p, `§e${UP.names[held].name} does not fit the ${d.name}`);
    if (has(c, key)) return say(p, "§eIt already has that");
    take(p, key, 1);
    c.setProperty(held, true);
    if (key === "armor_plates") c.setDynamicProperty(HP, Math.max(0, health(c)) + d.hp * UP.plates);
    c.dimension.playSound("random.anvil_use", c.location, { volume: 0.8, pitch: 0.9 });
    return say(p, `§a${UP.names[held].name} fitted`);
  } else if (held === "wl:ammo_rifle" && has(c, "roof_gun")) {
    const n = Math.min(count(p, "ammo_rifle"), UP.gun.rounds - rounds(c), 64);
    if (n <= 0) return say(p, "§eThe gun is full");
    take(p, "ammo_rifle", n);
    c.setDynamicProperty(ROUNDS, rounds(c) + n);
    c.dimension.playSound("wl.reload_end", c.location);
  } else if (held in R.fix) {
    if (health(c) >= full(c)) return say(p, "§eNothing to repair");
    take(p, key, 1);
    const was = health(c), now = Math.min(full(c), was + Math.floor(R.fix[held] * (1 + perk(p, "fix"))));
    c.setDynamicProperty(HP, now);
    gain(p, "mechanics", Math.floor((now - was) / SKILL_RULES.xp.fix));
    c.dimension.playSound("random.anvil_use", c.location, { volume: 0.6, pitch: 1.3 });
  } else return;
  say(p, status(c));
}

/** Back into the bag, with its fuel and damage. */
export function packCar(p, c) {
  if (riders(c).length) return say(p, "§eSomeone is still in it");
  const trunk = c.getComponent("minecraft:inventory")?.container;
  if (trunk && trunk.emptySlotsCount < trunk.size) return say(p, "§eEmpty the trunk first");
  const it = new ItemStack(c.typeId);
  it.setDynamicProperty(HP, health(c));
  it.setDynamicProperty(FUEL, fuel(c));
  if (broken(c)) it.setDynamicProperty("wl:broken", true);
  const ups = Object.keys(UP.names).filter(k => has(c, k.slice(3)));
  if (ups.length) { it.setDynamicProperty("wl:ups", ups.join(",")); it.setDynamicProperty(ROUNDS, rounds(c)); }
  it.setLore(["§r§7" + status(c), ...(broken(c) ? ["§r§cBroken"] : []), ...ups.map(k => "§r§b" + UP.names[k].name)]);
  c.dimension.spawnItem(it, { x: c.location.x, y: c.location.y + 0.6, z: c.location.z });
  c.dimension.playSound("random.anvil_land", c.location, { volume: 0.4, pitch: 1.4 });
  state.delete(c.id);
  c.remove();
}

export const carComponent = {
  onUseOn({ source, block, blockFace, itemStack }) {
    const step = { Up: [0, 1, 0], Down: [0, -2, 0], North: [0, 0, -1], South: [0, 0, 1], East: [1, 0, 0], West: [-1, 0, 0] }[blockFace], l = block.location, dim = block.dimension;
    const at = { x: l.x + step[0] + 0.5, y: l.y + step[1], z: l.z + step[2] + 0.5 };
    if (!attempt(() => dim.getBlock(at).isAir || dim.getBlock(at).isLiquid)) return;
    const hp = itemStack.getDynamicProperty(HP), gas = itemStack.getDynamicProperty(FUEL), ups = itemStack.getDynamicProperty("wl:ups"), shots = itemStack.getDynamicProperty(ROUNDS), dead = itemStack.getDynamicProperty("wl:broken"), id = itemStack.typeId;
    system.run(() => {
      if (hand(source)?.typeId !== id) return;
      source.getComponent("minecraft:equippable").setEquipment(EquipmentSlot.Mainhand);
      const c = dim.spawnEntity(id, at);
      if (hp !== undefined) c.setDynamicProperty(HP, hp);
      if (gas !== undefined) c.setDynamicProperty(FUEL, gas);
      if (dead) c.setDynamicProperty("wl:broken", true);
      if (shots) c.setDynamicProperty(ROUNDS, shots);
      for (const k of ups?.split(",") ?? []) c.setProperty(k, true);
      c.setRotation({ x: 0, y: source.getRotation().y });
      dim.playSound("random.anvil_land", at, { volume: 0.5, pitch: 0.8 });
      say(source, dead ? "§eBroken. Tap it to see what it needs" : `§e${CARS[id].electric ? "Park it at a Charging Station" : "Fill it with a Fuel Can"}, then get in${/bike$/.test(id) ? "" : ". Sneak and use it to open the trunk"}`);
    });
  },
};

export function startCars() {
  // looks for cars that somebody got into. Only those cost something every tick
  system.runInterval(() => each(c => { if (CARS[c.typeId].kind === "car" && !busy.has(c.id) && riders(c).length) busy.set(c.id, c); }), 4);
  system.runInterval(() => { for (const [id, c] of busy) if (c.isValid) attempt(() => drive(c)); else { busy.delete(id); state.delete(id); } }, 1);
  system.runInterval(half, 10);
  world.beforeEvents.playerInteractWithEntity.subscribe(e => {
    if (R.needs[e.target.typeId] && !e.player.isSneaking && broken(e.target)) {
      e.cancel = true;
      const { player, target } = e;
      system.run(() => attempt(() => revive(player, target)));
      return;
    }
    if (!CARS[e.target.typeId] || e.player.isSneaking || !useful(e.itemStack?.typeId, e.target)) return;
    e.cancel = true;
    const { player, target } = e;
    system.run(() => attempt(() => useCar(player, target)));
  });
  world.afterEvents.entityHitEntity.subscribe(({ damagingEntity: p, hitEntity: c }) => {
    if (!CARS[c?.typeId] || p.typeId !== "minecraft:player" || riders(c).some(r => r.id === p.id)) return;
    if (p.isSneaking) packCar(p, c);
    else if (R.needs[c.typeId] && broken(c)) revive(p, c);
    else if (useful(hand(p)?.typeId, c)) useCar(p, c);
    else say(p, "§eSneak and punch to pick it up");
  });
}
