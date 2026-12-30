import { BlockPermutation, BlockVolume, system, world } from "@minecraft/server";
import { FOES } from "./config.js";
import { all, fair, playersNear } from "./roster.js";
import { gain } from "./skills.js";
import { hurt } from "./guns.js";
import { hunt, MADE, passable } from "./undead.js";
import { spawnBoss } from "./boss.js";
import { blocked } from "./util.js";
import { contents } from "./world.js";

// Bandit camps and zombie towers. One helper block in the middle of each knows it is there: it collects the posts around it and hands over to this.
const { CAMP: C, TOWER: T, GUNPOST: G, BANDITS, KIND, S, BOSSES } = FOES, ONTOP = Object.keys(BOSSES).slice(0, 4);
const attempt = (f, fallback) => { try { return f(); } catch { return fallback; } };
const roll = (a, b) => a + Math.floor(Math.random() * (b - a + 1)), pick = a => a[roll(0, a.length - 1)];
const dist = (a, b) => Math.hypot(a.x - b.x, a.y - b.y, a.z - b.z), flat = (a, b) => Math.hypot(a.x - b.x, a.z - b.z), mid = q => ({ x: q[1] + 0.5, y: q[2], z: q[3] + 0.5 });
const ow = () => world.getDimension("overworld"), KEY = "wl:place:";
const places = new Map();         // "x,y,z" -> { k, at, posts: [[what, x, y, z, floor]], ... }
export const place = at => [...places.values()].find(q => flat(q.at, at) < 40);
const keep = q => world.setDynamicProperty(KEY + q.id, JSON.stringify({ ...q, id: undefined, told: undefined, lost: undefined, calls: undefined }));

/** The helper block woke up: takes every post around it out of the world and remembers them. False if part of the place isn't loaded yet. */
export function claim(what, block) {
  const at = block.location, dim = block.dimension, camp = what === "bandit_camp", r = camp ? 30 : 20, posts = [], y0 = at.y - 5, y1 = at.y + (camp ? 14 : 50);
  for (const x of [-r, 0, r]) for (const z of [-r, 0, r]) if (!attempt(() => dim.getBlock({ x: at.x + x, y: at.y, z: at.z + z }))) return false;
  for (let y = y0; y <= y1; y += 8) for (const l of dim.getBlocks(new BlockVolume({ x: at.x - r, y, z: at.z - r }, { x: at.x + r, y: Math.min(y1, y + 7), z: at.z + r }), { includeTypes: ["wl:spot"] }, true).getBlockLocationIterator()) {
    const k = spotKind(dim.getBlock(l));
    if (FOES.posts.includes(k)) posts.push(camp ? [k, l.x, l.y, l.z] : [k, l.x, l.y, l.z, Math.floor((l.y - at.y + 3) / S)]);
  }
  for (const [k, x, y, z] of posts) dim.getBlock({ x, y, z }).setPermutation(BlockPermutation.resolve(k === "tower_door" ? "minecraft:reinforced_deepslate" : "minecraft:air"));
  block.setPermutation(BlockPermutation.resolve("minecraft:air"));
  const q = { id: `${at.x},${at.y},${at.z}`, k: what, at: { x: at.x + 0.5, y: at.y, z: at.z + 0.5 }, posts, stage: 0, ids: [], floors: Array(T.floors).fill(0), stuck: 0 };
  places.set(q.id, q); keep(q);
  return true;
}
let spotKind = () => undefined;
export const learnSpots = f => { spotKind = f; };

