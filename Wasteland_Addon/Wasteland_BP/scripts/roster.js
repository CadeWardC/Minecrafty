import { GameMode, system, world } from "@minecraft/server";
import { safe } from "./havens.js";

// Who is out there. Searching the whole world is slow on a busy server, so every list is kept for half a second and shared.
const SHORT = new Set(["bullet", "slug", "spit", "rock", "pool", "rope", "bolt", "grenade", "pipe_bomb", "molotov", "missile", "tracer", "gun_bit"].map(k => "wl:" + k));
const KEEP = 10, lists = new Map();

function list(family) {
  const now = system.currentTick;
  let l = lists.get(family);
  if (!l || now - l.at >= KEEP) {
    const dims = new Map(world.getAllPlayers().map(p => [p.dimension.id, p.dimension])).values(), who = [...dims].flatMap(d => d.getEntities({ families: [family] }));
    // everyone gets one tick out of ten, by the last digit of its id
    const turns = Array.from({ length: 10 }, () => []);
    for (const e of who) turns[+e.id.slice(-1)].push(e);
    lists.set(family, l = { at: now, who, turns });
  }
  return l;
}
/** Everything of one family in the dimensions that have players. */
export const all = family => list(family).who.filter(e => e.isValid);
/** The tenth of them whose turn it is. Call it every tick, and each one comes up twice a second, but not all on the same tick. */
export const due = family => list(family).turns[system.currentTick % 10].filter(e => e.isValid);

export const fair = p => { const m = p.getGameMode(); return m !== GameMode.Creative && m !== GameMode.Spectator; };
let seen = -1, people = [];
/** Players zombies may attack, nearest first. Every zombie asks, so they are looked up only once a tick. */
export function playersNear(dim, at, r) {
  if (seen !== system.currentTick) { seen = system.currentTick; people = world.getAllPlayers().filter(p => fair(p) && !safe(p.dimension, p.location)).map(p => ({ p, dim: p.dimension.id, at: p.location })); }
  return people.filter(q => q.dim === dim.id && q.p.isValid).map(q => ({ p: q.p, d: Math.hypot(q.at.x - at.x, q.at.y - at.y, q.at.z - at.z) })).filter(q => q.d <= r).sort((a, b) => a.d - b.d).map(q => q.p);
}

export function startRoster() {
  // a new car, turret or zombie counts at once. Not everything that flies: with guns and spitters about, the lists would never last
  world.afterEvents.entitySpawn.subscribe(({ entity }) => { try { const id = entity.typeId; if (id.startsWith("wl:") && !SHORT.has(id)) lists.clear(); } catch { /* already gone */ } });
}
