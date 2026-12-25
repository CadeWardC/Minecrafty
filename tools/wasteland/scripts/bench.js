import { ActionFormData } from "@minecraft/server-ui";
import { BENCHES, BENCH_OF, CHEM, NAMES, PARTS, POWER, SCOPES, TABS } from "./config.js";
import { fitPart, fitted, heldGun } from "./guns.js";
import { gain, lucky } from "./skills.js";
import { benchNear, powered } from "./power.js";
import { count, give, take } from "./util.js";

const made = r => NAMES[r.item] + (r.n > 1 ? ` x${r.n}` : "");
const cost = r => Object.entries(r.cost).map(([k, n]) => `${n} ${NAMES[k]}`).join(", ");
const canMake = (p, r) => Object.entries(r.cost).every(([k, n]) => count(p, k) >= n);

/** Which bench a block is. A Powered Bench is a Gunsmithing Bench too. */
const kindOf = block => block.typeId === "wl:power_bench" ? "gun_bench" : block.typeId.slice(3);

/** True while the bench still stands and the player is next to it. */
function inReach(player, block) {
  try {
    const a = player.location, b = block.location;
    return player.dimension.id === block.dimension.id && (BENCHES[kindOf(block)] || block.typeId === "wl:chem" && powered(block)) && Math.hypot(a.x - b.x - 0.5, a.y - b.y, a.z - b.z - 0.5) <= 8;
  } catch { return false; }
}

export async function openBench(player, block) {
  const kind = kindOf(block), bench = BENCHES[kind], fit = kind === "attach_bench";
  const form = new ActionFormData().title(bench.name).body("What do you want to work on?");
  const tabs = TABS.filter(t => bench.tabs.includes(t.name));
  for (const t of tabs) form.button(t.color + t.name, t.icon);
  if (fit) form.button("§6Work on your Gun", "textures/items/wl/scope");
  const res = await form.show(player);
  if (res.canceled) return;
  if (fit && res.selection === tabs.length) return openFit(player, block, "");
  await openTab(player, block, tabs[res.selection], "");
}
/** Chemistry has a station of its own. */
export const openChem = (player, block) => { player.dimension.playSound("block.brewing_stand.brew", block.center(), { volume: 0.8 }); return openTab(player, block, TABS.find(t => t.name === CHEM), ""); };
const away = tab => tab?.name === CHEM ? "§cYou need to be next to a chemistry station with power" : (n => `§cYou need to be next to ${/^[aeiou]/.test(n) ? "an" : "a"} ${n}`)(BENCHES[tab ? BENCH_OF[tab.name] : "attach_bench"].name.toLowerCase());

async function openFit(player, block, message) {
  const g = heldGun(player), names = { ...SCOPES, ...Object.fromEntries(Object.entries(PARTS).map(([k, d]) => [k, d.name])) }, keys = Object.keys(names);
  const form = new ActionFormData().title("Work on your Gun").body(`§7In your hand: §f${g ? [g.name, ...fitted(player).map(k => names[k])].join(" + ") : "nothing"}` + (message ? "\n\n" + message : ""));
  for (const k of keys) form.button(names[k] + (PARTS[k] ? "\n§8" + PARTS[k].tip : ""), "textures/items/wl/" + k);
  form.button("Take everything off");
  form.button("Back");
  const res = await form.show(player);
  if (res.canceled) return;
  if (res.selection > keys.length) return openBench(player, block);
  if (!inReach(player, block)) return player.onScreenDisplay.setActionBar(away());
  return openFit(player, block, fitPart(player, keys[res.selection] ?? "none"));
}

async function openTab(player, block, tab, message) {
  const mats = [...new Set(tab.recipes.flatMap(r => Object.keys(r.cost)))];
  const have = "§7You have: " + mats.map(k => `${NAMES[k]} §f${count(player, k)}§7`).join(", ");
  const form = new ActionFormData().title(tab.name).body(have + (tab.recipes[0].ammo && benchNear(player) ? "\n§bPowered bench: twice as much" : "") + (message ? "\n\n" + message : ""));
  for (const r of tab.recipes) form.button(`${canMake(player, r) ? "" : "§8"}${r.label}\n§8${cost(r)}`, r.icon);
  form.button(tab.name === CHEM ? "Close" : "Back");
  const res = await form.show(player);
  if (res.canceled) return;
  if (res.selection === tab.recipes.length) return tab.name === CHEM ? undefined : openBench(player, block);
  if (!inReach(player, block)) return player.onScreenDisplay.setActionBar(away(tab));
  return openTab(player, block, tab, craft(player, tab.recipes[res.selection]));
}

/** Makes one batch and returns the line to show. */
export function craft(player, r) {
  if (!canMake(player, r)) { player.playSound("random.click", { pitch: 0.6 }); return `§cNot enough. ${made(r)} needs ${cost(r)}`; }
  const good = lucky(player, { building: "double", scavenging: "salvage", mechanics: "save" }[r.skill]), twice = good && r.skill !== "mechanics", times = (twice ? 2 : 1) * (r.ammo && benchNear(player) ? POWER.ammo.times : 1);
  if (!good || twice) for (const [k, n] of Object.entries(r.cost)) take(player, k, n);
  give(player, r.item, r.n * times);
  gain(player, r.skill, r.xp);
  player.playSound("smithing_table.use");
  return twice ? `§aMade ${made({ item: r.item, n: r.n * 2 })}, twice as much` : `§aMade ${made({ item: r.item, n: r.n * times })}${good ? " and kept the materials" : ""}`;
}

export const benchComponent = {
  onPlayerInteract({ block, player }) { if (player) openBench(player, block).catch(e => console.error("bench: " + e)); },
};
