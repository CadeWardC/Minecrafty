import { InputPermissionCategory, system, world } from "@minecraft/server";
import { SLOW } from "./config.js";
import { aiming } from "./guns.js";

// Slower aiming, for everybody who does not turn it off. No add-on can touch the look sensitivity of a player. What it can do is hold the view still:
// for one tick out of every two while the gun is up at the eye, the look input goes nowhere, so the same move turns that much less.
const PROP = "wl:slow_aim", TOLD = "wl:slow_said", held = new Set();
const slow = p => p.getDynamicProperty(PROP) !== 0;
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
      p.sendMessage(`§7Your view turns ${SLOW.less}% slower while you aim. §e/wl:slow_aim§7 turns that off and on again.`);
    }
    hold(p, !!up && slow(p) && system.currentTick % SLOW.every === 0);
  });
}
/** The command: off, or on again. */
export function switchSlow(p) {
  p.setDynamicProperty(PROP, slow(p) ? 0 : 1);
  p.sendMessage(slow(p) ? `§aSlow aim is on: your view turns ${SLOW.less}% slower while you aim` : "§eSlow aim is off");
}
export function startSlow() {
  system.runInterval(step, 1);
  world.afterEvents.playerLeave.subscribe(({ playerId }) => held.delete(playerId));
  // whoever left, or whose world closed, in the middle of a held tick can look around again
  const again = p => attempt(() => p.inputPermissions.setPermissionCategory(InputPermissionCategory.Camera, true));
  world.afterEvents.playerSpawn.subscribe(({ player }) => { held.delete(player.id); again(player); });
  system.run(() => world.getAllPlayers().forEach(again));
}
