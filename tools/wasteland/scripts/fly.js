import { InputPermissionCategory, system, world } from "@minecraft/server";
import { attempt, damageCar, each, fuel, hand, health, keys, ram, riders, say, state, status } from "./cars.js";
import { CARS, CAR_RULES as R, FLY as F, GUNS, SKILL_RULES } from "./config.js";
import { gain, perk, tail } from "./skills.js";
import { passable } from "./undead.js";

// Planes and helicopters. Every tick this file works out where an aircraft goes and pushes it there, with the same rules as on Java.
// Speeds are in 1/1000 blocks per tick and angles in 1/10 degree, down is positive like the way you look.
const chutes = new Set();
const strapped = new Map();                                                // pilots who can't get out with sneak right now, because it means down: id > player
const clamp = (v, lo, hi) => Math.max(lo, Math.min(hi, v));
const toward = (v, to, by) => v + clamp(to - v, -by, by);
const rad = a => a / 1800 * Math.PI;
const angle = a => ((a + 1800) % 3600 + 3600) % 3600 - 1800;

function fly(c) {
  const d = CARS[c.typeId], heli = d.kind === "heli", people = riders(c), driver = people.find(p => p.typeId === "minecraft:player"), here = c.location;
  let s = state.get(c.id);
  if (!s) state.set(c.id, s = { spd: 0, hs: 0, vy: 0, pit: 0, rol: 0, yaw: c.getRotation().y * 10, px: here.x, pz: here.z, up: false, sound: 0, trip: 0, people: [] });
  jumped(c, s, people);
  s.wait = Math.min(0, (s.wait ?? 0) + 1);
  const ground = c.isOnGround;
  if (!driver && ground && !s.up && s.spd === 0) {                       // parked
    if (s.on) { s.on = 0; c.setProperty("wl:on", 0); }
    if (s.moving) { s.moving = false; s.was = 0; c.clearVelocity(); }
    s.yaw = c.getRotation().y * 10;
    return;
  }
  const hp = health(c), gas = fuel(c), ok = !!driver && hp > 0 && gas > 0;
  const input = driver ? keys.read(driver) : { x: 0, y: 0 }, look = driver ? keys.look(driver) : { x: 0, y: 0 }, down = look.x * 10;
  let push = !ok ? 0 : input.y > 0.1 ? 1 : input.y < -0.1 ? -1 : 0, climb = driver && keys.up(driver) ? 1 : 0, sink = driver && keys.down(driver) ? 1 : 0;
  let max = hp <= 0 ? 0 : d.max * (1 + (driver ? perk(driver, "speed") : 0)) * (hp <= d.hp / 4 ? 0.6 : 1);
  if (c.isInWater) max = Math.min(max, 150);

  // did it get as far as it should have? Then nothing was in the way
  if (s.hs > 60 || s.hs < -60) {
    const went = Math.hypot(here.x - s.px, here.z - s.pz) * 1000;
    if (went > 0 && went < Math.abs(s.hs) * 0.45 && loaded(c, s)) crash(c, s, driver);
  }
  if (s.spd > 0 && nose(c, s, d, heli)) crash(c, s, driver);
  if (ground && s.up) touch(c, s, driver);
  if (!ground) s.up = true;

  // in the air sneak means down instead of getting out. Both buttons together jump out. When it no longer flies, sneak gets out as always
  if (driver) {
    if (climb && sink && s.up && !ground) { strap(driver, false); attempt(() => c.getComponent("minecraft:rideable").ejectRider(driver)); climb = sink = 0; }
    else if (!ok) strap(driver, false);
    else if (s.up && !ground) strap(driver, true);
    else if (!sink) strap(driver, false);
    else s.wait = -50;                                                    // held down until it stood: don't take off again at once
  }

  let by = 0;
  const turn = steerKeys => {
    if (steerKeys) by = d.turn * steerKeys;
    else if (driver) { const a = angle(look.y * 10 - s.yaw); by = Math.abs(a) > 1000 ? 0 : clamp(a, -d.turn, d.turn); }
    s.yaw = angle(s.yaw + by);
  };
  let side = 0;
  if (heli) {
    if (ground) max = Math.min(max, F.taxi);
    let to = 0;
    // holding forward on the ground takes off by itself: a phone may not show a jump button in here
    s.hold = ground && push > 0 && !sink && down < 300 && s.wait === 0 ? (s.hold ?? 0) + 1 : 0;
    if (s.hold > 8) s.hop = 24;
    if (push < 0 && down >= F.steep) { push = 0; to = -d.climb; }
    else if (push > 0 && Math.abs(down) > F.flat) to = -(down - Math.sign(down) * F.flat) * d.climb / 400;
    if (push > 0) s.spd = s.spd < 0 ? s.spd + d.brake : s.spd < max ? s.spd + d.accel : s.spd;
    else if (push < 0) s.spd = s.spd > 0 ? Math.max(0, s.spd - d.brake) : Math.max(-R.reverse, s.spd - d.accel);
    else s.spd = toward(s.spd, 0, 16);
    if (s.spd > max) s.spd = Math.max(max, s.spd - 30);
    if (climb) to = d.climb;
    if (sink) { to = -d.climb; s.hop = 0; }
    if (s.hop > 0) { s.hop--; if (push > 0) to = Math.max(to, d.climb * 0.7); }
    to = clamp(to, -Math.min(d.climb, F.soft_down), d.climb);
    if (!driver) to = -F.sink;
    if (gas <= 0) to = -F.dead;
    if (hp <= 0) to = -F.wreck;
    if (ground && to <= 0) to = -80;
    s.vy = toward(s.vy, to, F.lift);
    if (!ground) { turn(0); if (ok) side = -input.x * d.max * 0.35; }    // A and D fly sideways: a view can't be turned from here
    s.side = toward(s.side ?? 0, side, 14);
    if (ground) s.side = 0;
    s.hs = s.spd;
    s.pit = ground ? 0 : s.spd * F.tilt / 1000;
  } else {
    s.side = 0;
    if (ground) {
      if (push > 0) s.spd = s.spd < 0 ? s.spd + d.brake : s.spd < max ? s.spd + d.accel : s.spd;
      else if (push < 0) s.spd = s.spd > 0 ? Math.max(0, s.spd - d.brake) : Math.max(-R.reverse, s.spd - d.accel);
      else s.spd = toward(s.spd, 0, R.drag);
      if (s.spd > max) s.spd = Math.max(max, s.spd - 30);
      if (s.spd !== 0 && driver) { const rate = Math.min(d.turn, Math.abs(s.spd) / 6), a = angle(look.y * 10 - s.yaw); by = input.x ? -input.x * rate : Math.abs(a) > 1000 ? 0 : clamp(a, -rate, rate); s.yaw = angle(s.yaw + by); }
      // fast enough and still holding forward: it lifts off by itself
      const self = push > 0 && !sink && down < 200 && s.wait === 0 && s.spd >= Math.min(d.stall + 150, max - 10);
      s.pit = ok && s.spd >= d.stall && !sink && (climb || (down <= -50 && s.wait === 0) || self) ? -80 : 0;
      s.hop = self ? 40 : 0;
    } else {
      if (push > 0 && s.spd < max) s.spd += d.accel;
      else if (push < 0) s.spd -= F.airbrake;
      else if (push === 0) s.spd -= F.glide;
      if (s.spd > max) s.spd -= 4;
      let to = Math.abs(down) <= 40 ? 0 : clamp(down, -F.up, F.down);
      if (climb) to = -F.jump;
      if (sink) { to = F.ease; s.hop = 0; }
      if (s.hop > 0) { s.hop--; if (push > 0) to = Math.min(to, -100); }
      if (!driver) to = 100;
      if (s.spd < d.stall) to = Math.max(to, F.drop);
      if (hp <= 0) to = F.down;
      s.pit = toward(s.pit, to, F.nose);
      s.spd = clamp(s.spd + s.pit * F.slope / 573, 0, (hp <= 0 ? 1000 : max) * F.dive / 100);
      turn(input.x && ok ? -Math.sign(input.x) : 0);
    }
    s.hs = s.spd * Math.cos(rad(s.pit));
    s.vy = ground && s.pit === 0 ? -80 : toward(s.vy, -s.spd * Math.sin(rad(s.pit)) - Math.max(0, d.stall - s.spd), F.heave);
  }
  if (here.y >= F.top && s.vy > 0) s.vy = 0;

  // off it goes
  const yaw = rad(s.yaw), sin = Math.sin(yaw), cos = Math.cos(yaw);
  c.clearVelocity();
  c.applyImpulse({ x: (-sin * s.hs - cos * s.side) / 1000, y: s.vy / 1000, z: (cos * s.hs - sin * s.side) / 1000 });
  c.setRotation({ x: 0, y: s.yaw / 10 });
  s.px = here.x; s.pz = here.z; s.moving = true; s.was = Math.max(Math.abs(s.spd), Math.abs(s.vy) > 100 ? 999 : 0);
  if (s.side) s.hs = Math.hypot(s.hs, s.side);

  // how it looks and sounds
  s.rol = toward(s.rol, ground ? 0 : heli ? by * 200 / d.turn + s.side * 0.4 : by * 350 / d.turn, 40);
  const pose = { "wl:pitch": Math.round(s.pit / 10), "wl:roll": Math.round(s.rol / 10), "wl:on": ok ? 1 : 0 };
  s.pose ??= {};
  for (const [k, v] of Object.entries(pose)) if (s.pose[k] !== v) { s.pose[k] = v; c.setProperty(k, clamp(v, -90, 90)); }
  s.on = pose["wl:on"];
  if (ok && (s.sound -= 1 + (heli ? 0 : Math.abs(s.spd) / 900)) <= 0) { s.sound = heli ? 14 : 19; c.dimension.playSound(heli ? "wl.heli" : "wl.prop", here, { volume: 1.2, pitch: heli ? 1 : 0.75 * (1 + Math.abs(s.spd) / 900) }); }

  // fuel, wear, experience, running things over
  const v = Math.abs(s.spd), burn = !ok ? 0 : !ground ? (heli ? Math.max(v, F.idle) : push === 0 ? 0 : Math.max(v, F.idle)) : push ? v : 0;
  if (burn) c.setDynamicProperty("wl:fuel", Math.max(0, gas - burn / 1000 * (1 - perk(driver, "fuel"))));
  s.far = (s.far ?? c.getDynamicProperty("wl:far") ?? 0) + v / 1000;
  if (s.far >= R.wear) { s.far = 0; damageCar(c, 1); }
  if (driver) { s.trip += v / 1000; if (s.trip >= SKILL_RULES.xp.trip) { s.trip -= SKILL_RULES.xp.trip; gain(driver, "driving", SKILL_RULES.xp.drive); } }
  if (driver && v >= R.ram && system.currentTick % 2) { s.gas = 1; ram(c, driver, v, s); s.spd *= s.gas; }
  if (driver && system.currentTick > (s.quiet ?? 0) && system.currentTick % 4 === 0 && !GUNS[hand(driver)?.typeId]) say(driver, hp <= 0 ? "§cBroken down. Fix it with a Repair Kit, steel or scrap" : gas <= 0 ? "§cOut of fuel. Get out and use a Fuel Can on it" : `${!heli && s.up && s.spd < d.stall ? "§c" : "§e"}${Math.round(v * 0.072)} km/h    §7Height §f${Math.floor(here.y)}    ${status(c)}${tail(driver)}`);
}

