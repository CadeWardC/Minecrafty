import { EntityDamageCause, EquipmentSlot, ItemStack, system, world } from "@minecraft/server";
import { GUNS, HEADS, SCOPES } from "./config.js";
import { safe } from "./havens.js";
import { ambush, gain, perk, tail } from "./skills.js";
import { count, inventory, take, wall } from "./util.js";

// Hold use to fire, sneak to aim, punch the air (left click) to reload.
const AMMO = "wl:ammo";
const states = new Map();
const hand = p => p.getComponent("minecraft:equippable")?.getEquipment(EquipmentSlot.Mainhand);
const attempt = (f, fallback) => { try { return f(); } catch { return fallback; } };

/** A gun item with rounds in it and its numbers in the tooltip. */
export function makeGun(id, ammo = 0) {
  const it = new ItemStack(id);
  it.setDynamicProperty(AMMO, ammo);
  it.setLore(GUNS[id].tooltip.map(l => "§r§7" + l));
  return it;
}

function newState(p, item) {
  return { id: item.typeId, slot: p.selectedSlotIndex, gun: GUNS[item.typeId], ammo: item.getDynamicProperty(AMMO) ?? 0, saved: true, next: 0, using: false, reloadAt: 0, aiming: false, hudAt: 0 };
}

/** Rounds are counted here while shooting and written to the item afterwards, because changing the item stops the trigger. */
function save(p, st) {
  if (st.saved) return;
  st.saved = true;
  const c = inventory(p), it = c?.getItem(st.slot);
  if (it?.typeId !== st.id) return;
  it.setDynamicProperty(AMMO, st.ammo);
  c.setItem(st.slot, it);
}

function setAim(p, st, on) {
  st.aiming = on;
  attempt(() => p.runCommand(on ? `camera @s fov_set ${Math.round(70 / st.gun.zoom)} 0.15 linear` : "camera @s fov_clear 0.1 linear"));
}

function putAway(p, st) {
  save(p, st);
  if (st.aiming) setAim(p, st, false);
  states.delete(p.id);
}

function hud(p, st) {
  st.hudAt = system.currentTick + 20;
  const left = count(p, st.gun.ammo), nm = `§7${st.gun.name}   `;
  const low = st.ammo > 0 ? "§f" : "§c";
  const note = st.reloadAt ? "   §eReloading" : st.ammo > 0 ? "" : left ? "   §ePunch to reload" : "";
  p.onScreenDisplay.setActionBar(st.ammo <= 0 && !left ? `${nm}§cOut of ammo${tail(p)}` : `${nm}${low}${st.ammo} §8/ §7${left}${note}${tail(p)}`);
}

// ---- reloading ----
export function startReload(p) {
  const st = states.get(p.id);
  if (!st || st.reloadAt || st.ammo >= st.gun.mag) return;
  if (!count(p, st.gun.ammo)) return hud(p, st);
  st.reloadAt = system.currentTick + Math.round(st.gun.reload * (1 - perk(p, "reload")));
  p.dimension.playSound("wl.reload_start", p.location, { volume: 0.8 });
  hud(p, st);
}

function finishReload(p, st) {
  const left = count(p, st.gun.ammo), n = Math.min(st.gun.shells ? 1 : st.gun.mag, st.gun.mag - st.ammo, left);
  st.reloadAt = 0;
  if (n > 0) {
    take(p, st.gun.ammo, n);
    st.ammo += n;
    st.saved = false;
    // shotguns go on with the next shell
    const more = st.gun.shells && st.ammo < st.gun.mag && left > n;
    if (more) st.reloadAt = system.currentTick + Math.round(st.gun.reload * (1 - perk(p, "reload")));
    p.dimension.playSound(more ? "wl.shell" : "wl.reload_end", p.location, { volume: 0.8 });
    if (!more) save(p, st);
  }
  hud(p, st);
}

