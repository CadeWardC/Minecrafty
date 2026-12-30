import { ButtonState, EnchantmentType, EntityDamageCause, EquipmentSlot, InputButton, ItemStack, system, world } from "@minecraft/server";
import { FOES, BENCHES, GUNS, HEADS, OWN, PARTS, POWER, SCOPES, SPECIAL } from "./config.js";
import { noise, send, switchLight } from "./gear.js";
import { safe } from "./havens.js";
import { ambush, gain, got, perk } from "./skills.js";
import { shielded, shock } from "./undead.js";
import { count, give, inventory, take, wall } from "./util.js";

// Use aims, and once more stops that. Aim and fire at once while sneaking picks another way to fire. A hit (left click) fires, always. Sneak twice quickly reloads, and use while sneaking works what is under the barrel.
const AMMO = "wl:ammo", BIG = "wl:big", MORE = "wl:more", KIND = "wl:kind", GUN = "wl:gun";
const HARD = ["wl:tank", "wl:riot"];
const states = new Map();
const unsaved = new Map();     // number of a gun -> { ammo, kind } while the item itself still says something older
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

/** What really is in a gun. The item can be behind, when it was dropped or moved right after a shot. */
const inside = item => unsaved.get(item.getDynamicProperty(GUN)) ?? { ammo: item.getDynamicProperty(AMMO) ?? 0, kind: item.getDynamicProperty(KIND) ?? "none" };
function newState(p, item) {
  const more = unseen(item), gun = tune(GUNS[item.typeId], more);
  let no = item.getDynamicProperty(GUN);
  if (up(item)) { raise(item, false); inventory(p).setItem(p.selectedSlotIndex, item); }        // it was dropped or put away while aiming
  // every gun has a number of its own, so two of the same kind are never mixed up
  if (!no) { no = Math.random().toString(36).slice(2); item.setDynamicProperty(GUN, no); inventory(p).setItem(p.selectedSlotIndex, item); }
  return { id: item.typeId, no, slot: p.selectedSlotIndex, gun, more, mag: gun.mag, ...inside(item), saved: !unsaved.has(no), next: 0, using: false, reloadAt: 0, aiming: false, aimAt: 0, hudAt: 0, held: 0, maybe: false, low: p.isSneaking };
}

/** Rounds are counted here while shooting and written to the item afterwards, because changing the item stops the trigger. */
function save(p, st) {
  if (st.saved) return;
  const c = inventory(p), it = c?.getItem(st.slot);
  if (it?.getDynamicProperty(GUN) !== st.no) return;            // it went somewhere else: `unsaved` knows until somebody holds it again
  st.saved = true;
  unsaved.delete(st.no);
  it.setDynamicProperty(AMMO, st.ammo);
  it.setDynamicProperty(KIND, st.kind === "none" ? undefined : st.kind);
  c.setItem(st.slot, it);
}

/** An aimed gun carries an enchantment: that is how the resource pack knows. */
const up = it => (attempt(() => it.getComponent("minecraft:enchantable").getEnchantments().length) ?? 0) > 0;
const raise = (it, on) => attempt(() => { const c = it.getComponent("minecraft:enchantable"); c.removeAllEnchantments(); if (on) c.addEnchantment({ type: new EnchantmentType("unbreaking"), level: 1 }); });
function mark(p, st, on) {
  const c = inventory(p), it = c?.getItem(st.slot);
  if (it?.getDynamicProperty(GUN) !== st.no || up(it) === on) return;
  raise(it, on);
  c.setItem(st.slot, it);
}

/** The count changed. */
function counted(st) { st.saved = false; unsaved.set(st.no, { ammo: st.ammo, kind: st.kind }); }

