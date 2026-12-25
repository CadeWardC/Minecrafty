import { EntityDamageCause, EquipmentSlot, ItemStack, system, world } from "@minecraft/server";
import { GUNS, HEADS, PARTS, SCOPES, SPECIAL } from "./config.js";
import { noise, send, switchLight } from "./gear.js";
import { safe } from "./havens.js";
import { ambush, gain, perk, tail } from "./skills.js";
import { shielded, shock } from "./undead.js";
import { count, give, inventory, take, wall } from "./util.js";

// Hold use to fire, sneak to aim, punch the air (left click) to reload. Punching while aiming works what is under the barrel.
const AMMO = "wl:ammo", BIG = "wl:big", MORE = "wl:more", KIND = "wl:kind";
const HARD = ["wl:tank", "wl:riot"];
const states = new Map();
const hand = p => p.getComponent("minecraft:equippable")?.getEquipment(EquipmentSlot.Mainhand);
const attempt = (f, fallback) => { try { return f(); } catch { return fallback; } };

/** The parts on a gun that don't show: magazine, trigger and charm. Guns from before 0.8 only know a bigger magazine. */
const unseen = it => { const t = it.getDynamicProperty(MORE); return t ? t.split(",") : it.getDynamicProperty(BIG) ? ["ext_mag"] : []; };
const tune = (g, more) => { const o = { ...g }; for (const k of more) for (const [q, f] of Object.entries(PARTS[k].does)) o[q] = q === "mag" ? Math.floor(o[q] * f) : q === "delay" ? Math.max(1, Math.round(o[q] * f)) : o[q] * f; return o; };

/** A gun item with rounds in it and its numbers in the tooltip. `more` = the parts that don't show (true = a bigger magazine). */
export function makeGun(id, ammo = 0, more = [], kind = "none") {
  more = more === true ? ["ext_mag"] : more || [];
  const it = new ItemStack(id), g = GUNS[id];
  it.setDynamicProperty(AMMO, ammo);
  if (more.length) it.setDynamicProperty(MORE, more.join(","));
  if (kind !== "none") it.setDynamicProperty(KIND, kind);
  const lines = g.tooltip.map(l => l.replace(/Magazine \d+/, "Magazine " + tune(g, more).mag)), names = more.map(k => PARTS[k].name).join(", ");
  if (names) { const at = lines.findIndex(l => l.startsWith("Fitted: ")); if (at < 0) lines.push("Fitted: " + names); else lines[at] += ", " + names; }
  it.setLore(lines.map(l => "§r§7" + l));
  return it;
}

function newState(p, item) {
  const more = unseen(item), gun = tune(GUNS[item.typeId], more);
  return { id: item.typeId, slot: p.selectedSlotIndex, gun, more, mag: gun.mag, kind: item.getDynamicProperty(KIND) ?? "none", ammo: item.getDynamicProperty(AMMO) ?? 0, saved: true, next: 0, using: false, reloadAt: 0, aiming: false, aimAt: 0, hudAt: 0 };
}

/** Rounds are counted here while shooting and written to the item afterwards, because changing the item stops the trigger. */
function save(p, st) {
  if (st.saved) return;
  st.saved = true;
  const c = inventory(p), it = c?.getItem(st.slot);
  if (it?.typeId !== st.id) return;
  it.setDynamicProperty(AMMO, st.ammo);
  it.setDynamicProperty(KIND, st.kind === "none" ? undefined : st.kind);
  c.setItem(st.slot, it);
}

function setAim(p, st, on) {
  st.aiming = on;
  st.aimAt = system.currentTick;
  attempt(() => p.runCommand(on ? `camera @s fov_set ${Math.round(70 / st.gun.zoom)} 0.15 linear` : "camera @s fov_clear 0.1 linear"));
}

function putAway(p, st) {
  save(p, st);
  if (st.aiming) setAim(p, st, false);
  states.delete(p.id);
}

