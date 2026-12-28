import { EntityDamageCause, ItemStack, system, world } from "@minecraft/server";
import { ActionFormData } from "@minecraft/server-ui";
import { CARS, CAR_RULES, GUNS, MOBS, RULES, SKILLS, SKILL_RULES as R } from "./config.js";
import { byScript, heldGun } from "./guns.js";
import { all, fair } from "./roster.js";
import { night, unaware } from "./undead.js";
import { give } from "./util.js";

// Levels and XP live on the player as wl:<skill> and wl:<skill>_xp.
const PERK = Object.fromEntries(Object.entries(SKILLS).flatMap(([k, s]) => Object.entries(s.perks).map(([p, [rate]]) => [p, [k, rate]])));
const recent = new Map();      // what a player just earned, for the line above the hotbar
const attempt = (f, fallback) => { try { return f(); } catch { return fallback; } };
const isPlayer = p => p?.typeId === "minecraft:player";
export const level = (p, k) => (isPlayer(p) && p.getDynamicProperty("wl:" + k)) || 0;
const xpOf = (p, k) => p.getDynamicProperty(`wl:${k}_xp`) ?? 0;
const need = lv => R.need[0] + R.need[1] * lv;
/** What a perk is worth to this player, from 0 to 1. */
export const perk = (p, name) => PERK[name][1] * level(p, PERK[name][0]) / 1000;
/** The same in the steps that the game can do. */
const steps = (p, name) => Math.floor(perk(p, name) / R.step[name] + 1e-6), worth = (p, name) => name in R.step ? steps(p, name) * R.step[name] : perk(p, name);
/** Hardly to be heard in an electric car. */
const hush = p => CARS[attempt(() => p.getComponent("minecraft:riding")?.entityRidingOn?.typeId)]?.electric ? CAR_RULES.hush : 0;
export const quiet = p => Math.max(hush(p), worth(p, "quiet"));
export const lucky = (p, name) => Math.random() < perk(p, name);

export function gain(p, k, xp) {
  let lv = level(p, k);
  if (!isPlayer(p) || lv >= R.max || !(xp > 0)) return;
  let have = xpOf(p, k) + xp;
  const before = lv, r = recent.get(p.id), now = system.currentTick;
  while (lv < R.max && have >= need(lv)) { have -= need(lv); lv++; }
  p.setDynamicProperty("wl:" + k, lv);
  p.setDynamicProperty(`wl:${k}_xp`, lv >= R.max ? 0 : have);
  recent.set(p.id, { k, got: (r?.k === k && now < r.until ? r.got : 0) + xp, until: now + 50, told: false });
  if (lv > before) {
    p.sendMessage(`${SKILLS[k].color}${SKILLS[k].name}§7 is now level §f${lv}§7. See your skills with §e/wl:skills`);
    p.playSound("random.levelup", { volume: 0.5, pitch: 1.6 });
  }
}

/** The end of the ammo line and the dashboard: empty unless a skill just went up. */
export function tail(p) {
  const r = recent.get(p.id);
  if (!r || system.currentTick >= r.until) return "";
  const lv = level(p, r.k);
  return `    ${SKILLS[r.k].color}${SKILLS[r.k].name} ${lv}  ${Math.floor(xpOf(p, r.k) * 100 / need(lv))}%  +${Math.floor(r.got)} XP`;
}

/** The same in short, for the ammo next to the hotbar. */
export function got(p) {
  const r = recent.get(p.id);
  return r && system.currentTick < r.until ? `${SKILLS[r.k].color}+${Math.floor(r.got)} XP` : "";
}

export async function showSkills(p) {
  const text = Object.entries(SKILLS).map(([k, s]) => {
    const lv = level(p, k), more = lv < R.max ? `   §8${Math.floor(xpOf(p, k))} of ${need(lv)} XP` : "   §8highest level";
    return `${s.color}§l${s.name}§r  level ${lv}${more}\n§7${s.how}\n` + Object.entries(s.perks).map(([q, [, t]]) => "§f" + t.replace("{}", Math.floor(worth(p, q) * 100 + 1e-6))).join("\n");
  });
  await new ActionFormData().title("Skills").body(`§7Skills grow as you use them, up to level ${R.max}. Dying costs about half the levels in ${R.death.skills.join(" to ")} of them, at random.\n\n${text.join("\n\n")}\n`).button("Close").show(p);
}

export function setAll(p, lv) { for (const k in SKILLS) { p.setDynamicProperty("wl:" + k, lv); p.setDynamicProperty(`wl:${k}_xp`, 0); } }

