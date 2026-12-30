// The wasteland: containers fill once, when somebody comes near, zombies and cars wait in the ruins, bandages heal
import { BlockPermutation, BlockVolume, ItemStack, system, world } from "@minecraft/server";
import { CAR_RULES, FOES, GUNS, MEDS, SKILL_RULES, WORLD } from "./config.js";
import { makeGun } from "./guns.js";
import { gain, heal } from "./skills.js";
import { wreck } from "./cars.js";
import { settle } from "./havens.js";
import { holdOut } from "./survivors.js";
import { contaminate } from "./nuclear.js";
import { claim, learnSpots } from "./places.js";
import { oldRig } from "./power.js";
import { MADE, randomKind, room } from "./undead.js";

const attempt = f => { try { return f(); } catch { /* the place unloaded or the thing is gone */ } };
const roll = (a, b) => a + Math.floor(Math.random() * (b - a + 1));
const NEAR = 38;                                  // monsters further away than 44 blocks can be removed by the game at once

const key = l => `${l.x},${l.y},${l.z}`;
const OLD = ["wl:c", "wl:o"];                     // up to 0.11 a barrel that had been filled was written down in the world
/** What belongs in a barrel: "kitchen", "police" and so on, or nothing for a barrel that players put down. */
/** The number of a kind is in two parts, a block state holds 16 at most. */
export const cacheKind = f => WORLD.kinds[f.permutation.getState("wl:kind") + 16 * (f.permutation.getState("wl:more") ?? 0)];
const kindOf = b => { const f = b?.typeId === "minecraft:barrel" ? attempt(() => b.below()) : undefined; return f?.typeId === "wl:cache" ? cacheKind(f) : undefined; };
const looted = l => OLD.some(o => world.getDynamicProperty(o + key(l)) !== undefined);
/** With a plain floor under it a barrel is like any other: nothing fills it again. */
const plain = (b, kind) => { if (kind === "oil") attempt(() => oldRig(b)); for (const o of OLD) world.setDynamicProperty(o + key(b.location)); b.below().setType("minecraft:smooth_stone"); };

/** Rolls the contents of a container. */
export function contents(kind) {
  const list = WORLD.loot[kind], total = list.reduce((n, x) => n + x[1], 0), out = [];
  for (let i = roll(...WORLD.rolls[kind]); i > 0; i--) {
    let n = Math.random() * total;
    const [id, , lo, hi] = list.find(x => (n -= x[1]) < 0) ?? list[0];
    for (let left = roll(lo, hi); left > 0;) { const it = GUNS[id] ? makeGun(id) : new ItemStack(id); it.amount = Math.min(left, it.maxAmount); left -= it.amount; out.push(it); }
  }
  return out;
}
export function fill(block, kind) {
  const c = block.getComponent("minecraft:inventory")?.container;
  if (!c) return;
  for (const it of contents(kind)) {
    const free = []; for (let i = 0; i < c.size; i++) if (!c.getItem(i)) free.push(i);
    if (free.length) c.setItem(free[roll(0, free.length - 1)], it);
  }
  plain(block, kind);
}

/** Loot goes in while somebody walks up. Done only when they tap it, the screen could open before anything was in there. */
const fresh = new Set();                         // filled, but nobody has looked inside yet: that pays experience
function stock() {
  for (const p of world.getAllPlayers()) attempt(() => {
    const a = p.location, dim = p.dimension, r = 8;
    if (p.getGameMode() === "Spectator") return;
    const at = (x, y, z) => ({ x: Math.floor(a.x) + x, y: Math.max(-64, Math.min(319, Math.floor(a.y) + y)), z: Math.floor(a.z) + z });
    for (const l of dim.getBlocks(new BlockVolume(at(-r, -5, -r), at(r, 7, r)), { includeTypes: ["minecraft:barrel"] }, true).getBlockLocationIterator()) attempt(() => {
      const b = dim.getBlock(l), kind = kindOf(b);
      if (!kind) return;
      if (looted(l)) plain(b, kind); else { fill(b, kind); fresh.add(key(l)); }
    });
  });
}
const paid = (p, l) => { if (fresh.delete(key(l))) gain(p, "scavenging", SKILL_RULES.xp.loot); };

