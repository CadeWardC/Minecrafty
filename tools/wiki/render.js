// Pictures of everything with a 3D model, drawn from the Bedrock models. Only needed after a model changed:
//   cd tools/wiki && npm install three playwright && node render.js && python pictures.py      (node render.js crate hunter: only these)
const fs = require("fs"), path = require("path"), http = require("http"), { chromium } = require("playwright");
const RP = path.join(__dirname, "../../Wasteland_Addon/Wasteland_RP/"), OUT = process.env.OUT || path.join(__dirname, "out"); fs.mkdirSync(OUT, { recursive: true });
const three = path.dirname(require.resolve("three")), geos = ["wl_people", "wl_cars", "wl_zombie", "wl_parts", "wl_beasts"].flatMap(f => JSON.parse(fs.readFileSync(`${RP}models/entity/${f}.geo.json`))["minecraft:geometry"]);
const reach = { rightArm: [-78, 4, 0], leftArm: [-88, -4, 0], rightLeg: [18, 0, 0], leftLeg: [-18, 0, 0] }, run = { rightArm: [-100, 0, 0], leftArm: [-60, 0, 0], rightLeg: [38, 0, 0], leftLeg: [-38, 0, 0] }, aim = { rightArm: [-88, -5, 0], leftArm: [-84, 32, 0] }, idle = { rightArm: [-6, 0, 4], leftArm: [6, 0, -4] }, hang = { rightArm: [-20, 0, 8], leftArm: [-12, 0, -8], rightLeg: [12, 0, 0], leftLeg: [-12, 0, 0] };
const car = [-150, 95, -170], man = [-60, 26, -170];
// name, model, texture, pose, camera
const LIST = [...["bike", "ebike", "ecar", "buggy", "muscle", "truck", "van", "armored", "heli", "chopper", "plane", "cargo"].map(k => [k, "wl_" + k, k, {}, car]), ["hunter", "wl_heli", "hunter", {}, [-150, 20, -170]], ["crash_heli", "wl_heli", "crash_heli", {}, car], ["crash_cargo", "wl_cargo", "crash_cargo", {}, car], ["crash_gunship", "wl_chopper", "crash_gunship", {}, car],
  ["walker", "wl_zombie", "walker", reach, man], ["runner", "wl_zombie", "runner", run, man], ["spitter", "wl_zombie", "spitter", hang, man], ["bomber", "wl_bomber", "bomber", hang, man], ["screamer", "wl_zombie", "screamer", { ...hang, head: [-22, 0, 0], rightArm: [10, 0, 38], leftArm: [10, 0, -38] }, man], ["tank", "wl_tank", "tank", hang, man], ["riot", "wl_riot", "riot", { rightArm: [-80, 0, 0], leftArm: [-80, 0, 0], rightLeg: [18, 0, 0], leftLeg: [-18, 0, 0] }, man], ["sleeper", "wl_zombie", "sleeper", { ...reach, head: [24, 0, 6] }, man],
  ["raider", "wl_gunman", "raider", aim, man], ["heavy", "wl_gunman", "heavy", aim, man], ["survivor", "wl_gunman", "survivor_1", aim, man], ["guard", "wl_gunman", "guard", aim, man], ["trader_guns", "wl_person", "trader_guns", idle, man], ["trader_garage", "wl_person", "trader_garage", idle, man], ["trader_doctor", "wl_person", "trader_doctor", idle, man], ["crate", "wl_crate", "crate", {}, [-150, 40, -170]], ["turret", "wl_turret", "parts", {}, car],
  ["dog", "wl_dog", "dog", { body: [90, 0, 0], mane: [90, 0, 0], tail: [55, 0, 0], leg0: [22, 0, 0], leg3: [22, 0, 0], leg1: [-22, 0, 0], leg2: [-22, 0, 0], head: [6, 0, 0] }, [-150, 60, -170]], ["bird", "wl_bird", "bird", { right: [0, 0, 26], left: [0, 0, -26] }, [-130, 70, -170]]]
  .filter(q => process.argv.length < 3 || process.argv.includes(q[0])).map(([name, g, t, pose, cam]) => ({ name, pose, cam, geo: geos.find(x => x.description.identifier === "geometry." + g), tex: "data:image/png;base64," + fs.readFileSync(`${RP}textures/entity/wl/${t}.png`).toString("base64") }));
