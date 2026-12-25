// The wasteland: containers fill when somebody opens them and again an hour later, zombies and cars wait in the ruins, bandages heal
import { BlockPermutation, BlockVolume, ItemStack, system, world } from "@minecraft/server";
import { CAR_RULES, GUNS, MEDS, SKILL_RULES, WORLD } from "./config.js";
import { makeGun } from "./guns.js";
import { gain, heal } from "./skills.js";
import { wreck } from "./cars.js";
import { settle } from "./havens.js";
import { contaminate } from "./nuclear.js";
import { MADE, randomKind, room } from "./undead.js";

const attempt = f => { try { return f(); } catch { /* the place unloaded or the thing is gone */ } };
const roll = (a, b) => a + Math.floor(Math.random() * (b - a + 1));
const NEAR = 38;                                  // monsters further away than 44 blocks can be removed by the game at once
let clock = 0;                                    // ticks this world has been played, kept over restarts

const key = l => `wl:c${l.x},${l.y},${l.z}`;
/** What belongs in a barrel: "kitchen", "police" and so on, or nothing for a barrel that players put down. */
/** The number of a kind is in two parts, a block state holds 16 at most. */
export const cacheKind = f => WORLD.kinds[f.permutation.getState("wl:kind") + 16 * (f.permutation.getState("wl:more") ?? 0)];
const kindOf = b => { const f = b?.typeId === "minecraft:barrel" ? attempt(() => b.below()) : undefined; return f?.typeId === "wl:cache" ? cacheKind(f) : undefined; };
const due = (b, k) => { const t = world.getDynamicProperty(key(b.location)); return t === undefined || clock - t >= WORLD.restock[k === "oil" ? "oil" : "normal"]; };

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
  world.setDynamicProperty(key(block.location), clock);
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
      if (kind && due(b, kind)) { fill(b, kind); fresh.add(key(l)); }
    });
  });
}
const paid = (p, l) => { if (fresh.delete(key(l))) gain(p, "scavenging", SKILL_RULES.xp.loot); };

export const spotComponent = {
  onTick({ block }) {
    const dim = block.dimension, at = block.bottomCenter();
    if (!dim.getPlayers({ location: at, maxDistance: NEAR, closest: 1 }).length) return;
    let what = WORLD.spots[block.permutation.getState("wl:kind") + 16 * (block.permutation.getState("wl:more") ?? 0)], rare = false;
    if (WORLD.lucky[what]) { const [find, chance, other] = WORLD.lucky[what]; rare = Math.random() * 100 < chance; what = rare ? find : other; }      // a rare find, or what stands there otherwise
    if ((what === "zombie" || what === "sleeper") && (world.getDifficulty() === "Peaceful" || room(dim) <= 0)) return;       // it waits until there is room
    block.setPermutation(BlockPermutation.resolve("minecraft:air"));
    if (!what) return;
    if (WORLD.back[what]) {                                                                // its back is to the wall it belongs to
      const face = [["south", "north"], ["north", "south"], ["east", "west"], ["west", "east"]].find(([d]) => block[d]()?.typeId === "minecraft:" + WORLD.back[what])?.[1] ?? "north";
      block.setPermutation(BlockPermutation.resolve("wl:" + what, { "minecraft:cardinal_direction": face }));
      return;
    }
    if (WORLD.posts.includes(what)) { settle(what, dim, block.location); return; }
    if (what === "rad") { contaminate(dim, block.location); return; }
    if (what === "sleeper") { dim.spawnEntity("wl:sleeper", at).triggerEvent("wl:stay"); return; }
    if (what === "zombie") { const e = dim.spawnEntity(randomKind(), at); e.addTag(MADE); e.triggerEvent("wl:stay"); return; }
    const car = dim.spawnEntity("wl:" + what, at);
    if (rare && CAR_RULES.needs[car.typeId]) { wreck(car); return; }
    car.setDynamicProperty("wl:hp", roll(...WORLD.hp)); car.setDynamicProperty("wl:fuel", roll(...WORLD.fuel));
  },
};

/** Forgets barrels that are due again anyway, so the save file doesn't grow for ever. */
export function* tidy() {
  const old = Math.max(...Object.values(WORLD.restock));
  for (const id of world.getDynamicPropertyIds()) {
    if (/^wl:c-?\d/.test(id) && clock - world.getDynamicProperty(id) >= old) world.setDynamicProperty(id);
    yield;
  }
}

export function startWorld() {
  system.runInterval(() => system.runJob(tidy()), 12000);
  world.afterEvents.worldLoad.subscribe(() => { clock += world.getDynamicProperty("wl:clock") ?? 0; });
  system.runInterval(stock, 10);
  system.runInterval(() => { clock += 100; world.setDynamicProperty("wl:clock", clock); }, 100);
  world.beforeEvents.playerInteractWithBlock.subscribe(({ block, player, isFirstEvent, itemStack }) => {
    const kind = kindOf(block);
    if (!kind || isFirstEvent === false || (player.isSneaking && itemStack)) return;
    const l = block.location;
    if (!due(block, kind)) { if (fresh.has(key(l))) system.run(() => attempt(() => paid(player, l))); return; }
    system.run(() => attempt(() => { if (!due(block, kind)) return; fill(block, kind); fresh.add(key(l)); paid(player, l); }));
  });
  world.beforeEvents.playerBreakBlock.subscribe(({ block, player }) => {
    const kind = kindOf(block);
    if (!kind) return;
    const { dimension: dim, location: l } = block, at = block.center(), full = due(block, kind);
    system.run(() => attempt(() => {
      if (dim.getBlock(l)?.typeId === "minecraft:barrel") return;
      if (full) { for (const it of contents(kind)) dim.spawnItem(it, at); fresh.add(key(l)); }
      paid(player, l);
      world.setDynamicProperty(key(l)); dim.getBlock(l).below().setType("minecraft:smooth_stone");
    }));
  });
  world.afterEvents.itemCompleteUse.subscribe(({ source, itemStack }) => {
    const effects = MEDS[itemStack.typeId];
    if (!effects) return;
    const more = effects.some(([id]) => id === "regeneration") ? heal(source, itemStack.typeId, effects) : 0;      // painkillers and the like heal nothing
    for (const [id, strength, time] of effects) source.addEffect("minecraft:" + id, time + (id === "regeneration" ? more : 0), { amplifier: strength, showParticles: false });
  });
}
export const skipTime = n => { clock += n; };    // for the tests
