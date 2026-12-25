// RC car, drone, security cameras and zip lines. Whoever steers something stands still and looks out of it with the camera.
import { EasingType, ItemStack, system, world } from "@minecraft/server";
import { hand, keys, riders } from "./cars.js";
import { GADGETS as G } from "./config.js";
import { blast, dropBomb } from "./gear.js";
import { height, middle, network, reach } from "./power.js";
import { passable } from "./undead.js";
import { count, give, inventory, take } from "./util.js";

const attempt = (f, fallback) => { try { return f(); } catch { return fallback; } };
const say = (p, t) => p.onScreenDisplay.setActionBar(t);
const far = (a, b) => Math.hypot(a.x - b.x, a.y - b.y, a.z - b.z);
const clamp = (v, lo, hi) => Math.max(lo, Math.min(hi, v));
const turned = a => ((a + 180) % 360 + 360) % 360 - 180;
const ahead = (at, yaw, n) => ({ x: at.x - Math.sin(yaw * Math.PI / 180) * n, y: at.y, z: at.z + Math.cos(yaw * Math.PI / 180) * n });
const open = (dim, at) => { const b = attempt(() => dim.getBlock(at)); return !!b && passable(b); };

const live = new Map();        // player id -> what this player steers
export const steers = p => live.get(p.id);
const wear = it => it?.getComponent("minecraft:durability");
const left = it => { const d = wear(it); return d ? d.maxDurability - d.damage : 0; };

function hold(p, still) { attempt(() => { const m = p.getComponent("minecraft:movement"); if (still) m.setCurrentValue(0); else m.resetToDefaultValue(); }); }
function begin(p, kind, more) {
  const r = p.getRotation();
  hold(p, true);
  live.set(p.id, { p, kind, t: 0, spd: 0, turn: 0, yaw: r.y, pitch: 0, look: r, home: { ...p.location }, dim: p.dimension, slot: p.selectedSlotIndex, hp: p.getComponent("minecraft:health").currentValue, jump: keys.up(p), ...more });
}
/** Back into the body. */
function end(s, text) {
  live.delete(s.p.id);
  attempt(() => s.e?.remove());
  if (!s.p.isValid) return;
  hold(s.p, false);
  attempt(() => s.p.camera.clear());
  if (s.kind === "rc_car" || s.kind === "drone") attempt(() => {
    const c = inventory(s.p), it = c.getItem(s.slot), d = wear(it);
    if (it?.typeId === "wl:" + s.kind) { d.damage = clamp(d.maxDurability - Math.ceil(s.left), 0, d.maxDurability - 1); c.setItem(s.slot, it); }
  });
  if (text) say(s.p, text);
}

// ---- the item in your hand ----
const pressed = new Map();
function use(p, kind) {
  const now = system.currentTick, last = pressed.get(p.id) ?? -99;
  pressed.set(p.id, now);
  if (now - last < 8) return;                                // held down
  const s = live.get(p.id);
  if (s) { if (s.t > 8 && s.kind === "rc_car") boom(s); else if (s.kind === "drone") bomb(s); return; }
  const b = left(hand(p));
  if (b <= 1) return say(p, "§cThe battery is empty. Carry it to a running Charging Station");
  if (p.getComponent("minecraft:riding")) return say(p, "§eGet out first");
  const yaw = p.getRotation().y, up = kind === "drone" ? 1.6 : 0.1, a = { ...p.location, y: p.location.y + up }, f = ahead(a, yaw, 1), at = open(p.dimension, f) ? f : a;
  const e = p.dimension.spawnEntity("wl:" + kind, at);
  attempt(() => e.setRotation({ x: 0, y: yaw }));
  begin(p, kind, { e, at, left: b, wait: 0 });
  p.dimension.playSound(kind === "drone" ? "beacon.activate" : "random.click", at, { volume: 0.6, pitch: 1.8 });
}
function boom(s) {
  const at = { ...s.e.location, y: s.e.location.y + 0.2 }, c = inventory(s.p);
  if (s.p.getGameMode() !== "Creative" && c.getItem(s.slot)?.typeId === "wl:rc_car") c.setItem(s.slot);
  attempt(() => s.e.remove());
  Object.assign(s, { kind: "watch", e: undefined, t: 0 });
  const v = ahead({ ...at, y: at.y + 1.8 }, s.yaw, -1.8);
  view(s, open(s.dim, v) ? v : { ...at, y: at.y + 0.6 }, 25);
  blast(s.dim, at, s.p, G.blast);
}
function bomb(s) {
  if (s.wait > 0) return;
  s.wait = G.drone.drop;
  if (s.p.getGameMode() !== "Creative") { if (!count(s.p, "grenade")) return say(s.p, "§cNo grenades in your bag"); take(s.p, "grenade", 1); }
  dropBomb(s.p, s.dim, { ...s.at, y: s.at.y - 0.5 }, "grenade");
  s.dim.playSound("random.bow", s.at, { volume: 0.8, pitch: 0.6 });
}