/** What a death costs: about half of a few skills at random, and what was on the way to their next level. */
function pay(p) {
  const roll = ([a, b]) => a + Math.floor(Math.random() * (b - a + 1)), can = Object.keys(SKILLS).filter(k => level(p, k) > 0);
  let lost = 0;
  for (let n = roll(R.death.skills); n > 0 && can.length; n--) {
    const [k] = can.splice(Math.floor(Math.random() * can.length), 1), lv = level(p, k), less = Math.ceil(lv * roll(R.death.percent) / 100);
    p.setDynamicProperty("wl:" + k, lv - less);
    p.setDynamicProperty(`wl:${k}_xp`, 0);
    p.sendMessage(`${SKILLS[k].color}${SKILLS[k].name}§7 drops from §f${lv}§7 to §f${lv - less}`);
    lost += less;
  }
  return lost;
}
function died(p) {
  const lost = pay(p), days = Math.floor((p.getDynamicProperty("wl:lived") ?? 0) / 24000);
  recent.delete(p.id);
  p.setDynamicProperty("wl:lived", 0);
  p.setDynamicProperty("wl:died");
  p.onScreenDisplay.setTitle("§cYou died", { subtitle: lost ? `§7It cost you §e${lost}§7 skill level${lost > 1 ? "s" : ""}` : "§7You had no skill levels to lose", fadeInDuration: 10, stayDuration: 70, fadeOutDuration: 20 });
  p.sendMessage(`§7Days survived: §f${days}§7. Your gear is where you died.`);
}

// ---- stealth ----
/** What a hit on a zombie that has not noticed the player is multiplied by. */
export function ambush(p, e) {
  if (!isPlayer(p) || !unaware(e)) return 1;
  gain(p, "stealth", R.xp.ambush);
  return 1 + perk(p, "ambush");
}
const last = new Map();        // where everybody was 2 seconds ago
function sneaking() {
  for (const p of world.getAllPlayers()) attempt(() => {
    const at = p.location, was = last.get(p.id), far = (a, b) => Math.hypot(a.x - b.x, a.y - b.y, a.z - b.z);
    last.set(p.id, at);
    if (!p.isSneaking || !fair(p) || !was || Math.hypot(at.x - was.x, at.z - was.z) < R.sneak.move) return;
    const near = all("wl_undead").filter(e => e.dimension.id === p.dimension.id && far(e.location, at) < R.sneak.near);
    if (near.length && near.every(unaware)) gain(p, "stealth", R.xp.sneak);
  });
}
/** Things the game itself has to know: how close zombies look, and how fast somebody digs. */
function settle(p) {
  const n = Math.max(steps(p, "quiet"), Math.round(hush(p) / R.step.quiet)), tag = n ? "wl.q" + n : "";
  if (!p.hasTag(tag || "wl.quiet") === !!tag) {
    for (const t of p.getTags()) if (/^wl\.q(\d+|uiet)$/.test(t)) p.removeTag(t);
    if (tag) { p.addTag(tag); p.addTag("wl.quiet"); }
  }
  const h = steps(p, "dig"), tool = h && p.getComponent("minecraft:equippable")?.getEquipment("Mainhand");
  if (tool && /_(pickaxe|shovel|axe)$/.test(tool.typeId) && (p.getEffect("haste")?.amplifier ?? 0) < h) p.addEffect("haste", 60, { amplifier: h - 1, showParticles: false });
}

// ---- medic ----
/** Call it before the medicine works. Pays the XP, helps friends close by, and returns how many ticks longer to heal. */
export function heal(p, item, effects) {
  const points = effects.reduce((n, [id, strength, time]) => n + (id === "regeneration" ? time * 2 ** strength / 50 : 4 * 2 ** strength), 0);
  const missing = q => { const h = q.getComponent("minecraft:health"); return h.effectiveMax - h.currentValue; };
  let done = Math.min(missing(p), points * (1 + perk(p, "heal")));
  const share = points * perk(p, "share");
  if (share > 0) for (const q of p.dimension.getPlayers({ location: p.location, maxDistance: R.share })) {
    if (q.id === p.id || !fair(q) || missing(q) <= 0) continue;
    done += Math.min(missing(q), share);
    q.addEffect("regeneration", Math.ceil(share * 25), { amplifier: 1, showParticles: false });
    q.sendMessage(`${SKILLS.medic.color}${p.name}§7 patched you up.`);
  }
  gain(p, "medic", Math.floor(done * R.xp.heal));
  if (lucky(p, "spare")) system.run(() => attempt(() => give(p, item.slice(3), 1)));
  return Math.round(points * perk(p, "heal") * 25);
}