/** How wide the view is while aiming, in degrees. Nothing says that every phone shows less than 30, so a strong scope goes to 30 first. */
export const viewOf = gun => Math.round(70 / gun.zoom);
/** The scope screen is in the resource pack and shows up when its title is on, once the gun is up at the eye. */
const lens = (p, title, stay) => attempt(() => p.onScreenDisplay.setTitle(title, { fadeInDuration: 0, stayDuration: stay, fadeOutDuration: 0 }));
function setAim(p, st, on) {
  st.aiming = on;
  st.aimAt = system.currentTick;
  if (on) st.lensAt = st.aimAt + OWN.raise;
  else if (OWN.screens[st.gun.scope]) lens(p, "§r", 1);
  const fov = viewOf(st.gun);
  if (on && fov < 30) attempt(() => p.runCommand("camera @s fov_set 30 0.1 linear"));
  attempt(() => p.runCommand(on ? `camera @s fov_set ${fov} 0.15 linear` : "camera @s fov_clear 0.1 linear"));
  mark(p, st, on);
}
/** Use: up to the eyes, or down again. While sneaking it works what is under the barrel. */
function useGun(p, st) {
  const now = system.currentTick, since = now - (st.usedAt ?? -99);
  st.usedAt = now;
  if (since < OWN.hold) {      // the game says so twice, and every 4 ticks or so while the button is held
    if (since > 1 && ++st.held > 1) tells.add(p.id);
    if (since > 1 && st.maybe && p.isSneaking) nextMode(p, st);
    return;
  }
  st.held = 0;
  st.maybe = false;
  underneath(p, st) || aimOrLoad(p, st);
}
function underneath(p, st) {
  if (!p.isSneaking || st.aiming) return false;
  if (st.gun.rail === "launcher") { launch(p, st); return true; }
  if (st.gun.rail === "flashlight") { st.hudAt = system.currentTick + 30; switchLight(p); return true; }
  return false;
}
function aimOrLoad(p, st) {
  // empty: this button loads it too. Not every phone tells when somebody hits nothing but air
  if (st.ammo <= 0 && !st.reloadAt && count(p, rounds(st, choose(p, st)))) return startReload(p);
  if (st.reloadAt) { st.back = !st.back; return; }          // up again once it is loaded, or not
  setAim(p, st, !st.aiming);
}
/** Guns that keep firing do it in three ways: 0 = until the next hit, 1 = a few shots for every hit, 2 = one shot for every hit. Everybody has their own choice for each kind of gun. */
const switches = st => st.gun.auto && !st.gun.own;
const modeOf = (p, st) => switches(st) ? p.getDynamicProperty(`wl:mode_${st.gun.base}`) ?? 0 : 0;
/** Is the aim button down? */
const holding = st => system.currentTick - (st.usedAt ?? -99) <= OWN.hold;
const tells = new Set();      // players whose game was heard to repeat a button that is held down
/** Somebody starts to sneak. With the aim button held down that picks another way to fire. A quick tap and then a crouch is not meant for this: where the game tells about holding, it waits for that, and nowhere does it count after a tap that took the gun down. */
function crouch(p, st) {
  if (!switches(st) || !holding(st)) return;
  if (st.held || (st.aiming && !tells.has(p.id))) nextMode(p, st); else st.maybe = true;
}
/** The gun fires another way. It stays up at the eyes, or gets there. */
function nextMode(p, st) {
  p.setDynamicProperty(`wl:mode_${st.gun.base}`, (modeOf(p, st) + 1) % OWN.modes.length);
  st.maybe = st.using = st.queued = false;
  if (!st.aiming && !st.reloadAt) setAim(p, st, true);
  p.playSound("wl.dry", { volume: 0.7, pitch: 1.3 });
  hud(p, st);
}
/** Hit: one shot, wherever it goes. Guns that keep firing start with one hit and stop with the next, or fire a burst, see modeOf(). */
function hit(p, st, digging) {
  const now = system.currentTick, since = now - (st.hitAt ?? -99);
  if (since <= 1) return;                                                    // the game tells about one hit in two ways
  st.hitAt = now;
  const near = st.gun.stab && inReach(p);
  if (near) attempt(() => stab(p, st, near));
  const mode = modeOf(p, st);
  if (!st.gun.auto || mode === 2) return pullTrigger(p, st, true);
  if (since < (digging ? 9 : 4)) return;                                     // whoever holds the button keeps hitting
  if (st.using) { if (!mode) st.using = false; return; }                     // a burst always ends by itself
  if (mode && now < st.next) return;
  st.using = true;
  st.left = mode ? OWN.burst.shots : Infinity;
  if (st.gun.own === "spin" && st.ammo > 0) { st.spunAt = now + OWN.spin; p.dimension.playSound("wl.spin", p.location, { volume: 1.5 }); }
  pullTrigger(p, st);
}