const spotName = b => WORLD.spots[b.permutation.getState("wl:kind") + 16 * (b.permutation.getState("wl:more") ?? 0)];
learnSpots(spotName);
export const spotComponent = {
  onTick({ block }) {
    if (block.typeId !== "wl:spot") return;                                                // turned into something else earlier in this same tick, like the door of a tower
    const dim = block.dimension, at = block.bottomCenter(), own = spotName(block);
    if (FOES.holders.includes(own)) { if (dim.getPlayers({ location: at, maxDistance: 60, closest: 1 }).length) claim(own, block); return; }
    if (FOES.posts.includes(own)) return;                                                  // the place it belongs to collects it
    if (!dim.getPlayers({ location: at, maxDistance: NEAR, closest: 1 }).length) return;
    let what = WORLD.spots[block.permutation.getState("wl:kind") + 16 * (block.permutation.getState("wl:more") ?? 0)], rare = false;
    if (WORLD.lucky[what]) { const [find, chance, other] = WORLD.lucky[what]; rare = Math.random() * 100 < chance; what = rare ? find : other; }      // a rare find, or what stands there otherwise
    if (what === "zombie" && block.permutation.getState("wl:kind") + 16 * (block.permutation.getState("wl:more") ?? 0)) block.setPermutation(BlockPermutation.resolve("wl:spot", { "wl:kind": 0, "wl:more": 0 }));      // decided once, also when it has to wait
    if ((what === "zombie" || what === "sleeper") && (world.getDifficulty() === "Peaceful" || room(dim) <= 0)) return;       // it waits until there is room
    block.setPermutation(BlockPermutation.resolve("minecraft:air"));
    if (!what) return;
    if (WORLD.back[what]) {                                                                // its back is to the wall it belongs to
      const face = [["south", "north"], ["north", "south"], ["east", "west"], ["west", "east"]].find(([d]) => block[d]()?.typeId === "minecraft:" + WORLD.back[what])?.[1] ?? "north";
      block.setPermutation(BlockPermutation.resolve("wl:" + what, { "minecraft:cardinal_direction": face }));
      return;
    }
    if (WORLD.posts.includes(what)) { settle(what, dim, block.location); return; }
    if (what === "survivor") { holdOut(dim, at); return; }
    if (what === "rad") { contaminate(dim, block.location); return; }
    if (what === "sleeper") { dim.spawnEntity("wl:sleeper", at).triggerEvent("wl:stay"); return; }
    if (what === "zombie") { const e = dim.spawnEntity(randomKind(), at); e.addTag(MADE); e.triggerEvent("wl:stay"); return; }
    const car = dim.spawnEntity("wl:" + what, at);
    if (rare && CAR_RULES.needs[car.typeId]) { wreck(car); return; }
    car.setDynamicProperty("wl:hp", roll(...WORLD.hp)); car.setDynamicProperty("wl:fuel", roll(...WORLD.fuel));
  },
};

export function startWorld() {
  system.runInterval(stock, 10);
  world.beforeEvents.playerInteractWithBlock.subscribe(({ block, player, isFirstEvent, itemStack }) => {
    if (block.typeId !== "minecraft:barrel" || isFirstEvent === false || (player.isSneaking && itemStack)) return;
    const l = block.location, kind = kindOf(block);
    if (!kind || looted(l)) { if (fresh.has(key(l))) system.run(() => attempt(() => paid(player, l))); return; }
    system.run(() => attempt(() => { if (!kindOf(block)) return; fill(block, kind); fresh.add(key(l)); paid(player, l); }));
  });
  world.beforeEvents.playerBreakBlock.subscribe(({ block, player }) => {
    const kind = kindOf(block);
    if (!kind) { const l = block.location, dim = block.dimension; if (fresh.has(key(l))) system.run(() => attempt(() => { if (dim.getBlock(l)?.typeId !== "minecraft:barrel") paid(player, l); })); return; }
    const { dimension: dim, location: l } = block, at = block.center(), full = !looted(l);
    system.run(() => attempt(() => {
      if (dim.getBlock(l)?.typeId === "minecraft:barrel") return;
      if (full) { for (const it of contents(kind)) dim.spawnItem(it, at); fresh.add(key(l)); }
      paid(player, l);
      for (const o of OLD) world.setDynamicProperty(o + key(l)); dim.getBlock(l).below().setType("minecraft:smooth_stone");
    }));
  });
  world.afterEvents.itemCompleteUse.subscribe(({ source, itemStack }) => {
    const effects = MEDS[itemStack.typeId];
    if (!effects) return;
    const more = effects.some(([id]) => id === "regeneration") ? heal(source, itemStack.typeId, effects) : 0;      // painkillers and the like heal nothing
    for (const [id, strength, time] of effects) source.addEffect("minecraft:" + id, time + (id === "regeneration" ? more : 0), { amplifier: strength, showParticles: false });
  });
}
