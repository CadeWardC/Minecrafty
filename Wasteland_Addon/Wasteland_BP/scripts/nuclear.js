// Radiation, the reactor, the city's power station, the radio and its locked bunkers. The numbers are in nuclear.py
import { BlockPermutation, BlockVolume, EntityDamageCause, ItemStack, system, world } from "@minecraft/server";
import { ModalFormData } from "@minecraft/server-ui";
import { NAMES, NUKE, SKILL_RULES } from "./config.js";
import { safe, zones } from "./havens.js";
import { fair } from "./roster.js";
import { gain } from "./skills.js";
import { count, take } from "./util.js";

const attempt = (f, fallback) => { try { return f(); } catch { return fallback; } };
const roll = (a, b) => a + Math.floor(Math.random() * (b - a + 1)), HOME = "minecraft:overworld";
const say = (p, text) => p.onScreenDisplay.setActionBar(text);
const flat = (a, x, z) => Math.hypot(a.x - x, a.z - z);
const { rad: R, reactor: C, grid: G, radio: Q, bunker: B } = NUKE;

// ---- radiation: places that keep it for ever, and leaks that end. Kept with the world ----
const hot = new Map();         // "dimension,x,y,z" -> { dim, x, y, z, left } (left = seconds, nothing for a ruined reactor)
const spotKey = (dim, l) => `${dim.id},${Math.floor(l.x)},${Math.floor(l.y)},${Math.floor(l.z)}`;
function keepHot(key) { const h = hot.get(key); world.setDynamicProperty(`wl:q:${key}`, h ? h.left ?? -1 : undefined); }
export function contaminate(dim, l, left) {
  const key = spotKey(dim, l);
  hot.set(key, { dim: dim.id, x: l.x + 0.5, y: l.y + 0.5, z: l.z + 0.5, left });
  keepHot(key);
}
export const radiation = () => hot;
const dose = new Map();        // player id -> seconds they were in it
export const doses = dose;
const SLOTS = ["Head", "Chest", "Legs", "Feet"];
const suited = p => { const e = p.getComponent("minecraft:equippable"); return R.suit.every((k, i) => e?.getEquipment(SLOTS[i])?.typeId === "wl:" + k); };
const inside = p => { for (const h of hot.values()) if (h.dim === p.dimension.id && Math.hypot(h.x - p.location.x, h.y - p.location.y, h.z - p.location.z) <= (h.left === undefined ? R.site : R.leak)) return true; return false; };
function exposed(p, beat) {
  const zone = inside(p), had = dose.get(p.id) ?? 0;
  if (zone) p.playSound("note.hat", { volume: 0.5, pitch: 1.8 });
  const burns = !zone && (count(p, "uranium") > 0 || p.getComponent("minecraft:equippable")?.getEquipment("Offhand")?.typeId === "wl:uranium");
  if (!zone && !burns && !had) return;
  if (!zone && !burns || suited(p)) {
    dose.set(p.id, Math.max(0, had - 1));
    if (zone) say(p, "§7Radiation. Your suit keeps it out");
    return;
  }
  const now = Math.min(R.most, had + 1);
  dose.set(p.id, now);
  p.playSound("note.hat", { volume: 0.6, pitch: 2 });
  say(p, zone ? "§aRadiation! Get out, or wear a full Hazard Suit" : "§aThe uranium burns you. Put it away, or wear a full Hazard Suit");
  if (beat % R.every || now <= R.grace) return;
  p.applyDamage(R.hurt[now > R.bad ? 1 : 0], { cause: EntityDamageCause.magic });
}

// ---- the reactor, called by power.js. n.fuel = seconds, like in a generator ----
export function feedReactor(p, n, keep, middle) {
  if (n.fuel > C.rod * (C.most - 1)) return say(p, `§eIt holds ${C.most} Fuel Rods, no more`);
  take(p, "uranium_rod", 1);
  n.fuel += C.rod;
  keep(n);
  p.dimension.playSound("place.copper", middle(n), { pitch: 0.6 });
  return true;
}
/** It is not there any more. While it runs that is bad news. */
export function reactorGone(n, at) {
  const dim = world.getDimension(n.dim);
  if (!n.on) { const rods = Math.floor(n.fuel / C.rod); if (rods) attempt(() => dim.spawnItem(new ItemStack("wl:uranium_rod", rods), at)); return; }
  contaminate(dim, n.at, R.lasts);
  dim.playSound("random.fizz", at, { volume: 3, pitch: 0.5 });
  for (const p of dim.getPlayers({ location: at, maxDistance: 64 })) p.sendMessage(`§aA reactor broke! It leaks radiation for ${Math.floor(R.lasts / 60)} minutes.`);
}

