"""Draws a small base on electricity for the wiki, from the same shapes and numbers as the packs. Run: python tools/wiki/scene.py"""
import os, sys, math, random
import numpy as np
from PIL import Image
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(H, "../.."); sys.path.insert(0, os.path.join(R, "tools/wasteland"))
import power as P, undead as U
TEX = {k: np.asarray(im.convert("RGB"), float) / 255 for k, im in {**U.textures(), **P.textures()}.items()}
def flat(c, j, seed): r = np.random.default_rng(seed); return np.clip((np.array(c) + r.integers(-j, j + 1, (16, 16, 1))) / 255, 0, 1)
TEX.update(dirt=flat((122, 104, 80), 9, 1), wall=flat((132, 126, 116), 8, 2), glow=np.ones((16, 16, 3)) * (1, .93, .66))
BRIGHT = {"lamp_on", "live", "dial_on", "bank_on", "green"}

class Scene:
    def __init__(self, w, h, scale, yaw, pitch, look):
        self.w, self.h, self.s = w, h, scale; y, p = math.radians(yaw), math.radians(pitch); self.look = np.array(look, float)
        self.right = np.array([math.cos(y), 0, math.sin(y)]); self.fwd = np.array([math.sin(y) * math.cos(p), -math.sin(p), -math.cos(y) * math.cos(p)]); self.up = np.cross(self.right, self.fwd)
        self.col, self.z, self.pos, self.glow = np.zeros((h, w, 3)), np.full((h, w), 1e9), np.zeros((h, w, 3)), np.zeros((h, w), bool); self.norm = np.zeros((h, w, 3)); self.lamps = []
    def box(self, a, b, tex, turn=0, at=(0, 0, 0), matrix=None):
        """A box in pixels, inside of the block at `at`, turned by quarter turns, or with its own matrix (columns) around `at`."""
        a, b = np.array(a, float) / 16, np.array(b, float) / 16
        if matrix is None: c, s = [(1, 0), (0, 1), (-1, 0), (0, -1)][turn % 4]; M = np.array([[c, 0, -s], [0, 1, 0], [s, 0, c]], float); mid = np.array([.5, 0, .5]); off = np.array(at) + mid - M @ mid
        else: M = np.array(matrix, float); off = np.array(at) - M @ np.array([.5, .5, .5])
        cor = np.array([[(a, b)[i >> q & 1][q] for q in range(3)] for i in range(8)]) @ M.T + off - self.look
        sx, sy = self.w / 2 + cor @ self.right * self.s, self.h / 2 - cor @ self.up * self.s
        x0, x1, y0, y1 = max(0, int(sx.min())), min(self.w, int(sx.max()) + 2), max(0, int(sy.min())), min(self.h, int(sy.max()) + 2)
        if x0 >= x1 or y0 >= y1: return
        X, Y = np.meshgrid(np.arange(x0, x1) + .5, np.arange(y0, y1) + .5); o = self.look + ((X - self.w / 2) / self.s)[..., None] * self.right - ((Y - self.h / 2) / self.s)[..., None] * self.up - self.fwd * 60
        I = np.linalg.inv(M); lo = (o - off) @ I.T; d = I @ self.fwd; d = np.where(abs(d) < 1e-9, 1e-9, d); t1, t2 = (a - lo) / d, (b - lo) / d; near = np.minimum(t1, t2); tn = near.max(-1); hit = (tn <= np.maximum(t1, t2).min(-1)) & (tn < self.z[y0:y1, x0:x1])
        ax = near.argmax(-1); q = lo + d * tn[..., None]; u = np.where(ax == 0, q[..., 2] - a[2], q[..., 0] - a[0]); v = np.where(ax == 1, q[..., 2] - a[2], b[1] - q[..., 1]); img = TEX[tex]
        c = img[(np.clip(v, 0, .999) * 16).astype(int) % 16, (np.clip(u, 0, .999) * 16).astype(int) % 16]; n = np.zeros(q.shape); [n.__setitem__((ax == i, i), -np.sign(d[i])) for i in range(3)]; n = n @ I; n /= np.linalg.norm(n, axis=-1, keepdims=True) + 1e-9
        for arr, val in ((self.col, c), (self.z, tn), (self.pos, o + self.fwd * tn[..., None]), (self.norm, n), (self.glow, np.full(tn.shape, tex in BRIGHT))): arr[y0:y1, x0:x1][hit] = val[hit]
    def device(self, k, x, y, z, turn=0, on=True):
        for a, b, t in (P.machine(k, on) if k in P.MACHINES else U.SHAPES[k]): self.box(a, b, t, turn, (x, y, z))
        for s, n in zip(range(4), (0, 0, 1, 2) if k in P.SORTS else ()):                        # a sorter with one way out and one for the rest
            for a, b, t in P.port(s, n): self.box(a, b, t, turn, (x, y, z))
        if k == "lamp" and on: self.lamps.append((x + .5, y + .5, z + .5, 5.5))
    def turret(self, x, y, z, turn):
        self.box((1, 0, 1), (15, 14, 15), "crate", 0, (x, y, z))
        for a, b, t in U.TURRET_HEAD: self.box((a[0], a[1] + 14, a[2]), (b[0], b[1] + 14, b[2]), t, turn, (x, y, z))
    def cable(self, k1, a, k2, b):
        hook = lambda k: P.TURRET["hook"] if k == "turret" else P.MACHINES[k]["power"]["hook"]
        A, B = (np.array([q[0] + .5, q[1] + hook(k), q[2] + .5]) for k, q in ((k1, a), (k2, b))); d = B - A; l = sorted(abs(d[[0, 2]])); sag = (l[1] + .4 * l[0]) * P.SAG; n = P.PARTS
        for i in range(n):
            v = d / n + [0, P.SLOPE[i] * sag, 0]; m = A + d * (2 * i + 1) / (2 * n) - [0, P.DROP[i] * sag, 0]; ax = abs(d).argmax(); X, Y = {2: ((1, 0, 0), (0, 1, 0)), 0: ((0, 0, -1), (0, 1, 0)), 1: ((1, 0, 0), (0, 0, -1))}[ax]
            self.box(*P.CABLE[0], matrix=np.array([X, Y, v]).T, at=m)
    def picture(self, sky, sun, ambient):
        L = np.array([-.5, .75, .45]); L /= np.linalg.norm(L); shade = ambient + sun * np.clip(self.norm @ L, 0, 1) + .06 * self.norm[..., 1]; out = self.col * shade[..., None] * np.array([.86, .92, 1.12])
        for x, y, z, r in self.lamps:
            v = np.array([x, y, z]) - self.pos; far = np.linalg.norm(v, axis=-1); k = np.clip(1 - far / r, 0, 1) ** 1.4 * np.clip((v * self.norm).sum(-1) / (far + 1e-6) * .7 + .45, 0, 1); out += self.col * k[..., None] * np.array([1.25, .98, .6])
        out[self.glow] = self.col[self.glow] * 1.05; a = self.z < 1e8
        return Image.fromarray(np.dstack([np.clip(out, 0, 1) * 255, a * 255]).astype("uint8"), "RGBA")