// ---- firing ----
function pullTrigger(p, st) {
  const now = system.currentTick;
  if (now < st.next || (st.reloadAt && !(st.gun.shells && st.ammo > 0))) return;
  st.reloadAt = 0;
  if (st.ammo <= 0) {
    st.next = now + 8;
    p.dimension.playSound("wl.dry", p.location, { volume: 0.6 });
    return startReload(p);
  }
  st.next = now + st.gun.delay;
  st.ammo--;
  st.saved = false;
  fire(p, st);
  hud(p, st);
}

function spreadOut(dir, degrees) {
  const yaw = Math.atan2(dir.z, dir.x), pitch = Math.asin(Math.max(-1, Math.min(1, dir.y)));
  const roll = () => (Math.random() + Math.random() - 1) * degrees * Math.PI / 180;    // two dice: most bullets land near the middle
  const a = yaw + roll(), b = pitch + roll();
  return { x: Math.cos(b) * Math.cos(a), y: Math.sin(b), z: Math.cos(b) * Math.sin(a) };
}
const along = (o, d, t) => ({ x: o.x + d.x * t, y: o.y + d.y * t, z: o.z + d.z * t });

function fire(p, st) {
  const g = st.gun, dim = p.dimension, from = p.getHeadLocation(), view = p.getViewDirection();
  const range = st.aiming ? g.range_aim : g.range, calm = 1 - perk(p, "steady"), spread = (st.aiming ? g.aim : g.hip) * calm;
  dim.playSound("wl." + g.base, p.location, { volume: 3 });
  const hits = new Map();
  let mark = 0;
  for (let i = 0; i < g.pellets; i++) {
    const dir = spreadOut(view, spread);
    const stop = wall(dim, from, dir, range * 2);
    let end = stop ? stop.far : range * 2;
    let bodies = g.pierce;
    const seen = attempt(() => dim.getEntitiesFromRay(from, dir, { maxDistance: end, ignoreBlockCollision: true, excludeTypes: ["minecraft:player", "minecraft:item", "wl:turret", "wl:spit", "wl:rock", "wl:pool", "wl:bullet", "wl:crate", "wl:wreck"], excludeFamilies: ["wl_trader"] }), []).sort((a, b) => a.distance - b.distance);
    for (const { entity: e, distance } of seen) {
      if (bodies <= 0) break;
      if (!((e.getComponent("minecraft:health")?.currentValue ?? 0) > 0)) continue;
      bodies--;
      if (bodies === 0) end = distance;
      const head = HEADS.includes(e.typeId) && !e.getComponent("minecraft:is_baby") && from.y + dir.y * distance - e.location.y >= 1.4;
      const damage = g.damage * (1 + perk(p, "damage")) * (distance > range ? 0.5 : 1) * (head ? 2 : 1);
      mark = Math.max(mark, head ? 2 : 1);
      hits.set(e, (hits.get(e) ?? 0) + damage);
      attempt(() => dim.spawnParticle("minecraft:critical_hit_emitter", along(from, dir, distance)));
    }
    if (i < 4) for (let t = 2; t < Math.min(end, 40); t += 4) attempt(() => dim.spawnParticle("minecraft:basic_crit_particle", along(from, dir, t)));
    if (stop && bodies > 0) attempt(() => dim.spawnParticle("minecraft:basic_smoke_particle", along(from, dir, end - 0.1)));
  }
  let xp = 0;
  for (const [e, dealt] of hits) attempt(() => {
    const damage = dealt * ambush(p, e);
    if (e.matches({ families: ["monster"] })) xp += Math.min(damage, e.getComponent("minecraft:health").currentValue);
    hurt(e, damage, p);
  });
  if (xp) gain(p, "gunplay", Math.max(1, Math.floor(xp)));
  if (mark) p.playSound("wl.hit", { volume: 0.6, pitch: mark === 2 ? 1.5 : 1 });
  attempt(() => p.runCommand(`camerashake add @s ${Math.min(0.9, (st.aiming ? g.recoil_aim : g.recoil) * calm * 0.2).toFixed(2)} 0.12 rotational`));
}

