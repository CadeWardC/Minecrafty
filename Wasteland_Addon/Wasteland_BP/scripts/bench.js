import { ItemStack, system, world } from "@minecraft/server";
import { ActionFormData, FormCancelationReason } from "@minecraft/server-ui";
import { BENCHES, CHEM, GRID, GUNS, GUNWALL, IDS, NAMES, PARTS, POWER, SCOPES, TABS, UI } from "./config.js";
import { makeGun, partsOf, refit } from "./guns.js";
import { gain, lucky } from "./skills.js";
import { benchNear, powered } from "./power.js";
import { attempt } from "./cars.js";
import { count, give, inventory, take } from "./util.js";

const NEAR = 9;                         // blocks a player can be from the bench they use
const made = r => NAMES[r.item] + (r.n > 1 ? ` x${r.n}` : "");
const cost = r => Object.entries(r.cost).map(([k, n]) => `${n} ${NAMES[k]}`).join(", ");
const canMake = (p, r) => Object.entries(r.cost).every(([k, n]) => count(p, k) >= n);
const far = (p, at) => Math.hypot(p.location.x - at.x - 0.5, p.location.y - at.y, p.location.z - at.z - 0.5);
const is = (item, key) => !!item && !!IDS[key]?.includes(item.typeId);

// ---- the Workbench is a real crafting table. The game doesn't tell what is made there, so this watches what goes and what comes ----
const working = new Map();              // player id -> { block, dim, have: what they own of everything that matters }
const MATTERS = [...new Set(GRID.flatMap(r => [r.item, ...Object.keys(r.cost)]))];
const KEY = Object.fromEntries(MATTERS.flatMap(k => IDS[k].map(id => [id, k])));
function carried(p) {
  const n = Object.fromEntries(MATTERS.map(k => [k, 0])), c = inventory(p), add = it => { const k = it && KEY[it.typeId]; if (k) n[k] += it.amount; };
  for (let i = 0; i < c.size; i++) add(c.getItem(i));
  add(p.getComponent("minecraft:cursor_inventory")?.item);
  return n;
}
function owned(p) {
  const n = carried(p), add = it => { const k = it && KEY[it.typeId]; if (k) n[k] += it.amount; };
  for (const e of p.dimension.getEntities({ type: "minecraft:item", location: p.location, maxDistance: NEAR + 3 })) add(e.getComponent("minecraft:item")?.itemStack);      // what lies on the ground still is there: dropping things isn't making things
  return n;
}
/** Something was made when the thing is there and what it takes is gone. What still lies in the squares counts as gone too, so nothing is given for moving things around. */
export function look(p, s) {
  const now = owned(p), have = s.have, got = carried(p), had = s.had;
  s.had = got;
  for (const r of GRID) {
    // it has to turn up in their own hands: what a friend throws over doesn't count
    let times = Math.floor(Math.min(now[r.item] - have[r.item], got[r.item] - had[r.item]) / r.n);
    for (const [k, n] of Object.entries(r.cost)) times = Math.min(times, Math.floor((have[k] - now[k]) / n));
    if (times <= 0) continue;
    have[r.item] += r.n * times;
    for (const [k, n] of Object.entries(r.cost)) have[k] -= n * times;
    let more = 0, back = 0;
    for (let i = 0; i < times; i++) if (lucky(p, { building: "double", scavenging: "salvage", mechanics: "save" }[r.skill])) r.skill === "mechanics" ? back++ : more++;
    const extra = more * r.n + (r.ammo && benchNear(p) ? r.n * times * (POWER.ammo.times - 1) : 0);
    if (extra) { give(p, r.item, extra); have[r.item] += extra; }
    if (back) for (const [k, n] of Object.entries(r.cost)) { give(p, k, n * back); have[k] += n * back; }
    if (back || more) p.onScreenDisplay.setActionBar(back ? "§aYou kept the materials" : "§aTwice as much");
    gain(p, r.skill, r.xp * times);
  }
  const after = owned(p);
  for (const k of MATTERS) have[k] = Math.max(have[k], after[k]);
  s.had = carried(p);
}
export const sitDown = (p, block) => { const s = { at: block.location, dim: block.dimension.id, have: owned(p), had: carried(p) }; working.set(p.id, s); return s; };

