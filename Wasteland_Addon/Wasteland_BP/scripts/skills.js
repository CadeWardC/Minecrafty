import { ItemStack, system, world } from "@minecraft/server";
import { ActionFormData } from "@minecraft/server-ui";
import { GUNS, MOBS, RULES, SKILLS, SKILL_RULES as R } from "./config.js";
import { night } from "./undead.js";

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

export async function showSkills(p) {
  const text = Object.entries(SKILLS).map(([k, s]) => {
    const lv = level(p, k), more = lv < R.max ? `   §8${Math.floor(xpOf(p, k))} of ${need(lv)} XP` : "   §8highest level";
    return `${s.color}§l${s.name}§r  level ${lv}${more}\n§7${s.how}\n` + Object.entries(s.perks).map(([q, [, t]]) => "§f" + t.replace("{}", Math.floor(perk(p, q) * 100 + 1e-6))).join("\n");
  });
  await new ActionFormData().title("Skills").body(`§7Skills grow as you use them, up to level ${R.max}. Dying costs about half the levels in ${R.death.skills.join(" or ")} of them, at random.\n\n${text.join("\n\n")}\n`).button("Close").show(p);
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

const UNDEAD = new Set([...Object.keys(MOBS), ..."zombie husk drowned zombie_villager zombie_villager_v2".split(" ").map(x => "minecraft:" + x)]);
export function startSkills() {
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
  world.afterEvents.playerLeave.subscribe(({ playerId }) => recent.delete(playerId));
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