const near = (q, r, any) => ow().getPlayers().filter(p => (any || fair(p)) && dist(p.location, q.at) <= r);
const title = (who, text, sub) => { for (const p of who) p.onScreenDisplay.setTitle(text, { subtitle: sub, fadeInDuration: 10, stayDuration: 55, fadeOutDuration: 15 }); };
const say = (who, text) => { for (const p of who) p.sendMessage(text); };
const bar = (who, text) => { for (const p of who) p.onScreenDisplay.setActionBar(text); };
const sound = (at, id, o) => attempt(() => ow().playSound(id, at, o));
function stash(at, kind) {
  attempt(() => {
    const b = ow().getBlock({ x: at[1], y: at[2], z: at[3] });
    b.setType("minecraft:barrel"); b.setPermutation(b.permutation.withState("facing_direction", 1));
    const box = b.getComponent("minecraft:inventory").container;
    contents(kind).forEach((it, i) => box.setItem((i * 7 + 3) % box.size, it));
    ow().spawnParticle("minecraft:totem_particle", { x: at[1] + 0.5, y: at[2] + 1.3, z: at[3] + 0.5 });
  });
}
/** Who is still alive. One that can't be found although somebody stands right there is gone. */
function count(q, close) {
  q.lost ??= {};
  const was = q.ids.length;
  q.ids = q.ids.filter(id => { if (attempt(() => world.getEntity(id)?.isValid)) { q.lost[id] = 0; return true; } return !close || (q.lost[id] = (q.lost[id] ?? 0) + 1) < 20; });
  if (q.ids.length < was) keep(q);
  return q.ids.length;
}

// ---- the camp. Stage 0: quiet. 1: they fight. 2: help came. 3: taken ----
const GROUND = /dirt|gravel|tuff|cobbled_deepslate|dark_oak_planks/;
function man(q, post, k = post[0]) {
  const e = ow().spawnEntity("wl:" + k, mid(post));
  e.addTag("wl.camper"); q.ids.push(e.id);
  if (k !== "gunpost" && !GROUND.test(attempt(() => ow().getBlock({ x: post[1], y: post[2] - 1, z: post[3] }).typeId, "dirt"))) e.triggerEvent("wl:post");
  return e;
}
function camp(q) {
  const here = near(q, C.near);
  if (q.stage === 3) {
    if (Date.now() < q.back || near(q, C.title + 10, true).length || all("wl_turret").some(t => flat(t.location, q.at) < C.reach)) return;
    q.stage = 0; q.done = 0; keep(q);
  }
  if (!here.length || world.getDifficulty() === "Peaceful") return;
  if (q.stage === 0) {
    for (const post of q.posts) if (BANDITS[post[0]] || post[0] === "gunpost") man(q, post);
    q.stage = 1; keep(q);
  }
  q.told ??= new Set();
  for (const p of here) if (dist(p.location, q.at) <= C.title && !q.told.has(p.id)) { q.told.add(p.id); title([p], "§c" + C.name, "§7Everybody in here has a gun, a sword or a turret"); }
  const close = near(q, C.title + 8);
  if (!close.length) return;
  const n = count(q, near(q, 26).length);
  if (q.stage === 1 && n <= C.help) {
    q.stage = 2;
    sound(q.at, "raid.horn", { volume: 8, pitch: 1.1 }); say(here, "§4The horn! More of them are coming.");
    q.posts.filter(x => x[0] === "gunhelp").forEach((x, i) => { man(q, x, "bandit").triggerEvent("wl:alert"); if (i < 3) man(q, x, "swordsman").triggerEvent("wl:alert"); });
    for (const id of q.ids) attempt(() => { const e = world.getEntity(id); if (e.typeId !== "wl:gunpost") e.triggerEvent("wl:alert"); });
    keep(q); return;
  }
  if (q.stage === 2 && n) bar(close, `§7Bandits left: §c${n}`);
  if (q.stage !== 2 || n) return;
  q.stage = 3; q.back = Date.now() + C.back * 1000; q.told.clear(); keep(q);
  for (const x of q.posts) if (x[0] === "stash") stash(x, "bandit");
  for (const p of here) p.playSound("ui.toast.challenge_complete"); title(here, "§6The camp is yours", "§7Their stash is in the big hall");
  say(here, `§7They come back in ${C.back / 60} minutes, unless an Auto Turret of yours stands here.`);
  for (const p of here) gain(p, "gunplay", C.xp);
}