// ---- the other five have slots of their own (see benchui.py). The finished thing, the recipe book and what is on a gun are only shown: they carry a mark ----
const MARK = "§1§2§3§r";
const markOf = it => { const l = it?.getLore()[0]; return l?.startsWith(MARK) ? l.slice(MARK.length).split("§r")[0] : undefined; };
const code = s => [...s].map(c => "§" + c.charCodeAt(0).toString(16).split("").join("§")).join("");      // letters as color codes, so nobody sees them
const BOOK = code("b"), MORE = code("m"), MADE = code("d"), on = k => code("o" + Object.keys(ALL).indexOf(k));
const ALL = { ...Object.fromEntries(Object.entries(SCOPES).map(([k, n]) => [k, { name: n, slot: "scope", tip: "" }])), ...PARTS };
function ghost(id, mark, name, lines) {
  const it = new ItemStack(id);
  it.nameTag = "§r" + name;
  it.setLore([MARK + mark + "§r§7" + lines[0], ...lines.slice(1).map(l => "§r§7" + l)]);
  return it;
}
const open = new Map();                 // place of a bench -> { block, kind, c: its container, by: ids of who has it open, shown: mark, make: what is shown }
const keyOf = b => `${b.dimension.id} ${b.x} ${b.y} ${b.z}`;
const kindOf = b => b.typeId.slice(3);
const box = b => { try { return b.getComponent("minecraft:inventory")?.container; } catch { return undefined; } };
const users = o => world.getAllPlayers().filter(p => o.by.has(p.id));

const tidy = c => { for (let i = 0; c && i < c.size; i++) if (markOf(c.getItem(i))) c.setItem(i); };
/** Finds a shown thing that somebody took, removes it and tells who has it. */
function whoTook(o, mark) {
  let who;
  for (const p of o.block.dimension.getPlayers({ location: o.block.location, maxDistance: NEAR + 2 })) {
    const cur = p.getComponent("minecraft:cursor_inventory");
    if (markOf(cur?.item) === mark) { cur.clear(); who ??= p; }
    const c = inventory(p);
    for (let i = 0; i < c.size; i++) if (markOf(c.getItem(i)) === mark) { c.setItem(i); who ??= p; }
  }
  for (const e of o.block.dimension.getEntities({ type: "minecraft:item", location: o.block.location, maxDistance: NEAR + 2 })) if (markOf(e.getComponent("minecraft:item")?.itemStack) === mark) { e.remove(); who ??= users(o)[0]; }
  if (!who) tidy(attempt(() => box(o.block.below())));                // a hopper took it
  return who;
}
/** Gives a stack back to whoever put it in: the one of them whose things changed last. */
function back(o, item) {
  const all = users(o), p = all.find(q => q.id === o.last) ?? all[0], rest = p ? inventory(p).addItem(item) : item;
  if (rest) o.block.dimension.spawnItem(rest, p ? p.location : { x: o.block.x + 0.5, y: o.block.y + 1.2, z: o.block.z + 0.5 });
}
/** Puts what lies in slot i where it belongs, or gives it back. */
function sort(o, i) {
  const item = o.c.getItem(i), to = UI[o.kind].slots.findIndex(s => s.gun ? !!GUNS[item.typeId] : s.fits.some(k => is(item, k)));
  o.c.setItem(i);
  if (to < 0 || to === i) return back(o, item);
  const there = o.c.getItem(to);
  if (!there) return o.c.setItem(to, item);
  if (there.typeId !== item.typeId || markOf(there) || !there.isStackableWith(item)) return back(o, item);
  const n = Math.min(there.maxAmount, there.amount + item.amount), left = there.amount + item.amount - n;
  there.amount = n;
  o.c.setItem(to, there);
  if (left) { item.amount = left; back(o, item); }
}
const right = (s, item) => !!item && !markOf(item) && (s.gun ? !!GUNS[item.typeId] : s.fits.some(k => is(item, k)));