// ---- digging ----
const GROUND = new Set(R.ground);
function dug({ player: p, brokenBlockPermutation: b, itemStackBeforeBreak: tool, block }) {
  if (!fair(p)) return;
  const id = b.type.id, ore = R.ores[id], drop = (what, n) => block.dimension.spawnItem(new ItemStack(what, n), block.center());
  if (!ore && !GROUND.has(id)) return;
  if (lucky(p, "find")) drop("wl:scrap", 1);
  if (!ore) { gain(p, "digging", R.xp.dig); return; }
  const tier = R.picks.findIndex(l => l.includes(tool?.typeId));
  if (tier < ore[2]) return;
  if (attempt(() => tool.getComponent("minecraft:enchantable")?.hasEnchantment("silk_touch"))) return;        // it gives the block back: one ore would pay for ever
  gain(p, "digging", R.xp.ore);
  if (lucky(p, "ore")) drop(ore[0], ore[1]);
}

const UNDEAD = new Set([...Object.keys(MOBS), ..."zombie husk drowned zombie_villager zombie_villager_v2".split(" ").map(x => "minecraft:" + x)]);
export function startSkills() {
  world.afterEvents.playerBreakBlock.subscribe(e => attempt(() => dug(e)));
  system.runInterval(sneaking, 40);
  system.runInterval(() => { for (const p of world.getAllPlayers()) attempt(() => settle(p)); }, 20);
  // a hit without a gun
  world.beforeEvents.entityHurt.subscribe(ev => {
    const e = ev.hurtEntity, p = ev.damageSource.damagingEntity;
    if (byScript || ev.damageSource.cause !== EntityDamageCause.entityAttack || !isPlayer(p)) return;
    if (heldGun(p)) { ev.cancel = true; return; }          // that was the trigger, not a punch
    if (!attempt(() => e.matches({ families: ["monster"] }))) return;
    const fresh = unaware(e), damage = ev.damage * (1 + perk(p, "strength")) * (fresh ? 1 + perk(p, "ambush") : 1);
    const left = e.getComponent("minecraft:health").currentValue, push = 0.25 * perk(p, "shove"), a = p.location, b = e.location, d = Math.hypot(b.x - a.x, b.z - a.z) || 1;
    ev.damage = damage;
    system.run(() => attempt(() => {
      gain(p, "melee", Math.max(1, Math.round(Math.min(damage, left))));
      if (fresh) gain(p, "stealth", R.xp.ambush);
      if (push && e.isValid) e.applyImpulse({ x: (b.x - a.x) / d * push, y: 0, z: (b.z - a.z) / d * push });
    }));
  });
  world.afterEvents.entityDie.subscribe(({ deadEntity: e, damageSource }) => {
    if (e.typeId === "minecraft:player") { e.setDynamicProperty("wl:died", true); return; }
    const p = damageSource.damagingEntity;
    if (!isPlayer(p) || !UNDEAD.has(e.typeId)) return;
    const drop = (id, n) => attempt(() => e.dimension.spawnItem(new ItemStack(id, n), e.location));
    if (lucky(p, "scrap")) drop("wl:scrap", 1);
    if (lucky(p, "ammo")) drop("wl:" + R.ammo[0], Math.floor((R.ammo[1] + R.ammo[2]) / 2));
    gain(p, "scavenging", R.xp.kill * (night() ? RULES.night.xp : 1));
  });
  // also covers somebody who left the game on the death screen
  world.afterEvents.playerSpawn.subscribe(({ player }) => { if (player.getDynamicProperty("wl:died")) died(player); });
  world.afterEvents.playerLeave.subscribe(({ playerId }) => { recent.delete(playerId); last.delete(playerId); });
  system.runInterval(() => {
    // a line of its own, a moment later so it doesn't wipe out another message. Guns and cars show it on theirs
    for (const p of world.getAllPlayers()) attempt(() => {
      const r = recent.get(p.id);
      if (!r || r.told || system.currentTick < r.until - 30) return;
      r.told = true;
      if (!GUNS[p.getComponent("minecraft:equippable")?.getEquipment("Mainhand")?.typeId]) p.onScreenDisplay.setActionBar(tail(p).trim());
    });
  }, 5);
  system.runInterval(() => { for (const p of world.getAllPlayers()) p.setDynamicProperty("wl:lived", (p.getDynamicProperty("wl:lived") ?? 0) + 100); }, 100);
}