function putAway(p, st) {
  save(p, st);
  st.using = false;
  if (st.aiming) setAim(p, st, false);
  if (st.reloadAt) shown(p, 0);
  p.onScreenDisplay.setActionBar(OWN.ammo);
  states.delete(p.id);
}

const rounds = (st, kind = st.kind) => SPECIAL[kind]?.item ?? st.gun.ammo;
/** What goes in next: special rounds out of the hotbar first, then normal ones. The last special ones in the gun are shot first. */
function choose(p, st) {
  if (OWN.plain.includes(st.gun.own)) return "none";
  const c = inventory(p);
  for (const [k, d] of Object.entries(SPECIAL)) for (let i = 0; i < 9; i++) if (c?.getItem(i)?.typeId === "wl:" + d.item) return k;
  if (st.kind === "none" || (!count(p, rounds(st)) && st.ammo > 0) || !count(p, st.gun.ammo)) return st.kind;
  return "none";
}

/** Rounds in the gun somebody holds, also the ones the item does not know about yet. */
export const loadedIn = p => states.get(p.id)?.ammo ?? -1;
export const aiming = p => !!states.get(p.id)?.aiming;
export const firing = p => !!states.get(p.id)?.using;

/** How many rounds are in and how many more there are, next to the hotbar: see bedrock_guns.py. Skill points stand above it for a moment. */
function hud(p, st) {
  st.hudAt = system.currentTick + 20;
  const left = count(p, rounds(st, st.ammo > 0 ? st.kind : choose(p, st))), what = SPECIAL[st.kind] && st.ammo > 0 ? ` §6${SPECIAL[st.kind].short}` : "", xp = got(p);
  p.onScreenDisplay.setActionBar(`${OWN.ammo}${switches(st) ? OWN.modes[modeOf(p, st)] : ""}${xp ? xp + "\n" : ""}${st.reloadAt ? "§eReloading" : `${st.ammo > 0 ? "§f" : "§c"}${st.ammo}§7/${left}${what}`}`);
}

// ---- reloading ----
/** What everybody sees of it. The phone counts the ticks itself: see moving() in bedrock_guns.py. */
const shown = (p, ticks) => attempt(() => { p.startItemCooldown("wl:reload", ticks); });
const arms = (p, ticks) => attempt(() => p.playAnimation(ticks ? "animation.wl.arms.reload" : "animation.wl.arms.still", { controller: "wl.arms", blendOutTime: 0.15, ...(ticks ? { stopExpression: `query.anim_time >= ${(ticks / 20).toFixed(2)}` } : {}) }));
const loadTime = (p, st) => Math.max(1, Math.round(st.gun.reload * (1 - perk(p, "reload"))));
/** No longer reloading: the gun goes back to where it was. */
function endReload(p, st, cut) {
  st.reloadAt = 0;
  shown(p, 0);
  if (cut) arms(p, 0);
  if (st.back) { st.back = false; setAim(p, st, true); }
}
export function startReload(p) {
  const st = states.get(p.id);
  if (!st || st.reloadAt) return;
  const next = choose(p, st);
  if (next === st.kind && st.ammo >= st.mag) return;
  if (!count(p, rounds(st, next))) return hud(p, st);
  const time = loadTime(p, st);
  st.reloadAt = system.currentTick + time;
  st.using = st.queued = false;
  if (st.aiming) { setAim(p, st, false); st.back = true; }
  shown(p, time + (st.gun.shells ? 4 : 0));                  // a little longer than one shell, so nothing twitches between two
  arms(p, st.gun.shells ? time * Math.max(1, Math.min(st.mag - (next === st.kind ? st.ammo : 0), count(p, rounds(st, next)))) : time);
  p.dimension.playSound("wl.reload_start", p.location, { volume: 0.8 });
  save(p, st);
  hud(p, st);
}

