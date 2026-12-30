import { EntityDamageCause, EquipmentSlot, ItemStack, system, world } from "@minecraft/server";
import { DEVICES, NUKE, POWER, RULES, SKILL_RULES } from "./config.js";
import { hurt } from "./guns.js";
import { boosted, wireTurret } from "./power.js";
import { due } from "./roster.js";
import { gain, lucky } from "./skills.js";
import { shielded } from "./undead.js";
import { blocked, count, take } from "./util.js";

const attempt = (f, fallback) => { try { return f(); } catch { return fallback; } };
const hand = p => p.getComponent("minecraft:equippable")?.getEquipment(EquipmentSlot.Mainhand);
const SOLID = new Set(NUKE.solid.map(k => "wl:" + k));             // these belong to a place and don't break
const parts = new Map();       // damage that does not fill a whole tenth yet

// ---- barricades: the block itself remembers its health in tenths ----
export function hitBarricade(block, power) {
  if (SOLID.has(block.typeId)) return;
  const l = block.location, key = `${block.dimension.id},${l.x},${l.y},${l.z}`, tenth = DEVICES[block.typeId].hp / 10;
  const damage = (parts.get(key) ?? 0) + power, steps = Math.floor(damage / tenth), state = block.permutation.getState("wl:hurt") + steps;
  if (state > 9) {
    parts.delete(key);
    block.dimension.playSound("mob.zombie.woodbreak", block.center());
    block.setType("minecraft:air");
    return;
  }
  parts.set(key, damage - steps * tenth);
  if (steps) block.setPermutation(block.permutation.withState("wl:hurt", state));
}

export const barricadeComponent = {
  onPlace({ block, previousBlock }) { if (previousBlock?.type.id !== block.typeId) { const l = block.location; parts.delete(`${block.dimension.id},${l.x},${l.y},${l.z}`); } },
  onPlayerInteract({ block, player }) {
    if (!player || hand(player)?.typeId !== "wl:repair_kit") return;
    const l = block.location;
    if (block.permutation.getState("wl:hurt") === 0) return player.onScreenDisplay.setActionBar("§eThis one is fine");
    if (!lucky(player, "keep_kit")) take(player, "repair_kit", 1);
    gain(player, "building", SKILL_RULES.xp.repair);
    parts.delete(`${block.dimension.id},${l.x},${l.y},${l.z}`);
    block.setPermutation(block.permutation.withState("wl:hurt", 0));
    block.dimension.playSound("random.anvil_use", block.center(), { volume: 0.6, pitch: 1.3 });
    player.onScreenDisplay.setActionBar("§aRepaired");
  },
};

/** Traps need a floor. */
export const trapComponent = {
  onTick({ block }) {
    if (!block.below()?.isAir) return;
    const l = block.location;
    block.dimension.runCommand(`setblock ${l.x} ${l.y} ${l.z} air destroy`);
  },
};

// ---- traps. Each use has a small chance to be the last, so on average they last as long as their health says. Barbed wire never wears out ----
/** Wire stays whatever happens, and so does the block it lies on. */
export const wired = b => b.typeId === "wl:wire" || attempt(() => b.above()?.typeId === "wl:wire", false);
export function stepOnTraps(e) {
  const dim = e.dimension, b = dim.getBlock(e.location), d = b && DEVICES[b.typeId];
  if (!d?.floor || !(e.getComponent("minecraft:health")?.currentValue > 0)) return;
  if (b.typeId === "wl:mine") {
    const at = b.center();
    b.setType("minecraft:air");
    attempt(() => dim.spawnParticle("minecraft:huge_explosion_emitter", at));
    dim.playSound("random.explode", at, { volume: 3, pitch: 1.1 });
    for (const z of dim.getEntities({ location: at, maxDistance: 3.5, families: ["monster"] })) attempt(() => hurt(z, RULES.trap.mine));
    for (const p of dim.getPlayers({ location: at, maxDistance: 2.5 })) p.applyDamage(RULES.blast.far, { cause: EntityDamageCause.blockExplosion });
    return;
  }
  if (b.typeId === "wl:wire") {
    e.addEffect("slowness", 40, { amplifier: 3, showParticles: false });
    if (system.currentTick % 20 >= 10) return;
  }
  hurt(e, b.typeId === "wl:wire" ? RULES.trap.wire : RULES.trap.spikes);
  if (b.typeId !== "wl:wire" && Math.random() < 1 / d.hp) { dim.playSound("random.break", b.center()); b.setType("minecraft:air"); }
}

// ---- turrets ----
// The turret opens like a chest, and shoots the Pistol Ammo that is in there
const AMMO = "wl:ammo", BULLET = "wl:ammo_pistol";
const box = t => t.getComponent("minecraft:inventory")?.container;
export function rounds(t) {
  const c = box(t); let n = 0;
  for (let i = 0; i < (c?.size ?? 0); i++) { const it = c.getItem(i); if (it?.typeId === BULLET) n += it.amount; }
  return n;
}
/** Puts ammo in. Gives back how much did not fit. */
export function load(t, n) {
  for (; n > 0; n -= 64) { const rest = box(t).addItem(new ItemStack(BULLET, Math.min(64, n))); if (rest) return n - Math.min(64, n) + rest.amount; }
  return 0;
}
function spend(t) {
  const c = box(t);
  for (let i = 0; i < c.size; i++) {
    const it = c.getItem(i);
    if (it?.typeId !== BULLET) continue;
    if (it.amount > 1) { it.amount--; c.setItem(i, it); } else c.setItem(i);
    return true;
  }
  return false;
}
/** Turrets from before they had room inside remember a number. */
function old(t) {
  const n = t.getDynamicProperty(AMMO);
  if (n === undefined) return;
  t.setDynamicProperty(AMMO, undefined);
  load(t, n);
}