// ---- vaults and bunkers: the door is made of a block that is nowhere else ----
export function openDoor(n) {
  const dim = world.getDimension(n.dim), { x, y, z } = n.at;
  dim.runCommand(`fill ${x - 4} ${y - 2} ${z - 4} ${x + 4} ${y + 4} ${z + 4} air replace reinforced_deepslate`);
  dim.playSound("open.iron_door", n.at, { volume: 2, pitch: 0.5 });
  dim.playSound("tile.piston.in", n.at, { volume: 2, pitch: 0.6 });
}
export function openVault(n, keep) {
  n.mode = 1;
  keep(n);
  openDoor(n);
  for (const p of world.getDimension(n.dim).getPlayers({ location: n.at, maxDistance: 12 })) say(p, "§6The vault is open");
}
/** The code comes from the radio. A keypad that was put down without it makes up its own. */
export const newCode = () => heard?.stage === 2 ? heard.code : roll(1000, 9999);
export async function askCode(p, n, open, noise) {
  if (n.on) return say(p, "§7It is open");
  p.playSound("random.click", { volume: 0.6, pitch: 1.6 });
  const r = await new ModalFormData().title("Keypad").textField("Four numbers. A radio may tell you the code", "0000").submitButton("Open").show(p);
  if (!r.canceled) enterCode(p, n, r.formValues[0], open, noise);
}
export function enterCode(p, n, text, open, noise) {
  if (n.on) return;
  if (Number(text) !== n.mode) {
    say(p, "§cWrong code. Something heard that");
    p.dimension.playSound("note.bass", n.at, { volume: 2, pitch: 0.5 });
    return noise(n);
  }
  if (heard?.stage === 2 && heard.code === n.mode) { heard.stage = 3; keepHeard(); }
  open(n);
  openDoor(n);
  say(p, "§6The bunker is open");
  gain(p, "scavenging", SKILL_RULES.xp.loot * 4);
}

// ---- the radio. stage: 1 told, 2 built, 3 open ----
let heard;                     // { x, z, code, stage, at }
export const bunkerNow = () => heard;
const keepHeard = () => world.setDynamicProperty("wl:bunker", JSON.stringify(heard));
const clock = () => world.getAbsoluteTime();
export function listen(p, n) {
  if (!n.on) return say(p, "§eThe radio needs power. Run a cable to it");
  const age = heard ? clock() - heard.at : Infinity;
  if (!heard || age >= (heard.stage === 3 ? Q.wait : Q.old)) {
    if (n.dim !== HOME) return say(p, "§7Only static down here");
    const a = roll(Q.near, Q.far) * (Math.random() < 0.5 ? -1 : 1), b = roll(-Q.far, Q.far), side = Math.random() < 0.5;
    heard = { x: n.at.x + (side ? a : b), z: n.at.z + (side ? b : a), code: roll(1000, 9999), stage: 1, at: clock() };
    keepHeard();
  }
  if (heard.stage < 3) return tellBunker(p.dimension, n.at);
  p.dimension.playSound("random.fizz", n.at, { volume: 0.3, pitch: 1.8 });
  say(p, `§7Only static. Try again in §f${Math.ceil((Q.wait - age) / 1200)}§7 min`);
}
function tellBunker(dim, at) {
  dim.playSound("note.bit", at, { pitch: 1.6 });
  for (const p of dim.getPlayers({ location: at, maxDistance: 24 })) p.sendMessage(`§6[Radio] §7...locked bunker at x §e${heard.x}§7, z §e${heard.z}§7. Look for a mast with a red flag. The code is §a${heard.code}`);
}
/** Somebody is close: now it has to be there. Never on top of what people built. */
function build(devices) {
  const dim = world.getDimension("overworld"), p = dim.getPlayers().find(q => flat(q.location, heard.x, heard.z) <= B.seen);
  if (!p) return;
  const top = attempt(() => dim.getTopmostBlock({ x: heard.x, z: heard.z }));
  if (!top) return;
  const at = { x: heard.x, y: top.location.y + 1, z: heard.z };
  if (safe(dim, at, 20) || devices.some(n => n.dim === HOME && Math.hypot(n.at.x - at.x, n.at.y - at.y, n.at.z - at.z) <= 24)) { heard.x += 60; keepHeard(); return tellBunker(dim, p.location); }
  world.structureManager.place("wl:locked_bunker", dim, { x: at.x - B.half, y: at.y - B.ground - 1, z: at.z - B.half });
  heard.stage = 2;
  keepHeard();
  for (const q of dim.getPlayers({ location: at, maxDistance: 64 })) q.sendMessage("§6There it is: the mast of the locked bunker.");
}

