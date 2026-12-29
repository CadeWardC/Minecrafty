import { ItemStack } from "@minecraft/server";
import { GUNS, IDS } from "./config.js";
import { makeGun, worth } from "./guns.js";

// you can shoot and look through these
const THIN = ["wl:fence", "wl:pole", "wl:gate", "wl:tripwire", "wl:elevator"];

/** The first solid block in a direction and how far away it is. The game's own maxDistance counts blocks crossed, not length, so on a slant it would stop too early. */
export function wall(dim, from, dir, reach) {
  try {
    const hit = dim.getBlockFromRay(from, dir, { maxDistance: Math.ceil(reach * (Math.abs(dir.x) + Math.abs(dir.y) + Math.abs(dir.z))) + 3, includePassableBlocks: false, includeLiquidBlocks: false, excludeTypes: THIN });
    if (!hit) return;
    // where on the face it is, but not that three of the six faces lie on the far side of the block
    const b = hit.block.location, f = { ...hit.faceLocation }, far_ = { East: "x", Up: "y", South: "z" }[hit.face];
    if (far_) f[far_] = 1;
    const far = Math.hypot(b.x + f.x - from.x, b.y + f.y - from.y, b.z + f.z - from.z);
    return far <= reach ? { block: hit.block, far } : undefined;
  } catch { /* not loaded */ }
}
/** Is something solid between two places? */
export function blocked(dim, a, b, gap = 0.5) {
  const d = Math.max(0.01, Math.hypot(b.x - a.x, b.y - a.y, b.z - a.z));
  return d > gap && !!wall(dim, a, { x: (b.x - a.x) / d, y: (b.y - a.y) / d, z: (b.z - a.z) / d }, d - gap);
}

export const inventory = p => p.getComponent("minecraft:inventory")?.container;

/** How many of an ingredient the player carries. */
export function count(player, key) {
  const c = inventory(player); let n = 0;
  if (c) for (let i = 0; i < c.size; i++) { const it = c.getItem(i); if (it && IDS[key].includes(it.typeId)) n += it.amount; }
  return n;
}

export function take(player, key, amount) {
  const c = inventory(player), order = Array.from({ length: c.size }, (_, i) => i);
  if (GUNS[IDS[key][0]]) { const w = order.map(i => { const it = c.getItem(i); return it && IDS[key].includes(it.typeId) ? worth(it) : 0; }); order.sort((a, b) => w[a] - w[b]); }
  for (const i of order) {
    if (amount <= 0) break;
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
