import { ButtonState, EquipmentSlot, InputButton, ItemStack, system, world } from "@minecraft/server";
import { CARS, CAR_RULES as R, GUNS, MOBS, SKILL_RULES } from "./config.js";
import { hurt } from "./guns.js";
import { all } from "./roster.js";
import { gain, perk, tail } from "./skills.js";
import { count, give, take } from "./util.js";

// The game steers a car like a horse: it goes where the driver looks. This file decides how fast, and what that costs.
const HP = "wl:hp", FUEL = "wl:fuel", FAR = "wl:far";
const UNIT = 1 / 2158;         // a movement value of 1 is 2.158 blocks per tick, the same as for horses
const STEP = 2;                // ticks between two looks at a car
export const state = new Map(); const struck = new Map();
export const attempt = (f, fallback) => { try { return f(); } catch { return fallback; } };
export const hand = p => p.getComponent("minecraft:equippable")?.getEquipment(EquipmentSlot.Mainhand);
export const health = c => c.getDynamicProperty(HP) ?? CARS[c.typeId].hp;
export const fuel = c => c.getDynamicProperty(FUEL) ?? 0;                    // in blocks
export const tank = c => CARS[c.typeId].can * CARS[c.typeId].cans;
export const riders = c => c.getComponent("minecraft:rideable")?.getRiders() ?? [];
export const say = (p, t) => p.onScreenDisplay.setActionBar(t);
const percent = (c, n = Math.max(0, health(c)) / CARS[c.typeId].hp) => Math.ceil(n * 100);
export const status = c => { const f = percent(c, fuel(c) / tank(c)), h = percent(c); return `§7Fuel ${f <= 15 ? "§c" : "§f"}${f}%    §7${CARS[c.typeId].kind === "car" ? "Car" : "Body"} ${h <= 25 ? "§c" : "§f"}${h}%`; };

export function damageCar(c, n) {
  const before = health(c), now = Math.max(0, before - n);
  c.setDynamicProperty(HP, now);
  if (before > 0 && now <= 0) {
    c.dimension.playSound("wl.crash", c.location, { volume: 1.5, pitch: 0.7 });
    attempt(() => c.dimension.spawnParticle("minecraft:large_explosion", c.location));
  }
}

// ---- driving ----
function drive(c) {
  const d = CARS[c.typeId], driver = riders(c)[0];
  let s = state.get(c.id);
  if (!s) state.set(c.id, s = { gas: 0, at: c.location, was: 0, sound: 0 });
  const move = c.getComponent("minecraft:movement"), here = c.location;
  const speed = Math.hypot(here.x - s.at.x, here.z - s.at.z) / STEP * 1000;          // 1/1000 block per tick, like the numbers in config.js
  s.at = here;
  if (!driver) { if (s.gas !== 0 || move.currentValue !== 0) { s.gas = 0; move.setCurrentValue(0); } s.was = s.before = 0; return; }
  const input = keys.read(driver), works = health(c) > 0 && fuel(c) > 0;
  let top = d.max * (1 + perk(driver, "speed")) * (health(c) <= d.hp / 4 ? 0.6 : 1);
  if (c.isInWater) top = Math.min(top, 150);
  if (!works) s.gas = 0;
  else if (input.y > 0.1) s.gas = Math.min(top, Math.max(s.gas, 120) + d.accel * STEP);
  else if (input.y < -0.1) s.gas = R.reverse * 2;                                    // going backwards the game halves it
  else s.gas = 0;                                                                    // without this, A and D alone would slide it sideways
  if (speed > 1500) { s.was = s.before = 0; return; }                                           // teleported
  const peak = Math.max(s.was, s.before ?? 0);                                       // the look in between can catch it halfway through the impact
  if (peak > 350 && speed < peak * 0.3 && input.y > 0.1) {                           // ran into something
    damageCar(c, Math.floor((peak - 200) / 20 * (1 - perk(driver, "crash"))));
    c.dimension.playSound("wl.crash", here, { volume: 1.5 });
    s.gas = 0;
    s.was = 0;
  }
  s.before = s.was;
  s.was = speed;
  move.setCurrentValue(speedValue(s.gas));
  if (works && Math.abs(input.y) > 0.1) c.setDynamicProperty(FUEL, Math.max(0, fuel(c) - speed * STEP / 1000 * (1 - perk(driver, "fuel"))));
  const far = (c.getDynamicProperty(FAR) ?? 0) + speed * STEP / 1000;
  c.setDynamicProperty(FAR, far >= R.wear ? 0 : far);
  if (far >= R.wear) damageCar(c, 1);
  s.trip = (s.trip ?? 0) + speed * STEP / 1000;
  if (s.trip >= SKILL_RULES.xp.trip) { s.trip -= SKILL_RULES.xp.trip; gain(driver, "driving", SKILL_RULES.xp.drive); }
  if (speed >= R.ram) ram(c, driver, speed, s);
  if (works && (s.sound -= STEP * (1 + speed / 900)) <= 0) { s.sound = 18; c.dimension.playSound("wl.engine", here, { volume: 0.7, pitch: 0.75 * (1 + speed / 900) }); }
  if (system.currentTick % 4 < STEP && !GUNS[hand(driver)?.typeId]) say(driver, health(c) <= 0 ? "§cBroken down. Fix it with a Repair Kit, steel or scrap" : fuel(c) <= 0 ? "§cOut of fuel. Get out and use a Fuel Can on it" : `§e${Math.round(speed * 0.072)} km/h    ${status(c)}${tail(driver)}`);
}
/** Turns 1/1000 blocks per tick into the game's movement value. */
export const speedValue = v => v * UNIT;
// a phone only reports sneak as a short tap, however long the finger stays down: a tap counts for a while
const sneaks = new Map(), TAP = 12;
world.afterEvents.playerButtonInput.subscribe(({ player }) => sneaks.set(player.id, system.currentTick), { buttons: [InputButton.Sneak], state: ButtonState.Pressed });
world.afterEvents.playerLeave.subscribe(({ playerId }) => sneaks.delete(playerId));
/** Which way the driver pushes: y is forward. */
export const keys = { read: p => p.inputInfo.getMovementVector(), up: p => p.inputInfo.getButtonState(InputButton.Jump) === ButtonState.Pressed, down: p => p.inputInfo.getButtonState(InputButton.Sneak) === ButtonState.Pressed || system.currentTick - (sneaks.get(p.id) ?? -99) < TAP, look: p => p.getRotation() };