// ---- every tick ----
function view(s, at, pitch, ease = 0.1) { attempt(() => s.p.camera.setCamera("minecraft:free", { location: at, rotation: { x: pitch, y: turned(s.yaw) }, ...(ease ? { easeOptions: { easeTime: ease, easeType: EasingType.Linear } } : {}) })); }
function pace(s, push, d) { s.spd = push > 0 ? Math.min(d.fast, s.spd + 1) : push < 0 ? Math.max(-d.back, s.spd - 1) : s.spd - Math.sign(s.spd); }
function steer(s, side) {
  // a short tap turns a little, holding it turns faster. Looking around turns it too
  s.turn = side ? s.turn + 1 : 0;
  const look = keys.look(s.p);
  s.yaw += side * Math.min(G.turn.most, 1 + Math.floor(s.turn / G.turn.ramp)) + turned(look.y - s.look.y);
  s.pitch = clamp(s.pitch + look.x - s.look.x, -40, 60);
  s.look = look;
}
function step(s) {
  const p = s.p, now = ++s.t;
  if (s.kind === "watch") { if (now >= G.watch) end(s); return; }
  if (p.dimension.id !== s.dim.id || far(p.location, s.home) > 3) return end(s);
  if (p.selectedSlotIndex !== s.slot) return end(s, "§7Back in your body");
  if (s.kind !== "cam" && inventory(p).getItem(s.slot)?.typeId !== "wl:" + s.kind) return end(s, "§7Back in your body");
  const hp = p.getComponent("minecraft:health").currentValue;
  if (hp <= 0) return end(s);
  if (hp < s.hp || now % 20 === 10 && s.dim.getEntities({ location: s.home, maxDistance: G.near, families: ["monster"] }).length) { p.playSound("mob.zombie.say"); return end(s, "§cSomething is next to you!"); }
  s.hp = hp;
  const input = keys.read(p), push = input.y > 0.2 ? 1 : input.y < -0.2 ? -1 : 0, side = input.x > 0.3 ? -1 : input.x < -0.3 ? 1 : 0, up = keys.up(p), down = keys.down(p);
  if (s.kind === "cam") { if (down && now > 8) return end(s, "§7Back in your body"); return look(s, side); }
  if ((s.left -= 1 / 20) <= 0) return end(s, "§cThe battery is empty");
  steer(s, side);
  const hud = now % 10 === 3;
  if (s.kind === "rc_car") {
    if (!s.e.isValid) return end(s, "§cThe car is gone");
    if (!up) s.jump = false;
    if (up && !s.jump && now > 8) return boom(s);
    if (down && now > 8) return end(s, "§7Back in your body");
    pace(s, push, G.car);
    const e = s.e, a = e.location, out = s.spd !== 0 && far(ahead(a, s.yaw, Math.sign(s.spd)), s.home) > G.range;
    if (out) s.spd = 0;
    s.fall = e.isOnGround ? 0.08 : Math.min(3, ((s.fall ?? 0) + 0.08) * 0.98);
    const v = ahead({ x: 0, y: 0, z: 0 }, s.yaw, s.spd * G.car.step);
    e.clearVelocity();
    e.applyImpulse({ x: v.x, y: -s.fall, z: v.z });
    e.setRotation({ x: 0, y: turned(s.yaw) });
    s.at = a;
    if (now % 2) view(s, ahead({ ...a, y: a.y + G.car.eye }, s.yaw, 0.2), G.car.look + s.pitch);
    if (s.spd && now % 5 === 0) s.dim.playSound("mob.phantom.flap", a, { volume: 0.4, pitch: 2 });
    if (out) say(p, "§cThe signal ends here");
    else if (hud) say(p, `§7Battery §a${Math.ceil(s.left)} s   §eJump §cBOOM   §eSneak §7stop`);
    return;
  }
  // the drone
  if (!s.e.isValid) s.e = s.dim.spawnEntity("wl:drone", s.at);
  pace(s, push, G.drone);
  if (s.wait > 0) s.wait--;
  let out = false;
  const go = to => {
    if (far(to, s.home) > G.range && far(to, s.home) > far(s.at, s.home)) return out = true, false;
    for (const x of [-0.3, 0.3]) for (const y of [-0.25, 0.2]) for (const z of [-0.3, 0.3]) if (!open(s.dim, { x: to.x + x, y: to.y + y, z: to.z + z })) return false;
    s.at = to;
    return true;
  };
  if (s.spd && !go(ahead(s.at, s.yaw, s.spd * G.drone.step))) s.spd = 0;
  if (up && down) bomb(s);
  else if (up || down) go({ ...s.at, y: s.at.y + (up ? 1 : -1) * G.drone.climb });
  s.e.teleport(s.at, { rotation: { x: 0, y: turned(s.yaw) } });
  if (now % 2) view(s, ahead({ ...s.at, y: s.at.y - 0.15 }, s.yaw, 0.5), clamp(G.drone.look + s.pitch, -40, 89));
  if (now % 7 === 0) s.dim.playSound("mob.parrot.fly", s.at, { volume: 0.6, pitch: 1.9 });
  if (out) say(p, "§cThe signal ends here");
  else if (hud) say(p, `§7Battery §a${Math.ceil(s.left)} s   §eJump §7up   §eSneak §7down   §eUse §7grenade (§f${count(p, "grenade")}§7)   §eOther slot §7stop`);
}