const sound = (o, id, pitch = 1) => o.block.dimension.playSound(id, o.block.center(), { pitch });
/** One look at a bench that is open. */
function tend(o) {
  const ui = UI[o.kind], c = o.c, B = ui.slots.length, R = B + 1, builds = o.kind !== "attach_bench";
  if (builds) {
    if (o.shown && markOf(c.getItem(R)) !== o.shown) taken(o, R);
    if (markOf(c.getItem(B)) !== BOOK) { const who = whoTook(o, BOOK), i = c.getItem(B); if (i && !markOf(i)) sort(o, B); c.setItem(B, ghost("wl:ui_book", BOOK, "§6Recipes", ["Take it to see what you can", "build and to fill in your parts"])); if (who) list(o, who); }
  }
  for (let i = 0; i < c.size; i++) { const it = c.getItem(i); if (it && !markOf(it) && !(ui.slots[i] && right(ui.slots[i], it))) sort(o, i); }
  if (!builds) return attach(o);
  const has = ui.slots.map((s, i) => { const it = c.getItem(i); return it ? { k: s.fits.find(k => is(it, k)), n: it.amount } : undefined; });
  const same = ui.makes.find(m => ui.slots.every((s, i) => (m.parts[s.id]?.[0]) === has[i]?.k)), m = same ?? o.want, ready = !!same && ui.slots.every((s, i) => !m.parts[s.id] || has[i].n >= m.parts[s.id][1]);
  const mark = m ? (ready ? MADE : MORE) : "", id = m ? m.item + ready : "";
  if (id === o.id && (mark ? markOf(c.getItem(R)) === mark : !c.getItem(R))) return;
  const needs = m && Object.values(m.parts).map(([k, n]) => `${n} ${NAMES[k]}`);
  c.setItem(R, m ? ready ? ghost(IDS[m.item][0], MADE, "§a" + made(m), ["§fTake it to build it. This uses:", ...needs]) : ghost("wl:ui_more", MORE, "§c" + made(m), ["§fSomething is missing. This needs:", ...needs]) : undefined);
  o.id = id; o.shown = mark; o.make = m;
}
/** The thing in the last slot was taken: build it, if everything still is there. */
function taken(o, R) {
  const m = o.make, who = whoTook(o, o.shown), ready = o.shown === MADE;
  o.shown = o.id = "";
  if (o.c.getItem(R)) sort(o, R);
  if (!who || !ready) return;
  const slots = Object.entries(m.parts).map(([s, [k, n]]) => ({ i: UI[o.kind].slots.findIndex(q => q.id === s), k, n }));
  if (!slots.every(s => is(o.c.getItem(s.i), s.k) && o.c.getItem(s.i).amount >= s.n)) return;
  const good = lucky(who, m.skill === "mechanics" ? "save" : "double"), keeps = good && m.skill === "mechanics";
  if (!keeps) { for (const s of slots) { const it = o.c.getItem(s.i); if (it.amount === s.n) o.c.setItem(s.i); else { it.amount -= s.n; o.c.setItem(s.i, it); } } o.want = undefined; }
  give(who, m.item, m.n * (good && !keeps ? 2 : 1));
  if (good) who.onScreenDisplay.setActionBar(keeps ? "§aYou kept the materials" : "§aTwice as much");
  gain(who, m.skill, m.xp);
  sound(o, "smithing_table.use");
}
/** The Attachment Bench: what is on the gun in the middle lies in the slots around it. */
function attach(o) {
  const ui = UI[o.kind], c = o.c, G = ui.slots.findIndex(s => s.gun), gun = c.getItem(G), around = ui.slots.map((s, i) => ({ ...s, i })).filter(s => !s.gun), wipe = () => { for (const s of around) if (markOf(c.getItem(s.i))) c.setItem(s.i); };
  const show = (s, k) => c.setItem(s.i, ghost("wl:" + k, on(k), "§a" + ALL[k].name, [...(ALL[k].tip ? [ALL[k].tip] : []), "§fOn your gun. Take it to get it off"]));
  if (!gun) { if (o.gun) { wipe(); for (const k of Object.values(o.gun.on)) whoTook(o, on(k)); o.gun = undefined; } return; }
  const has = partsOf(gun), tag = gun.typeId + JSON.stringify(has) + (gun.getDynamicProperty("wl:in") ?? "");
  if (o.gun?.tag !== tag) {                          // another gun
    if (o.gun) for (const k of Object.values(o.gun.on)) whoTook(o, on(k));
    wipe();
    for (const s of around) if (has[s.id]) { const it = c.getItem(s.i); c.setItem(s.i); if (it) back(o, it); show(s, has[s.id]); }
    return put(has, gun);
  }
  let now = { ...has }, changed = false;
  for (const s of around) {
    const it = c.getItem(s.i), k = now[s.id];
    if (k && markOf(it) !== on(k)) { const who = whoTook(o, on(k)) ?? users(o)[0]; delete now[s.id]; changed = true; if (who) give(who, k, 1); else o.block.dimension.spawnItem(new ItemStack("wl:" + k), o.block.center()); }
    if (!it || markOf(it)) continue;
    const add = s.fits.find(q => is(it, q)), next = { ...now, [s.id]: add };
    c.setItem(s.i);
    if (!refit(gun, next)) { back(o, it); for (const p of users(o)) p.onScreenDisplay.setActionBar(`§cThe ${ALL[add].name} does not fit this gun`); continue; }
    if (it.amount > 1) { it.amount--; back(o, it); }
    now = next; changed = true;
    show(s, add);
  }
  if (changed) { put(now, refit(gun, now)); sound(o, "smithing_table.use", 1.3); }
  function put(parts, item) {
    const n = (world.getDynamicProperty("wl:guns") ?? 0) + 1;           // a number, so the same kind of gun is noticed too
    world.setDynamicProperty("wl:guns", n);
    item.setDynamicProperty("wl:in", n);
    c.setItem(G, item);
    o.gun = { on: parts, tag: item.typeId + JSON.stringify(partsOf(item)) + n };
  }
}
/** Everything that is only shown goes when nobody looks. */
function close(o) {
  open.delete(keyOf(o.block));
  attempt(() => tidy(box(o.block)));
}
export function openBench(block, player) {
  const k = keyOf(block), c = box(block), kind = kindOf(block);
  if (!UI[kind] || !c) return;
  const o = open.get(k) ?? { block, kind, c, by: new Set(), shown: "", id: "" };
  o.by.add(player.id);
  if (wants.has(k)) { o.want = wants.get(k); wants.delete(k); }
  if (!open.has(k)) { open.set(k, o); sound(o, "smithing_table.use", 1.2); }
  tend(o);
  return o;
}
/** Puts the parts for something in, as far as the player has them. */
export function fill(o, player, m) {
  const ui = UI[o.kind];
  ui.slots.forEach((s, i) => {
    const [k, n] = m.parts[s.id] ?? [], there = o.c.getItem(i);
    if (there && !is(there, k)) { o.c.setItem(i); const rest = inventory(player).addItem(there); if (rest) player.dimension.spawnItem(rest, player.location); }
    if (!k) return;
    const has = is(there, k) ? there.amount : 0, more = Math.min(n - has, count(player, k));
    if (more <= 0) return;
    take(player, k, more);
    o.c.setItem(i, new ItemStack(IDS[k][0], has + more));
  });
  o.want = m;
}
/** The recipes of a bench. A menu can't lie on top of the slots, so the bench closes for it, and the parts are in when it is opened again. */
async function list(o, player) {
  const { block, kind } = o, at = block.location, dim = block.dimension, look = block.permutation;
  o.busy = true;
  await system.waitTicks(1);
  if (!block.isValid || kindOf(block) !== kind) return;
  // swapping the block for a moment shuts the screen. What is in it is put back at once
  const inside = []; for (let i = 0; i < o.c.size; i++) { const it = o.c.getItem(i); inside.push(markOf(it) ? undefined : it); o.c.setItem(i); }
  open.delete(keyOf(block));
  try { block.setType("minecraft:air"); await system.waitTicks(2); } finally {
    const b = dim.getBlock(at);
    b.setPermutation(look);
    const c = box(b); inside.forEach((it, i) => { if (it) c ? c.setItem(i, it) : dim.spawnItem(it, player.location); });
  }
  await openList(dim.getBlock(at), player);
}
export async function openList(block, player) {
  const kind = kindOf(block), ui = UI[kind], c = box(block), inside = k => { let n = 0; for (let i = 0; i < c.size; i++) { const it = c.getItem(i); if (is(it, k)) n += it.amount; } return n; };
  const has = k => count(player, k) + inside(k), form = new ActionFormData().title(BENCHES[kind].name).body("§7Pick something and the parts you have go in.");
  for (const m of ui.makes) form.button(`${Object.values(m.parts).every(([k, n]) => has(k) >= n) ? "§2" : "§8"}${made(m)}\n§8${Object.values(m.parts).map(([k, n]) => `${Math.min(has(k), 99)}/${n} ${NAMES[k]}`).join(", ")}`, m.icon);
  let res;
  for (let i = 0; i < 40; i++) { res = await form.show(player); if (res.cancelationReason !== FormCancelationReason.UserBusy) break; await system.waitTicks(5); }
  if (res.canceled || !player.isValid || far(player, block.location) > NEAR) return;
  const o = openBench(block, player), m = ui.makes[res.selection];
  fill(o, player, m);
  o.by.delete(player.id);
  if (!o.by.size) { close(o); wants.set(keyOf(block), m); }
  const short = Object.entries(m.parts).filter(([s, [k, n]]) => (box(block).getItem(ui.slots.findIndex(q => q.id === s))?.amount ?? 0) < n).map(([, [k, n]]) => `${n} ${NAMES[k]}`);
  player.onScreenDisplay.setActionBar(short.length ? `§eStill needed: ${short.join(", ")}` : `§aThe parts for the ${NAMES[m.item]} are in. Open the bench and take it`);
}
const wants = new Map();                // place of a bench -> what was picked in the list