(async () => {
  const srv = http.createServer((q, s) => { if (q.url === "/") { s.setHeader("content-type", "text/html"); s.end("<body>"); } else { s.setHeader("content-type", "text/javascript"); s.end(fs.readFileSync(path.join(three, path.basename(q.url)))); } }).listen(0), b = await chromium.launch({ args: ["--use-gl=swiftshader", "--enable-unsafe-swiftshader"] }), pg = await b.newPage();
  pg.on("pageerror", e => console.log("ERROR", e.message)); await pg.goto(`http://localhost:${srv.address().port}/`);
  for (const m of LIST) {
    const [url, px] = await pg.evaluate(async m => {
      const T = await import("/three.module.js"), N = 1400, R = window.R ??= new T.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true, alpha: true }), S = new T.Scene(), D = Math.PI / 180; R.setSize(N, N); R.setClearColor(0, 0); R.shadowMap.enabled = true; R.shadowMap.type = T.PCFShadowMap;
      const t = await new T.TextureLoader().loadAsync(m.tex); t.magFilter = t.minFilter = T.NearestFilter; t.generateMipmaps = false; t.colorSpace = T.SRGBColorSpace; const W = m.geo.description.texture_width, H = m.geo.description.texture_height, B = {}, all = new T.Group(); S.add(all);
      for (const b of m.geo.bones) {
        const G = new T.Group(), pv = b.pivot, pp = b.parent ? m.geo.bones.find(x => x.name === b.parent).pivot : [0, 0, 0], r = m.pose[b.name] || [0, 0, 0]; G.position.set(-(pv[0] - pp[0]), pv[1] - pp[1], pv[2] - pp[2]); G.rotation.order = "ZYX"; G.rotation.set(-r[0] * D, -r[1] * D, r[2] * D); B[b.name] = G; (b.parent ? B[b.parent] : all).add(G);
        for (const c of b.cubes || []) {
          const [w, h, d] = c.size, i = c.inflate || 0, geo = new T.BoxGeometry(w + 2 * i, h + 2 * i, d + 2 * i); let f = {};
          if (Array.isArray(c.uv)) { const [u, v] = c.uv; f = { east: [u, v + d, d, h], north: [u + d, v + d, w, h], west: [u + d + w, v + d, d, h], south: [u + 2 * d + w, v + d, w, h], up: [u + d, v, w, d], down: [u + d + w, v, w, d] }; } else for (const k in c.uv) f[k] = [...c.uv[k].uv, ...c.uv[k].uv_size];
          ["west", "east", "up", "down", "south", "north"].forEach((k, n) => { const q = f[k] || [0, 0, 0, 0], x0 = q[0] / W, x1 = (q[0] + q[2]) / W, y0 = 1 - q[1] / H, y1 = 1 - (q[1] + q[3]) / H; [[x0, y0], [x1, y0], [x0, y1], [x1, y1]].forEach((p, j) => geo.attributes.uv.setXY(n * 4 + j, ...p)); });
          const M = new T.Mesh(geo, new T.MeshLambertMaterial({ map: t, alphaTest: .5, side: T.DoubleSide })); M.castShadow = M.receiveShadow = true; M.position.set(-(c.origin[0] + w / 2 - pv[0]), c.origin[1] + h / 2 - pv[1], c.origin[2] + d / 2 - pv[2]); if (c.rotation) { const p = c.pivot || pv, Q = new T.Group(); Q.position.set(-(p[0] - pv[0]), p[1] - pv[1], p[2] - pv[2]); M.position.sub(Q.position); Q.rotation.order = "ZYX"; Q.rotation.set(-c.rotation[0] * D, -c.rotation[1] * D, c.rotation[2] * D); Q.add(M); G.add(Q); } else G.add(M);
        }
      }
      all.updateMatrixWorld(true); const box = new T.Box3().setFromObject(all), mid = box.getCenter(new T.Vector3()), rad = box.getSize(new T.Vector3()).length() / 2;
      S.add(new T.HemisphereLight(0xfff1d6, 0x8a6a4a, 2.1)); const L = new T.DirectionalLight(0xffe6bd, 2.6); L.position.copy(mid).add(new T.Vector3(-.75, 1.5, -.35).multiplyScalar(rad * 2)); L.target.position.copy(mid); L.castShadow = true; L.shadow.mapSize.set(2048, 2048); L.shadow.bias = -.002; L.shadow.normalBias = .3; Object.assign(L.shadow.camera, { left: -rad, right: rad, top: rad, bottom: -rad, near: .1, far: rad * 6 }); S.add(L, L.target);
      const C = new T.OrthographicCamera(-rad, rad, rad, -rad, .1, 4000); C.position.set(...m.cam).multiplyScalar(4).add(mid); C.lookAt(mid); R.render(S, C); return [R.domElement.toDataURL("image/png"), N / (2 * rad)];
    }, m);
    fs.writeFileSync(`${OUT}/${m.name}.png`, Buffer.from(url.split(",")[1], "base64")); console.log(m.name, px.toFixed(2), "pixels to a model pixel"); fs.appendFileSync(`${OUT}/scale.txt`, `${m.name} ${px}\n`);
  }
  await b.close(); srv.close();
})();