/** Bumping into land that is still loading is no crash. */
const loaded = (c, s) => !!attempt(() => c.dimension.getBlock({ x: c.location.x - Math.sin(rad(s.yaw)) * 5, y: c.location.y, z: c.location.z + Math.cos(rad(s.yaw)) * 5 }));
/** Anything solid right in front? A nose that points down to land is fine: how hard it touches the ground is up to touch(). */
function nose(c, s, d, heli) {
  const yaw = rad(s.yaw), pit = heli ? 0 : rad(Math.min(s.pit, 50)), far = d.nose + s.spd / 1000, a = c.location;
  for (const x of [-0.6, 0, 0.6]) {
    const f = far * Math.cos(pit) + 1.3 * Math.sin(pit), at = { x: a.x - Math.sin(yaw) * f + Math.cos(yaw) * x, y: a.y + 1.3 * Math.cos(pit) - far * Math.sin(pit), z: a.z + Math.cos(yaw) * f + Math.sin(yaw) * x };
    const b = attempt(() => c.dimension.getBlock(at));
    if (b && !passable(b)) return true;
  }
  return false;
}
function crash(c, s, driver) {
  const v = Math.abs(s.spd);
  s.spd = s.hs = s.side = 0;
  if (v < 300) return;
  damageCar(c, Math.floor((v - 200) / F.hurt * (1 - (driver ? perk(driver, "crash") : 0))));
  c.dimension.playSound("wl.crash", c.location, { volume: 1.5 });
  if (s.up && health(c) <= 0) boom(c, s);
}
/** Back on the ground, softly or not. */
function touch(c, s, driver) {
  const v = -s.vy;
  s.up = false;
  s.wait = -50;                                                            // just landed: don't take off again at once
  s.vy = -80;
  if (v < F.hard && health(c) > 0) return void c.dimension.playSound("mob.irongolem.walk", c.location, { pitch: 0.6 });
  damageCar(c, Math.max(0, Math.floor((v - F.soft) / F.land * (1 - (driver ? perk(driver, "crash") : 0)))));
  c.dimension.playSound("wl.crash", c.location, { volume: 1.5 });
  s.spd /= 2;
  if (health(c) <= 0) boom(c, s);
}
function boom(c, s) {
  if (s.boomed && health(c) <= 0 && s.boomed > system.currentTick - 200) return;
  s.boomed = system.currentTick;
  s.spd = s.hs = 0;
  c.dimension.playSound("wl.boom", c.location, { volume: 4 });
  attempt(() => c.dimension.spawnParticle("minecraft:huge_explosion_emitter", c.location));
  for (const p of riders(c)) attempt(() => p.applyDamage(F.boom));
}
/** Whoever gets out up in the air has a parachute. */
function jumped(c, s, people) {
  const ids = new Set(people.map(p => p.id));
  for (const p of s.people) if (!ids.has(p.id) && s.up && !c.isOnGround) attempt(() => {
    if (p.typeId !== "minecraft:player" || !(p.getComponent("minecraft:health").currentValue > 0)) return;
    p.addEffect("slow_falling", F.chute, { showParticles: false });
    p.dimension.playSound("armor.equip_generic", p.location);
    say(p, "§eParachute out");
    chutes.add(p);
  });
  for (const p of people) if (driverHint(c, s, p) && (s.quiet = system.currentTick + 50)) say(p, CARS[c.typeId].kind === "heli" ? "§eJump or hold forward to take off. Jump goes up, sneak goes down, both together jump out" : "§eHold forward on flat ground to take off. Jump goes up, sneak goes down, back slows down");
  s.people = people;
}
const driverHint = (c, s, p) => riders(c)[0]?.id === p.id && !s.people.some(q => q.id === p.id);