export let byScript = false;      // hits from here are not melee
/** Full damage every time: the game ignores hits that come too soon after another, so the rest is taken off by hand. */
export function hurt(e, damage, by) {
  byScript = true;
  try { strike(e, damage, by); } finally { byScript = false; }
}
function strike(e, damage, by) {
  if (e.matches({ families: ["wl_trader"] }) || (by && e.typeId === "minecraft:player" && safe(e.dimension, e.location))) return;
  const h = e.getComponent("minecraft:health"), before = h.currentValue, how = by ? { cause: EntityDamageCause.entityAttack, damagingEntity: by } : { cause: EntityDamageCause.contact };
  if (before <= damage) { e.applyDamage(before * 4 + 1000, how); return; }
  e.applyDamage(damage, how);
  if (h.currentValue > before - damage) h.setCurrentValue(before - damage);
}

function tickPlayer(p) {
  const item = hand(p);
  let st = states.get(p.id);
  if (st && (!item || item.typeId !== st.id || p.selectedSlotIndex !== st.slot)) { putAway(p, st); st = undefined; }
  if (!item || !GUNS[item.typeId]) return;
  if (!st) states.set(p.id, st = newState(p, item));
  const now = system.currentTick;
  if (p.isSneaking !== st.aiming) setAim(p, st, p.isSneaking);
  if (st.reloadAt && now >= st.reloadAt) finishReload(p, st);
  if (st.using && st.gun.auto) pullTrigger(p, st);
  if (!st.using && !st.reloadAt && !st.saved && now > st.next + 4) save(p, st);
  if (now >= st.hudAt) hud(p, st);
}

export function startGuns() {
  world.afterEvents.itemStartUse.subscribe(({ source, itemStack }) => {
    if (!GUNS[itemStack?.typeId]) return;
    const st = states.get(source.id);
    if (!st || st.id !== itemStack.typeId) return;
    st.using = true;
    pullTrigger(source, st);
  });
  const stop = ({ source }) => { const st = states.get(source.id); if (st) st.using = false; };
  world.afterEvents.itemStopUse.subscribe(stop);
  world.afterEvents.itemReleaseUse.subscribe(stop);
  world.afterEvents.playerSwingStart.subscribe(({ player, swingSource }) => { if (swingSource === "Attack" || swingSource === "Mine") startReload(player); });
  world.beforeEvents.playerLeave.subscribe(({ player }) => { const st = states.get(player.id); if (st) attempt(() => save(player, st)); states.delete(player.id); });
  system.runInterval(() => { for (const p of world.getAllPlayers()) attempt(() => tickPlayer(p)); });
}

// ---- scopes: a gun with a scope is an item of its own ----
export const heldGun = p => GUNS[hand(p)?.typeId];

/** Fits a scope to the gun in hand (or takes it off with "none") and returns the line to show. */
export function fitScope(p, scope) {
  const item = hand(p), g = GUNS[item?.typeId];
  if (!g) return "§cHold the gun in your main hand first";
  if (g.scope === scope) return scope === "none" ? "§cThis gun has no scope" : `§7It already has a ${SCOPES[scope]}`;
  const id = scope === "none" ? `wl:${g.base}` : `wl:${g.base}_${scope}`;
  if (!GUNS[id]) return `§cThe ${SCOPES[scope]} does not fit this gun`;
  if (scope !== "none" && !count(p, scope)) return `§cYou need a ${SCOPES[scope]}. Build one in the Scopes tab`;
  const st = states.get(p.id);
  const ammo = st ? st.ammo : item.getDynamicProperty(AMMO) ?? 0;
  if (st) { st.saved = true; putAway(p, st); }
  if (scope !== "none") take(p, scope, 1);
  p.getComponent("minecraft:equippable").setEquipment(EquipmentSlot.Mainhand, makeGun(id, ammo));
  if (g.scope !== "none") {
    const rest = inventory(p).addItem(new ItemStack("wl:" + g.scope));
    if (rest) p.dimension.spawnItem(rest, p.location);
  }
  p.playSound("smithing_table.use", { pitch: 1.3 });
  return scope === "none" ? "§aScope taken off" : `§aFitted ${SCOPES[scope]}`;
}
