import { CommandPermissionLevel, CustomCommandStatus, system, world } from "@minecraft/server";
import { startBenches } from "./bench.js";
import { panelComponent, startWalls } from "./gunwall.js";
import { startBelts } from "./belts.js";
import { startSorters } from "./sort.js";
import { startBosses } from "./boss.js";
import { startPlaces } from "./places.js";
import { startGadgets } from "./gadgets.js";
import { BENCHES, FOUND, GUNS, IDS, KIT_AIR, KIT_GADGETS, KIT_CARS, KIT_NUKE, KIT_OIL, KIT_POWER, KIT_UP, PARTS, SCOPES } from "./config.js";
import { carComponent, startCars } from "./cars.js";
import { startFlying } from "./fly.js";
import { startDrops } from "./drops.js";
import { barricadeComponent, startDefense, trapComponent, turretComponent } from "./defense.js";
import { startGear } from "./gear.js";
import { startGuns } from "./guns.js";
import { nextSlow, startSlow } from "./slow.js";
import { safe, startHavens } from "./havens.js";
import { callDrop, callHunter, startRaids, whereDrop } from "./raid.js";
import { machineComponent, startPower } from "./power.js";
import { startTrade } from "./trade.js";
import { startSurvivors } from "./survivors.js";
import { startRoster } from "./roster.js";
import { setAll, showSkills, startSkills } from "./skills.js";
import { SUPPLY, SKILL_RULES } from "./config.js";
import { pack, startBeasts } from "./beasts.js";
import { bringHorde, startUndead } from "./undead.js";
import { spotComponent, startWorld } from "./world.js";
import { give } from "./util.js";

const KIT = { ...Object.fromEntries(Object.keys(BENCHES).map(k => [k === "gun_bench" ? "gun_wall" : k, 1])), steel: 64, scrap: 64, fat: 16, empty_can: 4, crude_oil: 4, gunpowder: 32 };
const plain = Object.values(GUNS).filter(g => g.scope === "none" && g.muz === "none" && g.rail === "none"), bare = plain.filter(g => !FOUND.includes(g.base)), rare = plain.filter(g => FOUND.includes(g.base));
const KIT_FOUND = Object.fromEntries([...rare.map(g => [g.base, 1]), ...rare.map(g => [g.ammo, 64])]);
const KIT_GUNS = Object.fromEntries([...bare.map(g => [g.base, 1]), ...bare.map(g => [g.ammo, 128]), ...[...Object.keys(SCOPES), ...Object.keys(PARTS)].map(s => [s, 3]), ["grenade", 16]]);

const KIT_DEFENSE = { barricade_wood: 32, barricade_steel: 32, spikes: 16, wire: 16, mine: 16, turret: 4, repair_kit: 8, ammo_pistol: 64, bandage: 8, medkit: 4 };

