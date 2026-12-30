// only for the tests "lag" and "worldlag": adds up how long every repeating job and every listener of the scripts takes
import { system, world } from "@minecraft/server";
export const spent = new Map(), worst = new Map();
const name = f => String(f).replace(/\s+/g, " ").slice(0, 90);
const timed = (src, f) => function (...a) { const t = Date.now(); try { return f.apply(this, a); } finally { const d = Date.now() - t; spent.set(src, (spent.get(src) ?? 0) + d); worst.set(src, Math.max(worst.get(src) ?? 0, d)); } };
const proto = Object.getPrototypeOf(system);
for (const k of ["runInterval", "runTimeout", "run"]) { const was = proto[k]; proto[k] = function (f, ...n) { return was.call(this, timed(`${k} ${n[0] ?? ""} ${name(f)}`, f), ...n); }; }
for (const side of ["afterEvents", "beforeEvents"]) for (const k of Object.keys(Object.getOwnPropertyDescriptors(Object.getPrototypeOf(world[side])))) try { const p = Object.getPrototypeOf(world[side][k]), was = p?.subscribe; if (!was || p.wl) continue; p.wl = true; p.subscribe = function (f, o) { const g = timed(`${side}.${k} ${name(f)}`, f); return o === undefined ? was.call(this, g) : was.call(this, g, o); }; } catch {}
globalThis.wlSpent = spent; globalThis.wlWorst = worst;