export function ram(c, driver, speed, s) {
  const a = c.location, v = c.getVelocity(), n = Math.hypot(v.x, v.z), r = c.getRotation().y * Math.PI / 180, dir = n > 0.05 ? { x: v.x / n, z: v.z / n } : { x: -Math.sin(r), z: Math.cos(r) };
  for (const e of c.dimension.getEntities({ location: { x: a.x + dir.x * 1.3, y: a.y + 0.3, z: a.z + dir.z * 1.3 }, maxDistance: 2, families: ["monster"] })) attempt(() => {
    if (system.currentTick - (struck.get(e.id) ?? -99) < 10 || !(e.getComponent("minecraft:health")?.currentValue > 0)) return;
    struck.set(e.id, system.currentTick);
    const big = e.typeId === "wl:tank";
    c.dimension.playSound("wl.ram", e.location, { volume: 1.2 });
    hurt(e, Math.floor(speed * CARS[c.typeId].ram / 1000), driver);
    if (!big) attempt(() => e.applyKnockback({ x: dir.x * speed / 500, z: dir.z * speed / 500 }, 0.45));
    damageCar(c, big ? R.hits.ram_tank : R.hits.ram);
    gain(driver, "driving", (big ? R.hits.ram_tank : R.hits.ram) * SKILL_RULES.xp.ram);
    s.gas *= big ? 0.45 : 0.94;
  });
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
    if (health(c) <= CARS[c.typeId].hp / 4) attempt(() => c.dimension.spawnParticle(health(c) <= 0 ? "minecraft:campfire_smoke_particle" : "minecraft:basic_smoke_particle", { x: a.x, y: a.y + 1.3, z: a.z }));
  });
}
export function each(f, family = "wl_car") { for (const c of all(family)) attempt(() => f(c)); }

// ---- using things on it ----
const used = new Map();
const useful = id => id === "wl:fuel_can" || id in R.fix;
/** Fuel and repairs. A click can arrive in more than one way, so only the first in a moment counts. */
export function useCar(p, c) {
  if (system.currentTick - (used.get(p.id) ?? -9) < 4) return;
  used.set(p.id, system.currentTick);
  const held = hand(p)?.typeId, d = CARS[c.typeId], key = held?.slice(3);
  if (held === "wl:fuel_can") {
    if (tank(c) - fuel(c) < d.can / 2) return say(p, "§eThe tank is full");
    take(p, key, 1);
    give(p, "empty_can", 1);
    c.setDynamicProperty(FUEL, Math.min(tank(c), fuel(c) + d.can));
    c.dimension.playSound("bucket.empty_water", c.location, { pitch: 0.8 });
  } else if (held in R.fix) {
    if (health(c) >= d.hp) return say(p, "§eNothing to repair");
    take(p, key, 1);
    const was = health(c), now = Math.min(d.hp, was + Math.floor(R.fix[held] * (1 + perk(p, "fix"))));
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
  it.setLore(["§r§7" + status(c)]);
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
    const hp = itemStack.getDynamicProperty(HP), gas = itemStack.getDynamicProperty(FUEL), id = itemStack.typeId;
    system.run(() => {
      if (hand(source)?.typeId !== id) return;
      source.getComponent("minecraft:equippable").setEquipment(EquipmentSlot.Mainhand);
      const c = dim.spawnEntity(id, at);
      if (hp !== undefined) c.setDynamicProperty(HP, hp);
      if (gas !== undefined) c.setDynamicProperty(FUEL, gas);
      c.setRotation({ x: 0, y: source.getRotation().y });
      dim.playSound("random.anvil_land", at, { volume: 0.5, pitch: 0.8 });
      say(source, `§eFill it with a Fuel Can, then get in${id === "wl:bike" ? "" : ". Sneak and use it to open the trunk"}`);
    });
  },
};

export function startCars() {
  system.runInterval(() => each(c => { if (CARS[c.typeId].kind === "car") drive(c); }), STEP);
  system.runInterval(half, 10);
  world.beforeEvents.playerInteractWithEntity.subscribe(e => {
    if (!CARS[e.target.typeId] || e.player.isSneaking || !useful(e.itemStack?.typeId)) return;
    e.cancel = true;
    const { player, target } = e;
    system.run(() => attempt(() => useCar(player, target)));
  });
  world.afterEvents.entityHitEntity.subscribe(({ damagingEntity: p, hitEntity: c }) => {
    if (!CARS[c?.typeId] || p.typeId !== "minecraft:player" || riders(c).some(r => r.id === p.id)) return;
    if (p.isSneaking) packCar(p, c);
    else if (useful(hand(p)?.typeId)) useCar(p, c);
    else say(p, "§eSneak and punch to pick it up");
  });
}