system.beforeEvents.startup.subscribe(e => {
  e.blockComponentRegistry.registerCustomComponent("wl:barricade", barricadeComponent);
  e.blockComponentRegistry.registerCustomComponent("wl:machine", machineComponent);
  e.blockComponentRegistry.registerCustomComponent("wl:gun_panel", panelComponent);
  e.blockComponentRegistry.registerCustomComponent("wl:trap", trapComponent);
  e.blockComponentRegistry.registerCustomComponent("wl:spot", spotComponent);
  e.itemComponentRegistry.registerCustomComponent("wl:place_turret", turretComponent);
  e.itemComponentRegistry.registerCustomComponent("wl:place_car", carComponent);
  const kit = (name, description, items) => e.customCommandRegistry.registerCommand({ name, description, permissionLevel: CommandPermissionLevel.GameDirectors, cheatsRequired: true }, origin => {
    const p = origin.sourceEntity;
    if (p?.typeId !== "minecraft:player") return { status: CustomCommandStatus.Failure, message: "Only players can use this" };
    system.run(() => { for (const [k, n] of Object.entries(items)) give(p, k, n); });
    return { status: CustomCommandStatus.Success };
  });
  kit("wl:kit", "Testing: every bench and enough material to try everything", KIT);
  kit("wl:kit_guns", "Testing: every gun, scopes, accessories and plenty of ammo", KIT_GUNS);
  kit("wl:kit_found", "Testing: the guns nobody can build, and their ammo", KIT_FOUND);
  kit("wl:kit_souls", "Testing: Human Souls, a Soul Altar and Dead Hearts", { soul: 64, altar: 1, dead_heart: 2 });
  kit("wl:kit_defense", "Testing: barricades, traps and turrets", KIT_DEFENSE);
  kit("wl:kit_power", "Testing: generators, cables and everything on them", KIT_POWER);
  kit("wl:kit_nuke", "Testing: titanium, uranium, the reactor and what goes with it", KIT_NUKE);
  kit("wl:kit_gadgets", "Testing: gadgets and what they need", KIT_GADGETS);
  kit("wl:kit_oil", "Testing: bombs, special ammo, armor and medicine", KIT_OIL);
  kit("wl:kit_cars", "Testing: every car, fuel and repairs", KIT_CARS);
  kit("wl:kit_upgrades", "Testing: car upgrades, enough for every car", KIT_UP);
  kit("wl:kit_air", "Testing: every plane and helicopter, fuel and repairs", KIT_AIR);
  const mine = (name, description, open, act) => e.customCommandRegistry.registerCommand({ name, description, permissionLevel: open ? CommandPermissionLevel.Any : CommandPermissionLevel.GameDirectors, cheatsRequired: !open }, origin => {
    const p = origin.sourceEntity;
    if (p?.typeId !== "minecraft:player") return { status: CustomCommandStatus.Failure, message: "Only players can use this" };
    system.run(() => act(p));
    return { status: CustomCommandStatus.Success };
  });
  mine("wl:skills", "Shows your skills", true, p => showSkills(p).catch(x => console.error("skills: " + x)));
  mine("wl:slow_aim", "Your view turns slower while you aim. Again for even slower, once more to turn it off", true, nextSlow);
  mine("wl:drop", "Shows where the supply drop is", true, p => p.sendMessage(whereDrop(p)));
  mine("wl:airdrop", "Testing: calls an air drop close to you", false, p => testCall(p, () => callDrop(p, 12, 20, true, "crate"), "There already is a supply drop, or a safe zone is in the way"));
  for (const k of ["heli", "cargo", "gunship"]) mine(`wl:crash_${k}`, `Testing: a ${SUPPLY[k].the} close to you`, false, p => testCall(p, () => callDrop(p, 12, 20, true, k), "There already is a supply drop, or a safe zone is in the way"));
  mine("wl:hunter", "Testing: sends the hunter helicopter after you", false, p => testCall(p, () => callHunter(p, true), "It is already out there"));
  mine("wl:dogs", "Testing: a pack of zombie dogs comes for you", false, p => pack(p, "dog"));
  mine("wl:birds", "Testing: zombie birds come for you", false, p => pack(p, "bird"));
  mine("wl:kit_skills", "Testing: every skill at the highest level. Dying resets them", false, p => setAll(p, SKILL_RULES.max));
  e.customCommandRegistry.registerCommand({ name: "wl:horde", description: "Testing: sends a horde at you", permissionLevel: CommandPermissionLevel.GameDirectors, cheatsRequired: true }, origin => {
    const p = origin.sourceEntity;
    if (p?.typeId !== "minecraft:player") return { status: CustomCommandStatus.Failure, message: "Only players can use this" };
    system.run(() => bringHorde(p));
    return { status: CustomCommandStatus.Success };
  });
});

world.afterEvents.playerSpawn.subscribe(({ player, initialSpawn }) => {
  if (!initialSpawn || player.getDynamicProperty("wl:joined")) return;
  player.setDynamicProperty("wl:joined", true);
  player.sendMessage(`§6§lWasteland§r§7: make §fsteel§7 by smelting iron mixed with coal, or bundles of scrap. Then craft a §e${BENCHES.workbench.name}§7 from scrap: every other bench is made there. Your recipe book has the recipes.`);
  player.sendMessage("§7You get better at what you do. See your skills any time with §e/wl:skills§7. Dying costs you levels.");
});

/** The test commands say why nothing comes. */
function testCall(p, call, else_) {
  const why = p.dimension.id !== "minecraft:overworld" ? "Only in the Overworld" : world.getDifficulty() === "Peaceful" ? "Not on Peaceful" : safe(p.dimension, p.location) ? "Not in a safe zone" : call() ? "" : else_;
  if (why) p.sendMessage("§c" + why);
}

startRoster();
startDrops();
startGuns(); startSlow();
startGear();
startUndead();
startBeasts();
startDefense();
startPower(); startBelts(); startSorters(); startWalls();
startCars();
startFlying();
startSkills();
startWorld();
startHavens();
startTrade(); startSurvivors();
startRaids();
startPlaces(); startBosses();
startGadgets();
startBenches();
