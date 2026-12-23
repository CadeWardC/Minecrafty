import { ItemStack, world } from "@minecraft/server";
import { DROPS } from "./config.js";

/** Extra drops: fat from animals, scrap from zombies. The game's own drops are untouched. */
export function startDrops() {
  world.afterEvents.entityDie.subscribe(({ deadEntity: e, damageSource }) => {
    const d = DROPS[e.typeId];
    if (!d || !world.gameRules.doMobLoot || e.getComponent("minecraft:is_baby")) return;
    if (d.byPlayer && damageSource.damagingEntity?.typeId !== "minecraft:player") return;
    if (Math.random() >= d.chance) return;
    e.dimension.spawnItem(new ItemStack("wl:" + d.item, d.min + Math.floor(Math.random() * (d.max - d.min + 1))), e.location);
  }, { entityTypes: Object.keys(DROPS) });
}