export const turretComponent = {
  onUseOn({ source, block, blockFace }) {
    const step = { Up: [0, 1, 0], Down: [0, -1, 0], North: [0, 0, -1], South: [0, 0, 1], East: [1, 0, 0], West: [-1, 0, 0] }[blockFace], l = block.location;
    const at = block.dimension.getBlock({ x: l.x + step[0], y: l.y + step[1], z: l.z + step[2] });
    const c = at && { x: at.location.x + 0.5, y: at.location.y, z: at.location.z + 0.5 };
    if (!at?.isAir || block.dimension.getEntities({ families: ["wl_turret"], location: c, maxDistance: 0.9 }).length) return;
    system.run(() => {
      if (!count(source, "turret")) return;
      take(source, "turret", 1);
      const t = block.dimension.spawnEntity("wl:turret", c);
      t.setRotation({ x: 0, y: source.getRotation().y });
      t.dimension.playSound("random.anvil_land", c, { volume: 0.4, pitch: 1.6 });
      source.onScreenDisplay.setActionBar("§eIt needs power: run a cable to it. Then open it and put Pistol Ammo in");
    });
  },
};

const used = new Map();
/** Loads, repairs or shows the turret. A click can arrive in more than one way, so only the first in a moment counts. */
export function useTurret(p, t) {
  if (system.currentTick - (used.get(p.id) ?? -9) < 4) return;
  used.set(p.id, system.currentTick);
  if (hand(p)?.typeId === "wl:cable") return wireTurret(p, t);
  const held = hand(p)?.typeId, h = t.getComponent("minecraft:health");
  if (held === "wl:repair_kit" && h.currentValue < h.effectiveMax) {
    if (!lucky(p, "keep_kit")) take(p, "repair_kit", 1);
    gain(p, "building", SKILL_RULES.xp.repair);
    h.resetToMaxValue();
    t.dimension.playSound("random.anvil_use", t.location, { volume: 0.6, pitch: 1.3 });
  } else if (held === BULLET) {
    const n = Math.min(count(p, "ammo_pistol"), 64), put = n - load(t, n);
    if (put > 0) { take(p, "ammo_pistol", put); p.playSound("wl.reload_end"); }
  }
  p.onScreenDisplay.setActionBar(`§7Auto Turret   §f${rounds(t)} rounds   §7health §f${Math.ceil(h.currentValue)}${boosted(t) ? "   §bPowered" : `   §cNo power, needs ${POWER.turret.use} W`}`);
}

export function spill(t) {
  old(t);
  const c = box(t);
  for (let i = 0; i < c.size; i++) { const it = c.getItem(i); if (it) { c.setItem(i); t.dimension.spawnItem(it, t.location); } }
}
export function pickUpTurret(t) {
  const at = t.location, dim = t.dimension;
  spill(t);
  t.remove();
  dim.spawnItem(new ItemStack("wl:turret"), at);
}

/** Its name says if it has power. */
function label(t) {
  const name = boosted(t) ? "Auto Turret" : "Auto Turret §c(no power)";
  if (t.nameTag !== name) t.nameTag = name;
}
function aim(t) {
  old(t);
  if (!boosted(t) || !rounds(t)) return;
  const dim = t.dimension, R = RULES.turret, from = { x: t.location.x, y: t.location.y + 1.3, z: t.location.z };
  const near = dim.getEntities({ location: t.location, maxDistance: R.range, families: ["monster"], excludeTags: ["wl.tread"] }).map(e => ({ e, to: e.getHeadLocation() })).map(q => ({ ...q, d: Math.hypot(q.to.x - from.x, q.to.y - from.y, q.to.z - from.z) })).sort((a, b) => a.d - b.d).slice(0, 6);
  for (const { e, to, d } of near) {
    if (!(e.getComponent("minecraft:health")?.currentValue > 0)) continue;
    const dir = { x: (to.x - from.x) / d, y: (to.y - from.y) / d, z: (to.z - from.z) / d };
    if (shielded(e, dir) || blocked(dim, from, to, 0.4)) continue;
    t.setRotation({ x: 0, y: Math.atan2(-dir.x, dir.z) * 180 / Math.PI });
    spend(t);
    dim.playSound("wl.turret", from, { volume: 2 });
    attempt(() => dim.spawnParticle("minecraft:critical_hit_emitter", to));
    hurt(e, R.damage);
    return;
  }
}

export function startDefense() {
  system.runInterval(() => { for (const t of due("wl_turret")) { attempt(() => label(t)); attempt(() => aim(t)); if (boosted(t)) system.runTimeout(() => attempt(() => aim(t)), 5); } }, 1);
  world.beforeEvents.playerInteractWithEntity.subscribe(e => {
    if (e.target.typeId !== "wl:turret") return;
    const { player, target } = e, held = e.itemStack?.typeId;
    if (held !== "wl:repair_kit" && held !== "wl:cable") return;               // everything else opens it
    e.cancel = true;
    system.run(() => attempt(() => useTurret(player, target)));
  });
  world.afterEvents.entityHitEntity.subscribe(({ damagingEntity: p, hitEntity: t }) => {
    if (t?.typeId !== "wl:turret" || p.typeId !== "minecraft:player") return;
    if (p.isSneaking) pickUpTurret(t);
    else if (["wl:ammo_pistol", "wl:repair_kit", "wl:cable"].includes(hand(p)?.typeId)) useTurret(p, t);
    else p.onScreenDisplay.setActionBar("§eSneak and punch to pick up the turret");
  });
}
