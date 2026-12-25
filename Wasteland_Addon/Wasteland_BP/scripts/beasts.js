import { ItemStack, system, world } from "@minecraft/server";
import { BEASTS, WILD } from "./config.js";
import { safe } from "./havens.js";
import { all, fair } from "./roster.js";
import { night } from "./undead.js";

// Zombie dogs come running in packs, zombie birds circle and dive. Everything else they do is in their entity files.
const attempt = (f, fallback) => { try { return f(); } catch { return fallback; } };
const roll = (a, b) => a + Math.floor(Math.random() * (b - a + 1));
const near = (p, r) => all("wl_beast").filter(e => e.dimension.id === p.dimension.id && Math.hypot(e.location.x - p.location.x, e.location.z - p.location.z) < r).length;

/** A pack of dogs on the ground, or a few birds up in the air, away from somebody. Returns how many came. */
export function pack(p, kind, n = roll(...BEASTS["wl:" + kind].pack)) {
  const a = Math.random() * Math.PI * 2, me = p.location, dim = p.dimension;
  let came = 0;
  for (let i = 0; i < n; i++) attempt(() => {
    for (let r = WILD.distance; r >= 10; r -= 4) {                       // closer if hills put it out of reach
      const x = Math.floor(me.x + Math.cos(a) * r + Math.random() * 6 - 3), z = Math.floor(me.z + Math.sin(a) * r + Math.random() * 6 - 3), top = attempt(() => dim.getTopmostBlock({ x, z }));
      if (!top) continue;
      const y = kind === "bird" ? Math.max(top.location.y, me.y) + WILD.high - r / 6 : top.location.y + 1;
      if (Math.hypot(x - me.x, y - me.y, z - me.z) > 42 || kind === "dog" && top.isLiquid || safe(dim, { x, y, z })) continue;
      dim.spawnEntity("wl:" + kind, { x: x + 0.5, y, z: z + 0.5 });
      came++;
      return;
    }
  });
  if (came) attempt(() => p.playSound(kind === "dog" ? "mob.wolf.mad.growl" : "mob.phantom.idle", { volume: 1, pitch: 0.6 }));
  return came;
}

let wait = WILD.every;
function wild() {
  if (--wait > 0) return;
  wait = WILD.every;
  if (world.getDifficulty() === "Peaceful" || !world.gameRules.doMobSpawning) return;
  for (const p of world.getDimension("overworld").getPlayers()) attempt(() => maybe(p));
}
export function maybe(p) {
  if (!fair(p) || safe(p.dimension, p.location) || Math.random() * 100 >= (night() ? WILD.night : WILD.day) || near(p, WILD.near) >= WILD.most) return 0;
  return pack(p, Math.random() < 0.6 ? "dog" : "bird");
}
/** Now and then dogs run with a horde. */
export const withHorde = p => Math.random() * 100 < WILD.horde && near(p, WILD.near) < WILD.most ? pack(p, "dog") : 0;

export function startBeasts() {
  system.runInterval(() => attempt(wild), 20);
  world.afterEvents.entityDie.subscribe(({ deadEntity: e }) => attempt(() => {
    const at = e.location, dim = e.dimension;
    if (world.gameRules.doMobLoot) for (const l of BEASTS[e.typeId].loot) if (Math.random() < l.chance) dim.spawnItem(new ItemStack(l.item, roll(l.min, l.max)), at);
  }), { entityTypes: Object.keys(BEASTS) });
}
