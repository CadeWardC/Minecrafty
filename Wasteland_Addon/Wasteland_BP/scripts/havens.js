import { BlockTypes, GameMode, system, world } from "@minecraft/server";
import { RAIDERS, SAFE } from "./config.js";
import { wired } from "./defense.js";

// Safe zones. Where they are and who works there is kept with the world, so their people come back even if something removes them.
const attempt = (f, fallback) => { try { return f(); } catch { return fallback; } };
const posts = new Map(), inside = new Set();
const HOME = "minecraft:overworld", key = l => `wl:p${l.x},${l.y},${l.z}`;
export const zones = () => [...posts.values()].filter(q => q.kind === "haven");
const add = (kind, l) => posts.set(key(l), { kind, x: l.x, y: l.y, z: l.z });

/** Is this place inside a safe zone (or closer than `more` blocks to one)? */
export const safe = (dim, l, more = 0) => dim.id === HOME && zones().some(q => Math.hypot(q.x + 0.5 - l.x, q.z + 0.5 - l.z) < SAFE.radius + more && Math.abs(q.y - l.y) < SAFE.height + more);

const typeOf = kind => kind === "guard" ? "wl:guard" : "wl:trader_" + kind;
const person = (dim, q) => dim.spawnEntity(typeOf(q.kind), { x: q.x + 0.5, y: q.y, z: q.z + 0.5 });

/** Called for every marker of a new safe zone, when somebody comes near for the first time. */
export function settle(kind, dim, l) {
  if (dim.id !== HOME) return;
  world.setDynamicProperty(key(l), kind);
  add(kind, l);
  if (kind !== "haven") { person(dim, posts.get(key(l))); return; }
  const [p] = dim.getPlayers({ location: l, closest: 1 });
  world.sendMessage(`§a${p?.name ?? "Somebody"} found a safe zone§7 at x ${l.x}, z ${l.z}. Traders there take Scrap Metal.`);
}

/** Monsters that walk in are shot by the guards. Nothing drops, so nobody can farm them. */
export function expel(e) {
  if (e.typeId === "wl:hunter" || !safe(e.dimension, e.location)) return false;
  const at = e.location, dim = e.dimension;
  dim.playSound("wl.rifle", at, { volume: 0.7 });
  attempt(() => dim.spawnParticle("minecraft:critical_hit_emitter", { x: at.x, y: at.y + 1, z: at.z }));
  e.remove();
  return true;
}

const PLACES = /(^wl:turret$)|door|bed$|bucket$|boat|minecart|sign$|flint_and_steel|fire_charge|_spawn_egg|painting|item_frame|seeds$|^wl:(bike|buggy|muscle|truck|van|armored|miner|heli|chopper|plane|cargo)$/;
const builds = id => PLACES.test(id) || !!attempt(() => BlockTypes.get(id));
const OPENS = /^wl:\w*bench$|barrel|chest|crafting_table|furnace|door|gate|button|lever/;
const boss = p => p.getGameMode() === GameMode.Creative;
const no = p => system.run(() => attempt(() => p.onScreenDisplay.setActionBar("§eNothing can be built or broken in a safe zone")));

export function startHavens() {
  world.afterEvents.worldLoad.subscribe(() => {
    for (const id of world.getDynamicPropertyIds()) if (/^wl:p-?\d/.test(id)) { const [x, y, z] = id.slice(4).split(",").map(Number); add(world.getDynamicProperty(id), { x, y, z }); }
  });
  // hello and goodbye
  system.runInterval(() => {
    for (const p of world.getAllPlayers()) attempt(() => {
      const now = safe(p.dimension, p.location);
      if (now === inside.has(p.id)) return;
      if (now) { inside.add(p.id); p.onScreenDisplay.setTitle("§aSafe Zone", { subtitle: "§7No monsters and no fighting in here", fadeInDuration: 10, stayDuration: 50, fadeOutDuration: 15 }); }
      else { inside.delete(p.id); p.onScreenDisplay.setTitle("§r", { subtitle: "§eYou left the safe zone", fadeInDuration: 5, stayDuration: 30, fadeOutDuration: 10 }); }
    });
  }, 20);
  world.afterEvents.playerLeave.subscribe(({ playerId }) => inside.delete(playerId));
  // somebody missing at their post?
  system.runInterval(() => {
    if (!posts.size) return;
    const dim = world.getDimension("overworld"), near = dim.getPlayers();
    for (const q of posts.values()) if (q.kind !== "haven" && near.some(p => Math.hypot(p.location.x - q.x, p.location.z - q.z) < 32)) attempt(() => {
      if (dim.getBlock(q) && !dim.getEntities({ type: typeOf(q.kind), location: { x: q.x + 0.5, y: q.y, z: q.z + 0.5 }, maxDistance: 3 }).length) person(dim, q);
    });
  }, 100);
  world.beforeEvents.entityHurt.subscribe(e => {
    const by = e.damageSource.damagingEntity?.typeId;
    if (e.hurtEntity.typeId.startsWith("wl:trader_") || e.hurtEntity.typeId === "wl:guard" || (RAIDERS[e.hurtEntity.typeId] && (RAIDERS[by] || by === "wl:hunter"))) { e.cancel = true; return; }
    const friend = /^(minecraft:player|wl:survivor)$/; if ((by === "wl:survivor" && friend.test(e.hurtEntity.typeId)) || (e.hurtEntity.typeId === "wl:survivor" && friend.test(by))) { e.cancel = true; return; }
    if (e.hurtEntity.typeId === "minecraft:player" && e.damageSource.damagingEntity && safe(e.hurtEntity.dimension, e.hurtEntity.location)) e.cancel = true;
  });
  world.beforeEvents.playerBreakBlock.subscribe(e => { if (!safe(e.block.dimension, e.block.location) || boss(e.player)) return; e.cancel = true; no(e.player); });
  world.beforeEvents.playerInteractWithBlock.subscribe(e => {
    if (!e.itemStack || !builds(e.itemStack.typeId) || !safe(e.block.dimension, e.block.location) || boss(e.player) || (OPENS.test(e.block.typeId) && !e.player.isSneaking)) return;
    e.cancel = true;
    if (e.isFirstEvent) no(e.player);
  });
  world.beforeEvents.explosion.subscribe(e => { const all = e.getImpactedBlocks(), left = all.filter(b => !wired(b) && !(zones().length && safe(e.dimension, b.location))); if (left.length < all.length) e.setImpactedBlocks(left); });
}
