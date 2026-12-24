import { system, world } from "@minecraft/server";
import { ActionFormData } from "@minecraft/server-ui";
import { BUYS, NAMES, TRADERS } from "./config.js";
import { count, give, take } from "./util.js";

// Traders. Scrap Metal is the money.
const many = (o, n = o.n) => (n > 1 ? n + " " : "") + NAMES[o.item];
const near = (p, e) => { try { return e.isValid && p.dimension.id === e.dimension.id && Math.hypot(p.location.x - e.location.x, p.location.z - e.location.z) < 7; } catch { return false; } };
const ding = (p, good) => p.playSound(good ? "random.orb" : "random.click", { pitch: good ? 1.2 : 0.6 });

/** Both return the line to show. */
export function buy(p, o) {
  if (count(p, "scrap") < o.price) { ding(p, false); return `§cThat costs ${o.price} Scrap Metal`; }
  take(p, "scrap", o.price);
  give(p, o.item, o.n);
  ding(p, true);
  return `§aBought ${many(o)}`;
}
export function sell(p, o) {
  if (count(p, o.item) < o.n) { ding(p, false); return `§cYou need ${many(o)}`; }
  take(p, o.item, o.n);
  give(p, "scrap", o.price);
  ding(p, true);
  return `§aSold ${many(o)} for ${o.price} Scrap Metal`;
}

export async function openTrader(p, e, message = "") {
  const t = TRADERS[e.typeId], form = new ActionFormData().title(t.name).body(`§7"${t.hello}"\n\nYou have §f${count(p, "scrap")} Scrap Metal${message ? "\n\n" + message : ""}`);
  form.button("§2Sell your things", "textures/items/wl/scrap");
  const rich = count(p, "scrap");
  for (const o of t.sells) form.button(`${rich >= o.price ? "" : "§8"}${many(o)}\n§8${o.price} Scrap Metal`, o.icon);
  const res = await form.show(p);
  if (res.canceled || !near(p, e)) return;
  return res.selection === 0 ? openSell(p, e) : openTrader(p, e, buy(p, t.sells[res.selection - 1]));
}
async function openSell(p, e, message = "") {
  const form = new ActionFormData().title("Sell").body(`You have §f${count(p, "scrap")} Scrap Metal${message ? "\n\n" + message : ""}`);
  for (const o of BUYS) form.button(`${count(p, o.item) >= o.n ? "" : "§8"}${many(o)}\n§8for ${o.price} Scrap Metal. You have ${count(p, o.item)}`, o.icon);
  form.button("Back");
  const res = await form.show(p);
  if (res.canceled || !near(p, e)) return;
  return res.selection === BUYS.length ? openTrader(p, e) : openSell(p, e, sell(p, BUYS[res.selection]));
}

const busy = new Map();
export function startTrade() {
  const open = (p, e) => system.run(() => {
    if (system.currentTick - (busy.get(p.id) ?? -9) < 8 || !near(p, e)) return;       // a click can arrive in more than one way
    busy.set(p.id, system.currentTick);
    openTrader(p, e).catch(x => console.error("trade: " + x));
  });
  world.beforeEvents.playerInteractWithEntity.subscribe(e => { if (!TRADERS[e.target.typeId]) return; e.cancel = true; open(e.player, e.target); });
  world.afterEvents.entityHitEntity.subscribe(({ damagingEntity: p, hitEntity: e }) => { if (TRADERS[e?.typeId] && p.typeId === "minecraft:player") open(p, e); });
  world.afterEvents.playerLeave.subscribe(({ playerId }) => busy.delete(playerId));
}
