import { ItemStack } from "@minecraft/server";
import { GUNS, IDS } from "./config.js";
import { makeGun } from "./guns.js";

export const inventory = p => p.getComponent("minecraft:inventory")?.container;

/** How many of an ingredient the player carries. */
export function count(player, key) {
  const c = inventory(player); let n = 0;
  if (c) for (let i = 0; i < c.size; i++) { const it = c.getItem(i); if (it && IDS[key].includes(it.typeId)) n += it.amount; }
  return n;
}

export function take(player, key, amount) {
  const c = inventory(player);
  for (let i = 0; i < c.size && amount > 0; i++) {
    const it = c.getItem(i);
    if (!it || !IDS[key].includes(it.typeId)) continue;
    const used = Math.min(amount, it.amount);
    amount -= used;
    if (used === it.amount) c.setItem(i); else { it.amount -= used; c.setItem(i, it); }
  }
}

/** Gives items and drops whatever does not fit at the player's feet. */
export function give(player, key, amount) {
  while (amount > 0) {
    const id = IDS[key][0], it = GUNS[id] ? makeGun(id) : new ItemStack(id);
    it.amount = Math.min(amount, it.maxAmount);
    amount -= it.amount;
    const rest = inventory(player).addItem(it);
    if (rest) player.dimension.spawnItem(rest, player.location);
  }
}