function finishReload(p, st) {
  const next = choose(p, st), left = count(p, rounds(st, next));
  st.reloadAt = 0;
  if (next !== st.kind && left) {                            // what is still in the gun goes back into the backpack
    if (st.ammo > 0) give(p, rounds(st), st.ammo);
    st.ammo = 0;
    st.kind = next;
    counted(st);
  }
  const n = Math.min(st.gun.shells ? 1 : st.mag, st.mag - st.ammo, left);
  if (n > 0) {
    take(p, rounds(st), n);
    st.ammo += n;
    counted(st);
    // shotguns go on with the next shell
    const more = st.gun.shells && st.ammo < st.mag && left > n;
    if (more) { const time = loadTime(p, st); st.reloadAt = system.currentTick + time; shown(p, time + 4); }
    p.dimension.playSound(more ? "wl.shell" : "wl.reload_end", p.location, { volume: 0.8 });
    if (!more) save(p, st);
  }
  if (!st.reloadAt) endReload(p, st);
  hud(p, st);
}

// ---- firing ----
/** Something living right in front, close enough for a bayonet. */
const inReach = p => (attempt(() => p.getEntitiesFromViewDirection({ maxDistance: 3.2 })) ?? []).sort((a, b) => a.distance - b.distance).find(({ entity: e }) => e.typeId !== "wl:turret" && (attempt(() => e.getComponent("minecraft:health").currentValue) ?? 0) > 0)?.entity;
/** A bayonet stabs what is in reach, with or without rounds in the gun. */
function stab(p, st, e) {
  const now = system.currentTick;
  st.stabbed = now;
  if (now - (st.loadedBy ?? -99) < 3 && st.reloadAt) endReload(p, st, true);         // this hit was a stab, not a reload
  if (now < (st.stabAt ?? 0)) return;
  st.stabAt = now + 10;
  const monster = e.matches({ families: ["monster"] }), damage = st.gun.stab * (1 + perk(p, "strength")) * (monster ? ambush(p, e) : 1), left = e.getComponent("minecraft:health")?.currentValue ?? 0;
  hurt(e, damage, p);
  p.dimension.playSound("game.player.attack.strong", p.location, { volume: 0.8, pitch: 1.3 });
  if (monster && left > 0) gain(p, "melee", Math.max(1, Math.round(Math.min(damage, left))));
  hud(p, st);
}
/** Empty: whatever was hit, the gun reloads, also right after its last shot. Only a bayonet stabs instead when it reaches something. */
function hitEmpty(p, st) {
  const now = system.currentTick;
  if (st.reloadAt || now - (st.stabbed ?? -99) < 3 || (st.gun.stab && inReach(p))) return;
  p.dimension.playSound("wl.dry", p.location, { volume: 0.6 });
  startReload(p);
  st.loadedBy = now;
}
/** `once` = one press, not a gun that keeps firing: a press that comes a moment too early still counts. */
function pullTrigger(p, st, once) {
  const now = system.currentTick;
  if (st.gun.own === "spin" && st.ammo > 0 && !st.reloadAt && now < (st.spunAt ?? 0)) return;
  if (st.ammo <= 0) { st.using = false; return hitEmpty(p, st); }
  if (now < st.next) { if (once && st.next - now <= OWN.early) st.queued = true; return; }
  st.queued = false;
  if (st.reloadAt) endReload(p, st, true);                   // there is something in it, so it fires
  st.next = now + Math.max(st.gun.delay, 1);
  st.ammo--;
  counted(st);
  if (st.using && --st.left <= 0) { st.using = false; st.next += OWN.burst.rest; }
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
  if (g.own === "rocket") {
    dim.playSound("wl.rocket", p.location, { volume: 3 });
    send(p, "missile");
    kick(p, st, 1);
    return;
  }
  const steady = st.aiming && system.currentTick - st.aimAt >= (g.slow ?? 0);          // a long barrel takes a moment
  const range = steady ? g.range_aim : g.range, calm = 1 - perk(p, "steady"), spread = (steady ? g.aim : g.hip) * calm;
  dim.playSound("wl." + (g.muz === "silencer" ? "silenced" : g.base), p.location, { volume: g.muz === "silencer" ? 1 : 3 });
  // a railgun goes through shields like Piercing Rounds, a flamethrower burns like Fire Rounds
  const kind = g.own === "rail" ? SPECIAL.ap : g.own === "flame" ? { burn: OWN.burn } : SPECIAL[st.kind], flame = g.own === "flame", mine = attempt(() => p.getComponent("minecraft:riding")?.entityRidingOn?.id);
  let clang = false;
  const hits = new Map();
  let mark = 0;
  for (let i = 0; i < g.pellets; i++) {
    const dir = spreadOut(view, spread);
    const stop = wall(dim, from, dir, range * 2);
    let end = stop ? stop.far : range * 2;
    let bodies = g.pierce + (kind?.pierce ?? 0);
    const seen = attempt(() => dim.getEntitiesFromRay(from, dir, { maxDistance: end, ignoreBlockCollision: true, excludeTypes: ["minecraft:player", "minecraft:item", "wl:turret", "wl:spit", "wl:rock", "wl:pool", "wl:bullet", "wl:slug", "wl:crate", "wl:oil_jack", "wl:wreck", "wl:crash_heli", "wl:crash_cargo", "wl:crash_gunship", "wl:pipe_bomb_flying", "wl:molotov_flying", "wl:grenade_flying", "wl:missile_flying"], excludeFamilies: ["wl_trader", "wl_survivor"] }), []).sort((a, b) => a.distance - b.distance);
    for (const { entity: e, distance } of seen) {
      if (bodies <= 0) break;
      if (e.id === mine) continue;                             // out of the window, not through the door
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
    if (flame) for (let t = 1.2; t < Math.min(end, 9); t += 1.3) attempt(() => dim.spawnParticle("minecraft:basic_flame_particle", along({ ...from, y: from.y - 0.25 }, dir, t)));
    else if (g.own === "rail") for (let t = 1.5; t < Math.min(end, 90); t += 1.2) attempt(() => dim.spawnParticle("minecraft:endrod", along({ ...from, y: from.y - 0.12 }, dir, t)));
    else if (i < 4) for (let t = 2; t < Math.min(end, 40); t += 4) attempt(() => dim.spawnParticle("minecraft:basic_crit_particle", along(from, dir, t)));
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
  if (mark) p.playSound("wl.hit", { volume: 0.6, pitch: mark === 2 ? 1.25 : 1 });
  kick(p, st, calm);
}
const kick = (p, { aiming, gun: g }, calm) => attempt(() => p.runCommand(`camerashake add @s ${Math.min(0.9, (aiming ? g.recoil_aim : g.recoil) * calm * 0.2).toFixed(2)} 0.12 rotational`));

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
/** Armor of bandits and bosses. */
const soak = e => FOES.BOSSES[e.typeId.slice(3)] ? 1 - 0.2 * (e.getDynamicProperty("wl:res") ?? 0) : 1 - (FOES.BANDITS[e.typeId.slice(3)]?.tough ?? 0);
function strike(e, damage, by) {
  if (!e.isValid) return;                // gone before the bullet got there
  if (e.matches({ families: ["wl_trader"] }) || (by && e.typeId === "minecraft:player" && (safe(e.dimension, e.location) || safe(by.dimension, by.location)))) return;
  damage *= soak(e);
  const h = e.getComponent("minecraft:health"), before = h.currentValue, how = by ? { cause: EntityDamageCause.entityAttack, damagingEntity: by } : { cause: EntityDamageCause.contact };
  if (before <= damage) { e.applyDamage(before * 4 + 1000, how); return; }
  e.applyDamage(damage, how);
  if (h.currentValue > before - damage) h.setCurrentValue(before - damage);
}

function tickPlayer(p) {
  const item = hand(p);
  let st = states.get(p.id);
  if (st && (!item || item.typeId !== st.id || p.selectedSlotIndex !== st.slot || item.getDynamicProperty(GUN) !== st.no)) { putAway(p, st); st = undefined; }
  if (!item || !GUNS[item.typeId]) return;
  if (!st) states.set(p.id, st = newState(p, item));
  const now = system.currentTick;
  if (st.reloadAt && now >= st.reloadAt) finishReload(p, st);
  if (p.isSneaking !== st.low) { st.low = p.isSneaking; if (st.low) crouch(p, st); }
  // every hit makes the gun wait a moment, and that tells about hits nothing else tells about: into the air on a phone
  const wait = attempt(() => p.getItemCooldown("wl_trigger")) ?? 0;
  if (wait > (st.wait ?? 0)) hit(p, st, false);
  st.wait = wait;
  if (st.using && st.gun.auto) pullTrigger(p, st);
  else if (st.queued && now >= st.next) pullTrigger(p, st, true);
  if (!st.using && !st.reloadAt && !st.saved && now > st.next + 4) save(p, st);
  if (st.aiming && now >= st.lensAt) { st.lensAt = Infinity; if (OWN.screens[st.gun.scope]) lens(p, OWN.screens[st.gun.scope], 72000); }
  if (now >= st.hudAt) hud(p, st);
}

/** A short tap on a block is no hit for a phone, it is a use of that block. When the block does nothing with it, and no use of the gun comes along, it was meant for the gun. */
const BUSY = new Set([...Object.keys(POWER.machines), ...Object.keys(BENCHES)].map(k => "wl:" + k));
const OPENS = /chest|barrel|shulker|furnace|smoker|hopper|dispenser|dropper|crafter|_table|workbench|anvil|door|fence_gate|button|lever|bell$|(^|[:_])bed$|sign$|stand$|loom|grindstone|stonecutter|lectern|jukebox|noteblock|repeater|comparator|daylight|beacon|cake|composter|cauldron|flower_pot|shelf|respawn_anchor|dragon_egg|command_block|structure_block|jigsaw|campfire|candle/;
export function tapped(p, id) {
  const st = states.get(p.id), at = system.currentTick;
  if (!st || BUSY.has(id) || OPENS.test(id)) return;
  system.runTimeout(() => attempt(() => { if (states.get(p.id) === st && Math.max(st.usedAt ?? -99, st.hitAt ?? -99, st.openAt ?? -99) < at - 1) hit(p, st, false); }), 3);
}

/** The game says that somebody uses a gun. */
export function used(p, id) { const st = states.get(p.id); if (st?.id === id) useGun(p, st); }

export function startGuns() {
  const use = ({ source, itemStack }) => { if (GUNS[itemStack?.typeId]) used(source, itemStack.typeId); };
  world.afterEvents.itemStartUse.subscribe(use);
  world.afterEvents.itemUse.subscribe(use);
  // hitting is shooting, so a gun digs nothing
  world.beforeEvents.playerBreakBlock.subscribe(e => { if (GUNS[e.itemStack?.typeId]) e.cancel = true; });
  world.afterEvents.playerSwingStart.subscribe(({ player, swingSource }) => {
    const st = states.get(player.id), sure = swingSource === "Attack" || swingSource === "Mine";
    if (!st || !GUNS[hand(player)?.typeId] || (!sure && swingSource !== "None" && swingSource !== "Event")) return;
    if (sure) return hit(player, st, swingSource === "Mine");
    // a swing nobody explains: into the air, most likely. Unless it came with a use or with a hit that counted already
    system.run(() => attempt(() => { const now = system.currentTick; if (states.get(player.id) === st && now - (st.usedAt ?? -99) > 3) hit(player, st, false); }));
  });
  world.beforeEvents.playerInteractWithBlock.subscribe(({ player: p, block, itemStack, isFirstEvent }) => {
    if (GUNS[itemStack?.typeId] && isFirstEvent && p.inputInfo.lastInputModeUsed === "Touch") tapped(p, block.typeId);
  });
  world.afterEvents.playerInteractWithBlock.subscribe(({ player }) => { const st = states.get(player.id); if (st) st.openAt = system.currentTick; });
  // sneak twice quickly: reload early
  world.afterEvents.playerButtonInput.subscribe(({ player: p, button, newButtonState }) => attempt(() => {
    const st = states.get(p.id), now = system.currentTick;
    if (!st || button !== InputButton.Sneak || newButtonState !== ButtonState.Pressed) return;
    if (switches(st) && holding(st)) { st.sneakAt = -99; return; }              // that is another way to fire, see crouch()
    if (now - (st.sneakAt ?? -99) <= 9) { st.sneakAt = -99; startReload(p); } else st.sneakAt = now;
  }));
  // an empty gun loads whatever it hits, even when the swing itself went unnoticed
  const touched = ({ damagingEntity: p }) => attempt(() => { const st = p.typeId === "minecraft:player" && states.get(p.id); if (st && !st.gun.stab && st.ammo <= 0 && GUNS[hand(p)?.typeId]) hitEmpty(p, st); });
  world.afterEvents.entityHitEntity.subscribe(touched);
  world.afterEvents.entityHitBlock.subscribe(touched);
  // a bayonet stabs whatever is hit
  world.afterEvents.entityHitEntity.subscribe(({ damagingEntity: p, hitEntity: e }) => attempt(() => {
    const st = p.typeId === "minecraft:player" && states.get(p.id);
    if (st?.gun.stab && e.isValid && e.typeId !== "wl:turret") stab(p, st, e);
  }));
  world.beforeEvents.playerLeave.subscribe(({ player }) => { const st = states.get(player.id); if (st) attempt(() => save(player, st)); states.delete(player.id); tells.delete(player.id); });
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
const slotOf = k => PARTS[k]?.slot ?? "scope";
const idOf = g => "wl:" + [g.base, ...[g.scope, g.muz, g.rail].filter(k => k !== "none")].join("_");
/** What is on a gun: { scope: "red_dot", muzzle: "silencer", ... }. */
export function partsOf(item) {
  const g = GUNS[item?.typeId];
  return g ? Object.fromEntries([g.scope, g.muz, g.rail].filter(k => k !== "none").concat(unseen(item)).map(k => [slotOf(k), k])) : {};
}
/** The same gun with other things on it. Undefined when something doesn't fit. */
export function refit(item, on) {
  const { base } = GUNS[item.typeId], id = idOf({ base, scope: on.scope ?? "none", muz: on.muzzle ?? "none", rail: on.rail ?? "none" });
  if (!GUNS[id] || Object.values(on).some(k => PARTS[k] && !PARTS[k].fits.includes(base))) return;
  const { ammo, kind } = inside(item), gun = makeGun(id, ammo, HIDDEN.map(s => on[s]).filter(k => k), kind);
  gun.nameTag = item.nameTag;
  return gun;
}
/** How much would be lost with this one? A trader gets the plainest. */
export const worth = item => Object.keys(partsOf(item)).length * 1000 + inside(item).ammo + (item.nameTag ? 1e6 : 0);