/** Puts a bench down anew, with what is in it. */
export function renew(block) {
  const look = block.permutation, old = box(block), inside = [];
  for (let i = 0; i < (old?.size ?? 0); i++) { const it = old.getItem(i); if (it && !markOf(it)) inside.push([i, it]); old.setItem(i); }
  open.delete(keyOf(block));
  block.setType("minecraft:air");
  block.setPermutation(look);
  const c = box(block);
  for (const [i, it] of inside) if (c) c.setItem(i, it); else block.dimension.spawnItem(it, block.center());
}
export function retire(block, player) {
  if (block.typeId !== "wl:gun_bench") return;
  const at = block.center(), dim = block.dimension, c = box(block), out = [new ItemStack("wl:gun_wall")];
  for (let i = 0; i < (c?.size ?? 0); i++) { const it = c.getItem(i); if (it && !markOf(it)) out.push(it); c.setItem(i); }
  open.delete(keyOf(block)); block.setType("minecraft:air");
  for (const it of out) dim.spawnItem(it, at);
  player.onScreenDisplay.setActionBar("§e" + GUNWALL.old);
}
export function startBenches() {
  world.beforeEvents.playerInteractWithBlock.subscribe(e => {
    const { block, player, isFirstEvent } = e;
    if (block.typeId === "wl:workbench") return isFirstEvent && void system.run(() => attempt(() => sitDown(player, block)));
    working.delete(player.id);
    if (!UI[kindOf(block)]) return;
    // a Gunsmithing Bench from before there were walls for it: what is in it falls out, and the wall with it
    if (block.typeId === "wl:gun_bench") { e.cancel = true; if (isFirstEvent) system.run(() => attempt(() => retire(block, player))); return; }
    if (player.isSneaking && kindOf(block) !== "attach_bench" && !player.getComponent("minecraft:equippable").getEquipment("Mainhand")) { e.cancel = true; if (isFirstEvent) system.run(() => openList(block, player).catch(x => console.error("bench: " + x))); return; }
    // a bench from before 0.9 has no slots yet: it is put down anew
    // and one from before 0.9.1 has fewer of them. What lies in it stays
    if (box(block)?.size !== UI[kindOf(block)].size) { e.cancel = true; if (isFirstEvent) system.run(() => attempt(() => { renew(block); player.onScreenDisplay.setActionBar("§eThis bench is up to date now. Open it again"); })); return; }
    if (isFirstEvent) system.runTimeout(() => attempt(() => openBench(block, player)), 2);
  });
  world.afterEvents.blockContainerOpened.subscribe(({ block, openSource }) => { const p = openSource.entity; if (p?.typeId === "minecraft:player") openBench(block, p); });
  world.afterEvents.blockContainerClosed.subscribe(({ block, closeSource }) => { const o = open.get(keyOf(block)); if (!o || !closeSource.entity) return; o.by.delete(closeSource.entity.id); if (!o.by.size) close(o); });
  world.afterEvents.playerInventoryItemChange.subscribe(({ player, slot, itemStack }) => {
    for (const o of open.values()) if (o.by.has(player.id)) o.last = player.id;
    if (itemStack && markOf(itemStack) && ![...open.values()].some(o => far(player, o.block.location) <= NEAR + 2)) attempt(() => inventory(player).setItem(slot));
  });
  // a turret, a trunk or a boat was opened: they are not at the Workbench any more
  world.afterEvents.entityContainerOpened.subscribe(({ openSource }) => working.delete(openSource.entity?.id));
  system.runInterval(() => {
    for (const o of [...open.values()]) attempt(() => {
      if (!o.block.isValid || kindOf(o.block) !== o.kind) return void open.delete(keyOf(o.block));
      for (const id of o.by) { const p = world.getEntity(id); if (!p?.isValid || p.dimension.id !== o.block.dimension.id || far(p, o.block.location) > NEAR) o.by.delete(id); }
      if (!o.by.size) return close(o);
      if (!o.busy) try { tend(o); } catch (e) { console.error("bench: " + e + e.stack); }
    });
    // whatever was taken from a bench is dealt with by now. Nobody keeps a thing that is only shown
    if (system.currentTick % 5 === 0) for (const p of world.getAllPlayers()) attempt(() => tidy(inventory(p)));
    if (system.currentTick % 4 === 0) for (const [id, s] of working) { const p = world.getEntity(id); if (!p?.isValid || p.dimension.id !== s.dim || far(p, s.at) > NEAR) working.delete(id); else look(p, s); }
  });
}