// ---- security cameras ----
const FACE = { north: 180, south: 0, west: 90, east: -90 };
const cams = m => reach(m, new Set()).filter(n => n.k === "camera" && n.on && far(middle(n), middle(m)) <= G.range).sort((a, b) => a.key < b.key ? -1 : 1);
export function openCams(p, m) {
  if (live.has(p.id)) return;
  const list = cams(m);
  if (!list.length) return say(p, "§eNo camera on these cables. Connect one, it needs 2 W");
  p.dimension.playSound("random.click", middle(m), { volume: 0.6, pitch: 1.6 });
  begin(p, "cam", { m, cam: undefined });
  show(live.get(p.id), list[0]);
}
function show(s, n) {
  const face = attempt(() => s.dim.getBlock(n.at).permutation.getState("minecraft:cardinal_direction"));
  s.cam = n.key;
  s.base = FACE[face] ?? s.base ?? 0;
  s.swing = 0;
  s.yaw = s.base;
  s.at = ahead(middle(n, 0.7), s.base, 0.75);
  view(s, s.at, G.cam.look, 0);
  s.p.playSound("random.click", { volume: 0.5, pitch: 1.8 });
}
function look(s, side) {
  const list = network().nodes.get(s.m.key) === s.m && s.m.on ? s.list && s.t % 10 ? s.list : s.list = cams(s.m) : [], i = list.findIndex(n => n.key === s.cam);
  if (!list.length) return end(s, "§cNo camera has power any more");
  const press = side && !s.turn;
  s.turn = side;
  if (press || i < 0) return show(s, list[((i < 0 ? 0 : i + side) + list.length) % list.length]);
  // it swings from side to side
  const T = G.cam.time, t = ++s.swing % (2 * T), a = t < T / 2 ? t : t < T * 1.5 ? T - t : t - 2 * T;
  s.yaw = s.base + a * 2 * G.cam.swing / T;
  if (s.t % 2) view(s, s.at, G.cam.look);
  if (s.t % 10 === 3) say(s.p, `§cREC §7Camera §f${i + 1}§7 of §f${list.length}   §eLeft, right §7switch   §eSneak §7stop`);
}

/** Once a second, from a running Charging Station: whatever people close to it carry. */
export function chargeBags(n) {
  for (const p of world.getAllPlayers()) attempt(() => {
    if (p.dimension.id !== n.dim || far(p.location, middle(n)) > G.charge.range || live.has(p.id)) return;
    const c = inventory(p);
    let any = false;
    for (let i = 0; i < c.size; i++) {
      const it = c.getItem(i), k = it?.typeId.slice(3), d = G.charge.step[k] && wear(it);
      if (!d || !d.damage) continue;
      d.damage = Math.max(0, d.damage - G.charge.step[k]);
      c.setItem(i, it);
      any = true;
    }
    if (any) { p.playSound("beacon.ambient", { volume: 0.3, pitch: 1.9 }); attempt(() => p.dimension.spawnParticle("minecraft:critical_hit_emitter", { ...p.location, y: p.location.y + 1 })); }
  });
}