// ---- the city's power station ----
export function fixGrid(p, n, turn) {
  const free = p.getGameMode() === "Creative", need = Object.entries(G.needs);
  if (!free && need.some(([k, x]) => count(p, k) < x)) return say(p, "§eBroken. Bring " + need.map(([k, x]) => `${x} ${NAMES[k]}`).join(", "));
  if (!free) for (const [k, x] of need) take(p, k, x);
  turn(n, true);
  p.dimension.playSound("beacon.activate", n.at, { volume: 3, pitch: 0.7 });
  for (const q of p.dimension.getPlayers({ location: n.at, maxDistance: G.range })) q.sendMessage("§6The power is back on in this city! Street lights and gas pumps work again.");
  gain(p, "building", SKILL_RULES.xp.repair * 5);
}
const DARK = () => BlockPermutation.resolve("minecraft:waxed_weathered_copper_bulb", { lit: false }), LIT = () => BlockPermutation.resolve("minecraft:waxed_weathered_copper_bulb", { lit: true });
export function streetLights(n) {
  const dim = world.getDimension(n.dim);
  for (const p of dim.getPlayers({ location: n.at, maxDistance: G.view })) attempt(() => {
    const { x, y, z } = p.location, found = dim.getBlocks(new BlockVolume({ x: x - 15, y: y - 10, z: z - 15 }, { x: x + 16, y: y + 21, z: z + 16 }), { includePermutations: [DARK()] }, true);
    for (const l of found.getBlockLocationIterator()) dim.setBlockPermutation(l, LIT());
  });
}

// ---- ore: only an iron pickaxe or better gets something out ----
const PICKS = new Set(SKILL_RULES.picks[2]);
function mined({ player: p, brokenBlockPermutation: b, itemStackBeforeBreak: tool, block }) {
  const o = NUKE.ore[b.type.id.slice(3)];
  if (!o || !b.type.id.startsWith("wl:") || p.getGameMode() === "Creative" || !PICKS.has(tool?.typeId)) return;
  block.dimension.spawnItem(new ItemStack("wl:" + o.drop, roll(...o.many)), block.center());
}

export function startNuclear(machines) {
  let beat = 0;
  world.afterEvents.worldLoad.subscribe(() => {
    for (const id of world.getDynamicPropertyIds()) if (id.startsWith("wl:q:")) { const [dim, x, y, z] = id.slice(5).split(","), left = world.getDynamicProperty(id); hot.set(id.slice(5), { dim, x: +x + 0.5, y: +y + 0.5, z: +z + 0.5, left: left < 0 ? undefined : left }); }
    heard = attempt(() => JSON.parse(world.getDynamicProperty("wl:bunker")));
  });
  system.runInterval(() => {
    beat++;
    for (const [key, h] of hot) if (h.left !== undefined) {
      if (--h.left <= 0) hot.delete(key);
      if (h.left <= 0 || beat % 10 === 0) keepHot(key);
      attempt(() => { for (let i = 0; i < 8; i++) world.getDimension(h.dim).spawnParticle("minecraft:villager_happy", { x: h.x + (Math.random() - 0.5) * R.leak * 1.4, y: h.y + Math.random() * 3, z: h.z + (Math.random() - 0.5) * R.leak * 1.4 }); });
    }
    for (const p of world.getAllPlayers()) if (fair(p) && !safe(p.dimension, p.location)) attempt(() => exposed(p, beat));
    if (heard?.stage === 1) attempt(() => build(machines()));
  }, 20);
  world.afterEvents.playerBreakBlock.subscribe(e => attempt(() => mined(e)));
  world.afterEvents.playerLeave.subscribe(({ playerId }) => dose.delete(playerId));
}