const rounds = (st, kind = st.kind) => SPECIAL[kind]?.item ?? st.gun.ammo;
/** What goes in next: special rounds out of the hotbar first, then normal ones. The last special ones in the gun are shot first. */
function choose(p, st) {
  const c = inventory(p);
  for (const [k, d] of Object.entries(SPECIAL)) for (let i = 0; i < 9; i++) if (c?.getItem(i)?.typeId === "wl:" + d.item) return k;
  if (st.kind === "none" || (!count(p, rounds(st)) && st.ammo > 0) || !count(p, st.gun.ammo)) return st.kind;
  return "none";
}

function hud(p, st) {
  st.hudAt = system.currentTick + 20;
  const left = count(p, rounds(st, st.ammo > 0 ? st.kind : choose(p, st))), nm = `§7${st.gun.name}   `;
  const low = st.ammo > 0 ? "§f" : "§c";
  const note = st.reloadAt ? "   §eReloading" : st.ammo > 0 ? "" : left ? "   §ePunch to reload" : "";
  const what = SPECIAL[st.kind] && st.ammo > 0 ? `  §6${SPECIAL[st.kind].short}` : "";
  p.onScreenDisplay.setActionBar(st.ammo <= 0 && !left ? `${nm}§cOut of ammo${tail(p)}` : `${nm}${low}${st.ammo} §8/ §7${left}${what}${note}${tail(p)}`);
}

// ---- reloading ----
export function startReload(p) {
  const st = states.get(p.id);
  if (!st || st.reloadAt) return;
  const next = choose(p, st);
  if (next === st.kind && st.ammo >= st.mag) return;
  if (!count(p, rounds(st, next))) return hud(p, st);
  st.reloadAt = system.currentTick + Math.round(st.gun.reload * (1 - perk(p, "reload")));
  p.dimension.playSound("wl.reload_start", p.location, { volume: 0.8 });
  hud(p, st);
}