// ---- the turret of the bandits: nobody has to load it ----
function aim(t) {
  const from = { x: t.location.x, y: t.location.y + 1.3, z: t.location.z }, dim = t.dimension;
  const p = playersNear(dim, t.location, G.range).find(x => !blocked(dim, from, x.getHeadLocation(), 0.4));
  if (!p) return;
  const to = p.getHeadLocation(), d = dist(to, from);
  t.setRotation({ x: 0, y: Math.atan2(-(to.x - from.x), to.z - from.z) * 180 / Math.PI });
  dim.playSound("wl.turret", from, { volume: 1.6, pitch: 0.8 });
  attempt(() => dim.spawnParticle("minecraft:basic_smoke_particle", { x: from.x + (to.x - from.x) / d, y: from.y + (to.y - from.y) / d, z: from.z + (to.z - from.z) / d }));
  if (Math.random() * 100 < G.hit) p.applyDamage(G.damage, { cause: "entityAttack", damagingEntity: t }); else dim.playSound("hit.stone", p.location, { volume: 0.6, pitch: 1.6 });
}

// ---- the tower. Every floor counts for itself: 0 quiet, then the wave it is at, 9 done ----
const of = (q, k, f) => q.posts.filter(x => x[0] === k && x[4] === f);
function inside(q, f) {
  const at = of(q, "tower_zombie", f), lo = i => Math.min(...at.map(x => x[i])) - 1.5, hi = i => Math.max(...at.map(x => x[i])) + 2.5, y = at[0][2];
  return near(q, T.near).filter(p => { const l = p.location; return l.x >= lo(1) && l.x <= hi(1) && l.z >= lo(3) && l.z <= hi(3) && l.y > y - 0.6 && l.y < y + 3.2; });
}
function wave(q, f, who) {
  const L = T.levels[f], dim = ow(), n = L.waves[q.floors[f]] + 2 * (near(q, 40).length - 1), all8 = of(q, "tower_zombie", f);
  q.floors[f]++; q.stuck = 0;
  // not right in somebody's face
  const far = all8.filter(x => !who.some(p => dist(p.location, mid(x)) < 4)).sort(() => Math.random() - 0.5), posts = far.length ? far : all8;
  for (let i = 0; i < n; i++) attempt(() => {
    const k = Math.random() * 100 < KIND ? pick(L.kinds) : "walker", at = mid(posts[i % posts.length]), e = dim.spawnEntity("wl:" + k, at);
    e.addTag(MADE); e.addTag("wl.in" + f); e.triggerEvent("wl:stay"); q.ids.push(e.id);
    if (k !== "sleeper") system.runTimeout(() => attempt(() => hunt(e, 600)), 2);
    dim.spawnParticle("minecraft:large_explosion", { ...at, y: at.y + 1 });
  });
  sound(mid(all8[0]), "wl.horde", { volume: 1.5, pitch: 1.1 }); keep(q);
}
function floor(q, f) {
  const who = inside(q, f), dim = ow(), towered = near(q, T.near);
  if (!q.floors[f]) { if (who.length) wave(q, f, who); return; }
  const mine = q.ids.map(id => attempt(() => world.getEntity(id))).filter(e => attempt(() => e.isValid && e.hasTag("wl.in" + f)));
  if (mine.length) {
    // the last ones may not hide
    if (mine.length <= 3 && who.length && ++q.stuck >= 40) { q.stuck = 0; for (const e of mine) attempt(() => { e.teleport(mid(pick(of(q, "tower_zombie", f)))); hunt(e, 600); }); }
    if (who.length) bar(who, `§6Floor ${f + 1}   §c${mine.length}§7 left`);
    return;
  }
  if (q.floors[f] < T.levels[f].waves.length) { if (who.length) wave(q, f, who); return; }
  q.floors[f] = 9; keep(q);
  for (const [, x, y, z] of of(q, "tower_door", f)) attempt(() => dim.runCommand(`setblock ${x} ${y} ${z} air destroy`));
  for (const x of of(q, "tower_loot", f)) stash(x, "tower");
  sound(mid(of(q, "tower_door", f)[0]), "random.door_open", { volume: 3, pitch: 0.6 });
  title(towered, `§6Floor ${f + 1} is clear`, "§7The stairs are open, and there is a barrel for you");
  for (const p of towered) gain(p, "gunplay", T.xp);
}
function roof(q, f) {
  const post = q.posts.find(x => x[0] === "tower_boss"), at = mid(post);
  if (q.floors[f]) {
    if (attempt(() => world.getEntity(q.boss)?.isValid)) { q.gone = 0; return; }
    if (!near(q, T.near).length || q.gone === undefined && !q.dead || !q.dead && ++q.gone < 20) { q.gone ??= 0; return; }
    q.floors[f] = 9; q.stage = 2; q.back = Date.now() + T.back * 1000; q.gone = undefined; q.dead = undefined; q.told?.clear(); keep(q);
    for (const x of q.posts) if (x[0] === "tower_top") stash(x, "tower_top");
    const who = near(q, 70); title(who, "§6The tower is yours", "§7What it guarded stands at its throne"); for (const p of who) gain(p, "gunplay", T.top);
    return;
  }
  const up = ow().getPlayers().filter(p => fair(p) && Math.abs(p.location.x - at.x) < 10.5 && Math.abs(p.location.z - at.z) < 10.5 && p.location.y > at.y - 1 && p.location.y < at.y + 8);
  if (!up.length) return;
  if (q.floors.slice(0, f).some(n => n !== 9)) return bar(up, "§eIt waits until the floors below are clear");
  const e = spawnBoss(pick(ONTOP), ow(), at);
  q.boss = e.id; q.floors[f] = 1; q.dead = undefined; e.addTag("wl.ontop"); hunt(e, 1200); keep(q);
  say(near(q, 70), "§4§lYou are not alone up here.");
}
function tower(q) {
  if (q.stage === 2) {
    if (Date.now() < q.back || near(q, 40, true).length || !attempt(() => ow().getBlock(q.at))) return;
    q.stage = 0; q.floors.fill(0); q.ids = [];
    for (const [k, x, y, z] of q.posts) if (k === "tower_door") attempt(() => ow().getBlock({ x, y, z }).setType("minecraft:reinforced_deepslate"));
    keep(q);
  }
  const who = near(q, T.near);
  if (!who.length || world.getDifficulty() === "Peaceful") return;
  q.told ??= new Set();
  for (const p of who) if (flat(p.location, q.at) < 26 && !q.told.has(p.id)) { q.told.add(p.id); title([p], "§4" + T.name, "§7Eight floors. Clear one and the stairs open"); }
  count(q, near(q, 30).length);
  for (let f = 0; f < T.floors; f++) if (q.floors[f] !== 9) (f === T.floors - 1 ? roof : floor)(q, f);
}
function second() { for (const q of places.values()) attempt(() => (q.k === "bandit_camp" ? camp : tower)(q)); }

export function startPlaces() {
  world.afterEvents.worldLoad.subscribe(() => { for (const id of world.getDynamicPropertyIds()) if (id.startsWith(KEY)) attempt(() => { const at = id.slice(KEY.length); places.set(at, { ...JSON.parse(world.getDynamicProperty(id)), id: at }); }); });
  system.runInterval(second, 20);
  system.runInterval(() => { for (const t of all("wl_gunpost")) attempt(() => aim(t)); }, G.wait);
  world.afterEvents.entityDie.subscribe(({ deadEntity: e }) => attempt(() => {
    const id = e.id;
    if (e.typeId === "wl:gunpost") { const at = e.location, dim = e.dimension; dim.spawnParticle("minecraft:huge_explosion_emitter", at); dim.playSound("random.explode", at, { volume: 1.5, pitch: 1.4 }); e.remove(); }
    for (const q of places.values()) { if (q.ids.includes(id)) { q.ids = q.ids.filter(x => x !== id); keep(q); } if (q.boss === id) q.dead = true; }
  }));
}