// ---- zip lines: a rope between two poles, saved in the world like a cable ----
const zips = new Map(), from = new Map(), rides = new Map();
let next = 1;
export const lines = () => zips;
function ends(z) {
  const a = network().nodes.get(z.a), b = network().nodes.get(z.b);
  return a && b && { a, b, from: middle(a, height(a)), to: middle(b, height(b)) };
}
function hang(z) {
  const q = ends(z), d = { x: q.to.x - q.from.x, y: q.to.y - q.from.y, z: q.to.z - q.from.z }, wide = Math.max(Math.abs(d.x), Math.abs(d.z)) + 0.4 * Math.min(Math.abs(d.x), Math.abs(d.z));
  const e = world.getDimension(q.a.dim).spawnEntity("wl:zip", { x: q.from.x + d.x / 2, y: q.from.y + d.y / 2, z: q.from.z + d.z / 2 });
  e.setDynamicProperty("wl:id", z.id);
  e.setRotation({ x: 0, y: Math.atan2(-d.x, d.z) * 180 / Math.PI });
  e.setProperty("wl:far", Math.hypot(d.x, d.z));
  e.setProperty("wl:rise", d.y);
  e.setProperty("wl:sag", wide * G.zip.sag);
  z.seen = system.currentTick;
}
const ropes = () => ["overworld", "nether", "the_end"].flatMap(d => attempt(() => world.getDimension(d).getEntities({ type: "wl:zip" }), []));
function cut(z) {
  zips.delete(z.id);
  world.setDynamicProperty(`wl:zl:${z.id}`, undefined);
  for (const e of ropes()) attempt(() => { if (e.getDynamicProperty("wl:id") === z.id) e.remove(); });
}
/** A pole is not there any more. */
export function poleGone(n) {
  for (const z of [...zips.values()]) if (z.a === n.key || z.b === n.key) { cut(z); attempt(() => world.getDimension(n.dim).spawnItem(new ItemStack("wl:zip_line", 1), middle(n))); }
}
export function tapZip(p, n) {
  const a = network().nodes.get(from.get(p.id));
  if (!a || a.dim !== n.dim || far(a.at, n.at) > 90) {
    from.set(p.id, n.key);
    p.playSound("random.click");
    return say(p, `§eNow tap the other pole. Up to ${G.zip.reach} blocks away, and lower if you want to ride there`);
  }
  if (a === n) { from.delete(p.id); return say(p, "§7Put the line away"); }
  const old = [...zips.values()].find(z => (z.a === a.key && z.b === n.key) || (z.b === a.key && z.a === n.key));
  if (old) { from.delete(p.id); cut(old); give(p, "zip_line", 1); return say(p, "§eZip line taken down"); }
  if (far(a.at, n.at) > G.zip.reach) return say(p, `§cToo far. A zip line reaches ${G.zip.reach} blocks`);
  from.delete(p.id);
  if (p.getGameMode() !== "Creative") take(p, "zip_line", 1);
  const z = { id: next++, a: a.key, b: n.key };
  zips.set(z.id, z);
  world.setDynamicProperty(`wl:zl:${z.id}`, JSON.stringify([z.a, z.b]));
  hang(z);
  p.dimension.playSound("random.anvil_use", middle(n), { volume: 0.4, pitch: 1.8 });
  say(p, "§aThe zip line hangs. Tap the higher pole with an empty hand to ride");
}
/** An empty hand on a pole: down the line that goes most the way you look. False when there is no line here. */
export function rideZip(p, n) {
  const mine = [...zips.values()].filter(z => z.a === n.key || z.b === n.key);
  if (!mine.length) return false;
  if (rides.has(p.id) || live.has(p.id)) return true;
  const me = middle(n, height(n)), yaw = p.getRotation().y;
  const best = mine.map(z => { const q = ends(z); return q && (z.a === n.key ? q.to : q.from); }).filter(q => q && q.y <= me.y + 0.01).map(to => ({ to, off: Math.abs(turned(Math.atan2(-(to.x - me.x), to.z - me.z) * 180 / Math.PI - yaw)) })).sort((a, b) => a.off - b.off)[0];
  if (!best) { say(p, "§eThe other end is higher. Ride from up there"); return true; }
  const d = far(best.to, me), dir = { x: (best.to.x - me.x) / d, y: (best.to.y - me.y) / d, z: (best.to.z - me.z) / d }, spot = t => ({ x: me.x + dir.x * t, y: me.y - G.zip.hang + dir.y * t, z: me.z + dir.z * t });
  if (d < 2.8 || !open(p.dimension, spot(1))) { say(p, "§eNo room under the line. Put it up higher, on a few poles"); return true; }
  const e = p.dimension.spawnEntity("wl:zip_seat", spot(1));
  if (!attempt(() => e.getComponent("minecraft:rideable").addRider(p))) { attempt(() => e.remove()); return true; }
  rides.set(p.id, { p, e, dim: p.dimension, dir, spot, done: 1, end: d - 1.4, t: 0 });
  p.dimension.playSound("step.chain", me, { volume: 1, pitch: 1.4 });
  return true;
}
function off(r) {
  rides.delete(r.p.id);
  if (r.p.isValid && riders(r.e).some(q => q.id === r.p.id)) { attempt(() => r.e.getComponent("minecraft:rideable").ejectRiders()); attempt(() => r.p.teleport(r.spot(r.done))); attempt(() => r.p.addEffect("slow_falling", 40, { showParticles: false })); }
  attempt(() => r.dim.playSound("dig.chain", r.spot(r.done), { volume: 1, pitch: 1.2 }));
  attempt(() => r.e.remove());
}
function slide(r) {
  r.t++;
  if (!r.p.isValid || !r.e.isValid || r.t > 2 && !riders(r.e).some(q => q.id === r.p.id)) { rides.delete(r.p.id); attempt(() => r.e.remove()); return; }
  const v = Math.min(G.zip.fast, G.zip.start + Math.floor(r.t / 2)) * G.zip.step;
  if (r.done >= r.end || !open(r.dim, r.spot(r.done + 0.9))) return off(r);
  r.done += v;
  const a = r.e.location, to = r.spot(r.done);
  r.e.clearVelocity();
  if (far(a, to) > 2) r.e.teleport(to); else r.e.applyImpulse({ x: to.x - a.x, y: to.y - a.y, z: to.z - a.z });
  if (r.t % 4 === 0) r.dim.playSound("step.chain", a, { volume: 0.7, pitch: 1.8 });
}
function tidy() {
  const found = new Set();
  for (const e of ropes()) attempt(() => { const id = e.getDynamicProperty("wl:id"); if (!zips.has(id) || found.has(id)) e.remove(); else { found.add(id); zips.get(id).seen = system.currentTick; } });
  for (const z of zips.values()) {
    const q = ends(z);
    if (q && !found.has(z.id) && system.currentTick - (z.seen ??= system.currentTick) > 100 && attempt(() => world.getDimension(q.a.dim).getBlock({ x: (q.from.x + q.to.x) / 2, y: q.from.y, z: (q.from.z + q.to.z) / 2 }))) attempt(() => hang(z));
  }
  // things nobody steers any more
  const mine = new Set([...live.values()].map(s => s.e?.id).concat([...rides.values()].map(r => r.e.id)));
  for (const d of ["overworld", "nether", "the_end"]) for (const type of ["wl:rc_car", "wl:drone", "wl:zip_seat"]) for (const e of attempt(() => world.getDimension(d).getEntities({ type }), [])) if (!mine.has(e.id)) attempt(() => e.remove());
}