function finishReload(p, st) {
  const next = choose(p, st), left = count(p, rounds(st, next));
  st.reloadAt = 0;
  if (next !== st.kind && left) {                            // what is still in the gun goes back into the backpack
    if (st.ammo > 0) give(p, rounds(st), st.ammo);
    st.ammo = 0;
    st.kind = next;
    st.saved = false;
  }
  const n = Math.min(st.gun.shells ? 1 : st.mag, st.mag - st.ammo, left);
  if (n > 0) {
    take(p, rounds(st), n);
    st.ammo += n;
    st.saved = false;
    // shotguns go on with the next shell
    const more = st.gun.shells && st.ammo < st.mag && left > n;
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
  const steady = st.aiming && system.currentTick - st.aimAt >= (g.slow ?? 0);          // a long barrel takes a moment
  const range = steady ? g.range_aim : g.range, calm = 1 - perk(p, "steady"), spread = (steady ? g.aim : g.hip) * calm;
  dim.playSound("wl." + (g.muz === "silencer" ? "silenced" : g.base), p.location, { volume: g.muz === "silencer" ? 1 : 3 });
  const kind = SPECIAL[st.kind];
  let clang = false;
  const hits = new Map();
  let mark = 0;
  for (let i = 0; i < g.pellets; i++) {
    const dir = spreadOut(view, spread);
    const stop = wall(dim, from, dir, range * 2);
    let end = stop ? stop.far : range * 2;
    let bodies = g.pierce + (kind?.pierce ?? 0);
    const seen = attempt(() => dim.getEntitiesFromRay(from, dir, { maxDistance: end, ignoreBlockCollision: true, excludeTypes: ["minecraft:player", "minecraft:item", "wl:turret", "wl:spit", "wl:rock", "wl:pool", "wl:bullet", "wl:crate", "wl:wreck", "wl:pipe_bomb_flying", "wl:molotov_flying", "wl:grenade_flying"], excludeFamilies: ["wl_trader"] }), []).sort((a, b) => a.distance - b.distance);
    for (const { entity: e, distance } of seen) {
      if (bodies <= 0) break;
      if (!((e.getComponent("minecraft:health")?.currentValue ?? 0) > 0)) continue;
      if (!kind?.pierce && shielded(e, dir)) {
        bodies = 0;
        end = distance;
        clang = true;
        if (kind?.stun) shock(e);
        attempt(() => dim.spawnParticle("minecraft:basic_crit_particle", along(from, dir, distance)));
        break;
      }
      bodies--;
      if (bodies === 0) end = distance;
      const head = HEADS.includes(e.typeId) && !e.getComponent("minecraft:is_baby") && from.y + dir.y * distance - e.location.y >= 1.4;
      const damage = g.damage * (1 + perk(p, "damage")) * (distance > range ? 0.5 : 1) * (head ? 2 : 1) * (kind?.hard && HARD.includes(e.typeId) ? kind.hard : 1);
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
    const at = e.location, alive = (e.getComponent("minecraft:health")?.currentValue ?? 0) > 0, monster = e.matches({ families: ["monster"] });
    hurt(e, damage, p);
    if (alive && monster && st.more.includes("lucky_charm") && !(attempt(() => e.getComponent("minecraft:health").currentValue, 0) > 0)) charm(dim, at);
    if (kind?.burn) e.setOnFire(kind.burn, true);
    if (kind?.stun) shock(e);
  });
  if (clang) dim.playSound("wl.blocked", p.location, { volume: 1 });
  noise(p, g.noise);
  if (xp) gain(p, "gunplay", Math.max(1, Math.floor(xp)));
  if (mark) p.playSound("wl.hit", { volume: 0.6, pitch: mark === 2 ? 1.5 : 1 });
  attempt(() => p.runCommand(`camerashake add @s ${Math.min(0.9, (st.aiming ? g.recoil_aim : g.recoil) * calm * 0.2).toFixed(2)} 0.12 rotational`));
}

/** A gun with a lucky charm: now and then a kill leaves scrap. */
function charm(dim, at) {
  const c = PARTS.lucky_charm;
  if (Math.random() * 100 >= c.luck) return;
  dim.spawnItem(new ItemStack("wl:scrap", c.scrap[0] + Math.floor(Math.random() * (c.scrap[1] - c.scrap[0] + 1))), at);
  attempt(() => dim.playSound("random.orb", at, { volume: 0.4, pitch: 1.4 }));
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
  world.afterEvents.playerSwingStart.subscribe(({ player, swingSource }) => {
    if (swingSource !== "Attack" && swingSource !== "Mine") return;
    const st = states.get(player.id), rail = st?.gun.rail;
    if (player.isSneaking && rail === "launcher") launch(player, st);
    else if (player.isSneaking && rail === "flashlight") { if (system.currentTick >= (st.click ?? 0)) { st.click = system.currentTick + 6; st.hudAt = system.currentTick + 30; switchLight(player); } }
    else startReload(player);
  });
  // a bayonet stabs whatever is punched. That punch is no reload
  world.afterEvents.entityHitEntity.subscribe(({ damagingEntity: p, hitEntity: e }) => attempt(() => {
    const st = p.typeId === "minecraft:player" && states.get(p.id);
    if (!st?.gun.stab || !e.isValid || e.typeId === "wl:turret") return;
    st.reloadAt = 0;
    if (system.currentTick < (st.stabAt ?? 0)) return;
    st.stabAt = system.currentTick + 10;
    hurt(e, st.gun.stab, p);
    p.dimension.playSound("game.player.attack.strong", p.location, { volume: 0.8, pitch: 1.3 });
    if (e.matches({ families: ["monster"] })) gain(p, "melee", 3);
    hud(p, st);
  }));
  world.beforeEvents.playerLeave.subscribe(({ player }) => { const st = states.get(player.id); if (st) attempt(() => save(player, st)); states.delete(player.id); });
  system.runInterval(() => { for (const p of world.getAllPlayers()) attempt(() => tickPlayer(p)); });
}

// ---- grenade launcher ----
const loaded = new Map();      // player id -> when the next grenade is in
export function launch(p, st) {
  const now = system.currentTick, say = t => { if (st) st.hudAt = now + 30; p.onScreenDisplay.setActionBar(t); };
  if (st && now < (st.click ?? 0)) return;
  if (st) st.click = now + 6;
  if ((loaded.get(p.id) ?? 0) > now) return say("§eThe next grenade is not in yet");
  if (!count(p, "grenade")) return say("§eNo grenades. Make some at a Chemistry Station");
  take(p, "grenade", 1);
  loaded.set(p.id, now + PARTS.launcher.wait);
  p.dimension.playSound("wl.launch", p.location, { volume: 2 });
  send(p, "grenade");
  attempt(() => p.runCommand("camerashake add @s 0.6 0.15 rotational"));
  system.runTimeout(() => attempt(() => p.playSound("wl.reload_end", { volume: 0.8, pitch: 0.8 })), PARTS.launcher.wait);
  say(`§7Grenades left: §f${count(p, "grenade")}`);
}

// ---- scopes and accessories: a gun with something on it is an item of its own, except for the magazine, which does not show ----
export const heldGun = p => GUNS[hand(p)?.typeId];
const HIDDEN = ["mag", "trigger", "charm"];
const ALL = { ...Object.fromEntries(Object.entries(SCOPES).map(([k, n]) => [k, { name: n, slot: "scope" }])), ...PARTS };
const idOf = g => "wl:" + [g.base, ...[g.scope, g.muz, g.rail].filter(k => k !== "none")].join("_");
/** Everything that is on the gun in hand. */
export function fitted(p) {
  const item = hand(p), g = GUNS[item?.typeId];
  return g ? [g.scope, g.muz, g.rail].filter(k => k !== "none").concat(unseen(item)) : [];
}
/** Fits something to the gun in hand (or takes everything off with "none") and returns the line to show. */
export function fitPart(p, key) {
  const item = hand(p), g = GUNS[item?.typeId], on = fitted(p);
  if (!g) return "§cHold the gun in your main hand first";
  if (key === "none" && !on.length) return "§cNothing is fitted to this gun";
  if (on.includes(key)) return `§7It already has a ${ALL[key].name}`;
  const slot = ALL[key]?.slot, part = { scope: "scope", muzzle: "muz", rail: "rail" }[slot], now = key === "none" ? { base: g.base, scope: "none", muz: "none", rail: "none" } : { ...g, ...(part ? { [part]: key } : {}) }, id = idOf(now);
  if (key !== "none" && (!GUNS[id] || PARTS[key] && !PARTS[key].fits.includes(g.base))) return `§cThe ${ALL[key].name} does not fit this gun`;
  if (key !== "none" && !count(p, key)) return `§cYou need a ${ALL[key].name}. Build one in the ${slot === "scope" ? "Scopes" : "Accessories"} tab`;
  const st = states.get(p.id), ammo = st ? st.ammo : item.getDynamicProperty(AMMO) ?? 0, kind = st ? st.kind : item.getDynamicProperty(KIND) ?? "none";
  if (st) { st.saved = true; putAway(p, st); }
  if (key !== "none") take(p, key, 1);
  p.getComponent("minecraft:equippable").setEquipment(EquipmentSlot.Mainhand, makeGun(id, ammo, key === "none" ? [] : [...on.filter(k => HIDDEN.includes(ALL[k].slot) && ALL[k].slot !== slot), ...(HIDDEN.includes(slot) ? [key] : [])], kind));
  for (const k of on) if (key === "none" || ALL[k].slot === slot) give(p, k, 1);
  p.playSound("smithing_table.use", { pitch: 1.3 });
  return key === "none" ? "§aEverything taken off" : `§aFitted ${ALL[key].name}`;
}