/** Can this pilot get out with sneak? */
function strap(p, on) {
  if (strapped.has(p.id) === on) return;
  if (on) strapped.set(p.id, p); else strapped.delete(p.id);
  p.inputPermissions.setPermissionCategory(InputPermissionCategory.Dismount, !on);
}
/** Is this player at the controls of something that flies? */
const pilots = p => { const c = attempt(() => p.getComponent("minecraft:riding")?.entityRidingOn); return !!c && c.hasComponent("minecraft:rideable") && c.typeId in CARS && CARS[c.typeId].kind !== "car" && riders(c).find(q => q.typeId === "minecraft:player")?.id === p.id; };

export function startFlying() {
  system.runInterval(() => each(fly, "wl_air"), 1);
  system.runInterval(() => {
    for (const [id, p] of strapped) if (!p.isValid) strapped.delete(id); else if (!pilots(p)) strap(p, false);     // out some other way: dead, moved, packed up
    for (const p of chutes) if (!p.isValid) chutes.delete(p); else if (p.isOnGround || p.isInWater || p.getComponent("minecraft:riding")) { chutes.delete(p); attempt(() => p.removeEffect("slow_falling")); }
  }, 4);
  world.afterEvents.playerSpawn.subscribe(({ player }) => {
    chutes.delete(player);
    strapped.delete(player.id);                                              // the game remembers it for who left in the air
    attempt(() => player.inputPermissions.setPermissionCategory(InputPermissionCategory.Dismount, true));
  });
}
