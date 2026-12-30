import { InputPermissionCategory, system, world } from "@minecraft/server";
import { SLOW } from "./config.js";
import { aiming } from "./guns.js";

// Slower aiming, for whoever turns it on. No add-on can touch the look sensitivity of a player. What it can do is hold the view still:
// for one tick out of every two or three while the gun is up at the eye, the look input goes nowhere, so the same move turns that much less.
const PROP = "wl:slow_aim", TOLD = "wl:slow_told", held = new Set();
const level = p => SLOW[p.getDynamicProperty(PROP) ?? 0] ?? SLOW[0];
const attempt = f => { try { return f(); } catch { } };
function hold(p, on) {
  if (held.has(p.id) === on) return;
  if (on) held.add(p.id); else held.delete(p.id);
  attempt(() => p.inputPermissions.setPermissionCategory(InputPermissionCategory.Camera, !on));
}
function step() {
  for (const p of world.getAllPlayers()) attempt(() => {
    const up = aiming(p);
    if (up && !p.getDynamicProperty(TOLD)) {
      p.setDynamicProperty(TOLD, true);
      p.sendMessage("§7Your view turns too fast while you aim? Try §e/wl:slow_aim§7. Again for even slower, once more to turn it off.");
    }
    const every = up ? level(p).every : 0;
    hold(p, !!every && system.currentTick % every === 0);
  });
}
/** The command: the next strength, and off again after the last one. */
export function nextSlow(p) {
  const to = ((p.getDynamicProperty(PROP) ?? 0) + 1) % SLOW.length;
  p.setDynamicProperty(PROP, to);
  p.sendMessage(SLOW[to].every ? `§aSlow aim: your view turns ${SLOW[to].less}% slower while you aim` : "§eSlow aim is off");
}
export function startSlow() {
  system.runInterval(step, 1);
  world.afterEvents.playerLeave.subscribe(({ playerId }) => held.delete(playerId));
  // whoever left, or whose world closed, in the middle of a held tick can look around again
  const again = p => attempt(() => { if (p.getDynamicProperty(PROP) !== undefined) p.inputPermissions.setPermissionCategory(InputPermissionCategory.Camera, true); });
  world.afterEvents.playerSpawn.subscribe(({ player }) => { held.delete(player.id); again(player); });
  system.run(() => world.getAllPlayers().forEach(again));
}
