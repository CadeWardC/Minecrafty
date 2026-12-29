
// ---- what came with 0.14 ----
import { roped } from "./rope.js";
const vel = (a, b) => Math.hypot(a.x - b.x, a.z - b.z), gap = (a, b) => Math.hypot(a.x - b.x, a.y - b.y, a.z - b.z), f2 = n => n.toFixed(2);
const spot3 = l => `${f2(l.x)} ${f2(l.y)} ${f2(l.z)}`;
const NEW = {
  async rope() {
    const { d, p, clean, tough, spawn, until } = await yard(); tough(); const line = () => d.getEntities({ type: "wl:rope" });
    let z = await spawn("roper", 0.5, 150, 12.5); hunt(z, 2000); let t = await until(200, () => roped(p)); const b0 = p.location, z0 = z.location; ok(t && line().length === 1, `roped after ${t} s, at ${spot3(p.location)}`);
    await W(40); L("  --   after 2 s pulled", f2(vel(b0, p.location))); await W(60); const m = vel(b0, p.location); ok(m > 2 && m < 8, "slowly pulled in: " + f2(m) + " blocks in 5 s"); ok(vel(z0, z.location) < 0.6, "it stands still meanwhile " + f2(vel(z0, z.location)));
    L("  --   rope", spot3(line()[0].location), line()[0].getProperty("wl:far"), line()[0].getProperty("wl:rise"), line()[0].getRotation().y);
    t = await until(300, () => !roped(p)); await W(2); ok(t && gap(p.location, z.location) < 3.2 && !line().length, "it lets go right in front of it: " + f2(gap(p.location, z.location))); await clean();
    tough(); z = await spawn("roper", 0.5, 150, 10.5); hunt(z, 2000); await until(200, () => roped(p)); p.moveRelative(0, -1, 1); await W(40); const run = gap(p.location, z.location); ok(roped(p) && run < 11.8, "running for 2 s gets nobody away: " + f2(run)); p.stopMoving();
    d.runCommand("fill -8 150 6 8 154 6 obsidian"); t = await until(60, () => !roped(p)); ok(t, "a wall in between cuts it"); await clean();
    tough(); z = await spawn("roper", 0.5, 150, 9.5); hunt(z, 2000); await until(200, () => roped(p)); const y = await spawn("roper", 4.5, 150, 9.5); hunt(y, 2000); await W(60); ok(line().length === 1, "never two ropes around one player"); y.remove(); z.applyDamage(500); await W(4); ok(!roped(p) && !line().length, "dead Roper, no rope"); await clean();
    tough(); z = await spawn("roper", 0.5, 150, 9.5); hunt(z, 2000); await until(200, () => roped(p)); shock(z); await W(4); ok(!roped(p), "shock rounds make it let go"); await clean();
    tough(); d.runCommand("fill -8 150 4 8 150 20 stone"); z = await spawn("roper", 0.5, 151, 11.5); hunt(z, 2000); await until(200, () => roped(p)); await until(300, () => !roped(p)); ok(p.location.y > 150.9 && p.location.z > 4, "pulled up a step: " + spot3(p.location)); await clean();
  },
  async swim() {
    const { d, p, clean, tough, spawn, until } = await yard(); const pool = () => { d.runCommand("fill -20 138 -20 20 149 20 stone"); d.runCommand("fill -15 139 -15 15 149 15 water"); }; pool(); await W(5);
    const hold = (x, y, z) => { tough(); p.addEffect("water_breathing", 9999, { showParticles: false }); p.teleport({ x, y, z }); }, wipe = async () => { for (const e of d.getEntities()) if (e.typeId !== "minecraft:player") e.remove(); await W(3); };
    for (const k of ["walker", "runner", "tank", "spitter"]) { hold(0.5, 147, -12.5); await W(3); const z = await spawn(k, 0.5, 147, 10.5); hunt(z, 3000); for (let i = 0; i < 25; i++) { hold(0.5, 147, -12.5); await W(1); } const a = z.location; for (let i = 0; i < 40; i++) { hold(0.5, 147, -12.5); await W(1); } const v = vel(a, z.location) / 2; ok(v > 3.8 && v < 5.5, `${k} swims at ${f2(v)} blocks a second, a player 5.6. ${spot3(z.location)}`);
      if (k !== "spitter") { const t = await until(200, () => { hold(0.5, 147, -12.5); return gap(z.location, p.location) < 2.2; }); ok(t, k + " gets there: " + spot3(z.location)); } await wipe(); }
    hold(8.5, 139.2, 0.5); await W(3); let z = await spawn("walker", -8.5, 148, 0.5); hunt(z, 3000); let t = await until(300, () => { hold(8.5, 139.2, 0.5); return gap(z.location, p.location) < 2.2; }); ok(t, "dives down to the bottom: " + spot3(z.location)); t = await until(300, () => { hold(-8.5, 148.3, 0.5); return gap(z.location, p.location) < 2.2; }); ok(t, "and up again: " + spot3(z.location)); await wipe();
    hold(17.5, 150, 0.5); await W(3); z = await spawn("walker", 0.5, 147, 0.5); hunt(z, 3000); t = await until(400, () => { hold(17.5, 150, 0.5); return z.location.x > 15.9; }); ok(t && z.location.y >= 149.9, "climbs out on land: " + spot3(z.location)); await wipe();
    hold(17.5, 150, 0.5); await W(3); z = await spawn("walker", 0.5, 145, 0.5); t = await until(400, () => { hold(17.5, 150, 0.5); return z.location.x > 15.9; }); L("  --   one that has seen nobody yet:", t, spot3(z.location)); await wipe();
    await clean(); d.runCommand("fill -15 150 -15 15 150 15 water"); hold(0.5, 150, -12.5); z = await spawn("walker", 0.5, 150, 10.5); hunt(z, 3000); await W(20); const a = z.location; await W(40); const v = vel(a, z.location) / 2; ok(v > 1.8 && v < 3.5, "in shallow water " + f2(v) + " blocks a second"); await clean();
  },
};