export function startGadgets() {
  system.run(() => { for (const id of world.getDynamicPropertyIds()) if (id.startsWith("wl:zl:")) attempt(() => { const [a, b] = JSON.parse(world.getDynamicProperty(id)), n = +id.slice(6); zips.set(n, { id: n, a, b }); next = Math.max(next, n + 1); }); });
  world.afterEvents.itemUse.subscribe(({ source, itemStack }) => { const k = itemStack?.typeId.slice(3); if (G.charge.step[k]) attempt(() => use(source, k)); });
  world.afterEvents.playerSpawn.subscribe(({ player }) => { live.delete(player.id); hold(player, false); attempt(() => player.camera.clear()); });
  world.afterEvents.playerLeave.subscribe(({ playerId }) => { const s = live.get(playerId); if (s) { attempt(() => s.e?.remove()); live.delete(playerId); } from.delete(playerId); pressed.delete(playerId); });
  system.runInterval(() => {
    for (const [id, s] of [...live]) if (!s.p.isValid) { live.delete(id); attempt(() => s.e?.remove()); } else try { step(s); } catch (e) { console.error("gadget: " + e); end(s); }
    for (const r of [...rides.values()]) try { slide(r); } catch (e) { rides.delete(r.p.id); attempt(() => r.e.remove()); }
  }, 1);
  system.runInterval(tidy, 40);
}