def base():
    s = Scene(2400, 1640, 132, 38, 30, (4.8, .9, 3.6)); r = random.Random(2)
    for x in range(-1, 12):
        for z in range(-1, 10): s.box((0, -8 if (x + z) % 7 else -9, 0), (16, 0, 16), "dirt", r.randrange(4), (x, 0, z))
    for z in range(0, 5):                                                                  # a little house with a roof full of panels
        for x in range(0, 5):
            for y in range(3):
                if (x in (0, 4) or z in (0, 4)) and not (z == 4 and x == 2 and y < 2) and not (x == 4 and z == 2 and y == 1): s.box((0, 0, 0), (16, 16, 16), "wall", 0, (x, y, z))
            s.box((0, 0, 0), (16, 8, 16), "barricade_wood", 0, (x, 3, z))
    for x in (1, 2, 3): s.device("solar", x, 3.5, 1); s.device("solar", x, 3.5, 2)
    s.device("lamp", 2, 2, 5)
    s.device("generator", 8, 0, 4, 2); s.device("bank", 6, 0, 3)
    for y in range(3): s.device("pole", 8, y, 1); s.device("pole", 8, y, 6)
    s.device("switch", 6, 0, 5, 2)
    for x in range(1, 11): s.device("fence", x, 0, 8)
    s.turret(10, 0, 5, 2); s.device("lamp", 10, 0, 2); s.device("spotlight", 4, 3.5, 4, 2); s.lamps.append((4.5, 1, 8.5, 4.5))
    for q in (("solar", (3, 3.5, 2), "bank", (6, 0, 3)), ("generator", (8, 0, 4), "pole", (8, 2, 6)), ("bank", (6, 0, 3), "pole", (8, 2, 1)), ("pole", (8, 2, 1), "pole", (8, 2, 6)), ("pole", (8, 2, 6), "switch", (6, 0, 5)), ("switch", (6, 0, 5), "fence", (5, 0, 8)), ("pole", (8, 2, 6), "turret", (10, 0, 5)), ("pole", (8, 2, 1), "lamp", (10, 0, 2)), ("bank", (6, 0, 3), "spotlight", (4, 3.5, 4)), ("spotlight", (4, 3.5, 4), "lamp", (2, 2, 5))): s.cable(*q)
    im = s.picture(None, .5, .34); return im.crop(im.getbbox()).resize([q // 2 for q in im.crop(im.getbbox()).size], Image.LANCZOS)
def pump():
    s = Scene(1500, 1200, 170, 35, 18, (.5, 2, 2.6)); s.device("oil_pump", 0, 0, 0, 2); J = P.JACK; a = math.radians(8); c, q = math.cos(a), math.sin(a); mid = (.5, J["up"], J["away"] + .5)
    for k, l in P.JACKS.items():
        for lo, hi, t in l:
            if k == "beam": s.box(tuple(8 + v for v in lo), tuple(8 + v for v in hi), t, matrix=[[-1, 0, 0], [0, c, q], [0, q, -c]], at=mid)
            else: up = {"rod": J["head"], "arm": J["tail"]}.get(k, 0) / 16 * q; s.box((lo[0] + 8, lo[1], lo[2] + 8), (hi[0] + 8, hi[1], hi[2] + 8), t, 2, (0, J["up"] + up, J["away"]))
    s.box((-2, 0, -2), (18, 12, 18), "plate", 0, (0, 0, 2 * J["away"])); im = s.picture(None, .62, .55); return im.crop(im.getbbox())
def one(k):
    if k == "oil_pump": return pump()
    s = Scene(640, 960, 330, 35, 28, (.5, .45, .5)); s.device(k, 0, 0, 0, 2, k != "gate"); s.lamps = []; im = s.picture(None, .62, .55); return im.crop(im.getbbox())
if __name__ == "__main__":
    OUT = os.path.join(R, "docs/wiki/img"); base().save(f"{OUT}/power.webp", quality=88, method=6)
    for k in P.MACHINES: im = one(k); im.thumbnail((360, 360), Image.LANCZOS); im.save(f"{OUT}/{k}.webp", quality=88, method=6)