// ---- the Chemistry Station still is a menu ----
export async function openChem(player, block, message = "") {
  const tab = TABS.find(t => t.name === CHEM), form = new ActionFormData().title(tab.name);
  if (!message) player.dimension.playSound("random.potion.brewed", block.center(), { volume: 0.8 });
  form.body("§7You have: " + [...new Set(tab.recipes.flatMap(r => Object.keys(r.cost)))].map(k => `${NAMES[k]} §f${count(player, k)}§7`).join(", ") + (message ? "\n\n" + message : ""));
  for (const r of tab.recipes) form.button(`${canMake(player, r) ? "" : "§8"}${r.label}\n§8${cost(r)}`, r.icon);
  form.button("Close");
  const res = await form.show(player);
  if (res.canceled || res.selection === tab.recipes.length) return;
  const near = attempt(() => block.typeId === "wl:chem" && powered(block) && far(player, block.location) <= NEAR);
  if (!near) return player.onScreenDisplay.setActionBar("§cYou need to be next to a chemistry station with power");
  return openChem(player, block, craft(player, tab.recipes[res.selection]));
}
/** Makes one batch and returns the line to show. */
export function craft(player, r) {
  if (!canMake(player, r)) { player.playSound("random.click", { pitch: 0.6 }); return `§cNot enough. ${made(r)} needs ${cost(r)}`; }
  const good = lucky(player, "save");
  if (!good) for (const [k, n] of Object.entries(r.cost)) take(player, k, n);
  give(player, r.item, r.n);
  gain(player, r.skill, r.xp);
  player.playSound("smithing_table.use");
  return `§aMade ${made(r)}${good ? " and kept the materials" : ""}`;
}
