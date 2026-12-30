"""Zombies and defenses, shared by both editions: numbers, skins, block shapes and sounds."""
import random
import numpy as np
from PIL import Image, ImageDraw
import power as P

# weight = how often out of 1000: the stronger, the rarer. dig = damage to a block per hit (2 hits a second)
def Z(name, weight, hp, speed, damage, scale, dig, loot): return dict(name=name, weight=weight, hp=hp, speed=speed, damage=damage, scale=scale, dig=dig, loot=loot)
MOBS = {
    "walker":   Z("Walker", 585, 20, .23, 3, 1, 1, [("rotten_flesh", 70, 1, 2), ("scrap", 35, 1, 2)]),
    "runner":   Z("Runner", 140, 14, .36, 3, .95, 1, [("rotten_flesh", 50, 1, 1), ("scrap", 50, 1, 2)]),
    "spitter":  Z("Spitter", 60, 18, .22, 2, 1.1, 1, [("bone_meal", 80, 2, 4), ("scrap", 50, 1, 3), ("acid", 70, 1, 2)]),
    "bomber":   Z("Bomber", 50, 12, .27, 2, 1.15, 1, [("gunpowder", 100, 2, 4)]),
    "screamer": Z("Screamer", 35, 16, .25, 2, 1.05, 1, [("redstone", 80, 2, 4), ("scrap", 80, 2, 4)]),
    "riot":     Z("Riot Zombie", 35, 34, .22, 4, 1.05, 2, [("plastic", 100, 2, 4), ("scrap", 60, 1, 3), ("ammo_shell", 25, 2, 5)]),
    "roper":    Z("Roper", 35, 30, .22, 3, 1.05, 1, [("rope", 60, 1, 2), ("scrap", 60, 1, 3), ("rotten_flesh", 50, 1, 2)]),
    "sleeper":  Z("Sleepwalker", 45, 26, .13, 5, 1, 1, [("rotten_flesh", 60, 1, 2), ("painkillers", 20, 1, 1), ("scrap", 40, 1, 2)]),
    "tank":     Z("Tank", 15, 200, .25, 12, 1.6, 8, [("scrap", 100, 8, 12), ("steel", 100, 4, 8)]),
}
assert sum(m["weight"] for m in MOBS.values()) == 1000
SHIELD = dict(front=85, stun=5)                          # a riot shield stops bullets that come from this many degrees around the front, unless something stuns it (slowness, strength - 1)
AWAKE = dict(speed=.33, near=16)                          # a sleepwalker that a light hits, or that gets hurt
SPIT = dict(low=4, high=22, wait=9, damage=2)            # distances in blocks, waits in half seconds
ROCK = dict(low=7, high=24, wait=14, damage=8, dig=16)
BLAST = dict(near=10, far=5, mobs=24, dig=14)
SCREAM = dict(range=20, windup=5, wait=80, calls=6)
# a rope: thrown from `low` to `high` blocks, gets `reel` shorter every tick, and pulls with `pull` blocks a tick (`hard` when somebody runs). It lets go after `hold` ticks, `lost` ticks without seeing them, or a shock, and `wait` half seconds pass before the next one
ROPE = dict(low=4, high=16, wait=12, reel=.055, pull=.24, hard=.42, hold=240, lost=20, near=2.4, windup=8, far=30)
# in water everything undead swims, up, down and out again. Blocks a tick: a player who swims fast makes .28
SWIM = dict(speed=.25, fast=.265, slow=.22, wade=.13)          # wade: where the water is too shallow to swim
HORDE = dict(low=600, high=1200, size=(10, 18), distance=40, share=4, friend=5, near=96)      # seconds between hordes. One horde for every 4 players online, and `friend` more zombies for everybody else within `near` blocks
# by day only a few wander about, out of sight: every so many seconds one or two near everybody who has fewer than `most` within `near` blocks
DAY = dict(every=40, size=(1, 2), most=4, near=56, distance=34)
# after dark, in game ticks: faster (percent), from how many blocks they notice you by day and at night (Bedrock removes monsters 44 blocks away with a simulation distance of 4), bigger hordes (percent), more of the special kinds (the first `kinds` of 1000 walkers are left out), more Scavenging XP
NIGHT = dict(dusk=12000, start=13000, end=23000, speed=20, sight=(28, 48), horde=40, kinds=250, xp=2)
LIMIT = dict(near=60, all=250)                            # hordes, screamers and ruins add no more zombies than this around one player and in the world
CHASE = 90                                                # half seconds a zombie keeps after you once it loses sight
# hits a block takes: soft = glass, leaves and wool, wood = also dirt and sand, hard = metal and deepslate, anything else is stone
TOUGH = dict(soft=4, wood=12, stone=24, hard=48)

# ---- defenses: key -> name, health, tooltip. Barricade and turret health is in zombie hits, traps count uses ----
DEVICES = {
    "barricade_wood":  dict(name="Wooden Barricade", hp=60, floor=False, java="mangrove_roots", tip="Slows zombies down. Fix it with a Repair Kit"),
    "barricade_steel": dict(name="Steel Barricade", hp=240, floor=False, java="waxed_copper_grate", tip="Four times as tough as wood"),
    "spikes":          dict(name="Spike Trap", hp=120, floor=True, java="gray_carpet", tip="Hurts zombies that walk over it"),
    "wire":            dict(name="Barbed Wire", hp=160, floor=True, java="gray_carpet", tip="Slows and cuts zombies. Nothing they do can break it"),
    "mine":            dict(name="Land Mine", hp=1, floor=True, java="gray_carpet", tip="Blows up once under a zombie. Leaves blocks alone"),
    "turret":          dict(name="Auto Turret", hp=100, floor=False, java="barrel", tip="Shoots zombies. Needs 20 W: run a cable to it. Open it and put in Pistol Ammo"),
}
DEVICES.update(P.MACHINES)              # generators, lamps and so on
TRAP = dict(spikes=4, wire=1, mine=30)
TURRET = dict(damage=6, range=24)                 # four shots a second. Only with power, see power.py

# ---------------------------------------------------------------- skins, classic 64x32 layout (also what Java armour uses)
PARTS = dict(head=(0, 0, 8, 8, 8), body=(16, 16, 8, 12, 4), arm=(40, 16, 4, 12, 4), leg=(0, 16, 4, 12, 4))   # corner, width, height, depth
def faces(p):
    u, v, w, h, d = PARTS[p]
    return dict(top=(u+d, v, w, d), bottom=(u+d+w, v, w, d), right=(u, v+d, d, h), front=(u+d, v+d, w, h), left=(u+d+w, v+d, d, h), back=(u+2*d+w, v+d, w, h))
def skin(k):
    r = random.Random(k); im = Image.new("RGBA", (64, 32)); px = im.load()
    C = dict(walker=((104, 134, 84), (72, 92, 108), (62, 60, 78)), runner=((150, 128, 112), (150, 40, 36), (44, 46, 54)), spitter=((132, 172, 70), (92, 104, 50), (70, 72, 46)), bomber=((172, 128, 96), (190, 96, 34), (84, 62, 46)),
             screamer=((206, 200, 196), (220, 214, 206), (188, 182, 176)), riot=((118, 140, 104), (34, 40, 52), (28, 32, 42)), sleeper=((168, 176, 160), (116, 140, 186), (104, 126, 170)), tank=((150, 104, 92), (140, 94, 84), (54, 66, 92)), roper=((128, 140, 104), (112, 78, 48), (58, 66, 88)))[k]
    def fill(p, f, y0, y1, c, j=9):
        u, v, w, h = faces(p)[f]
        for y in range(y0, min(y1, h)):
            for x in range(w): n = r.randint(-j, j) - (6 if y == h - 1 else 0); px[u+x, v+y] = tuple(max(0, min(255, q + n)) for q in c) + (255,)
    def dot(p, f, x, y, c): u, v, w, h = faces(p)[f]; px[u+x, v+y] = c + (255,)
    dim = lambda c, s: tuple(int(q * s) for q in c)
    for p, c in (("head", C[0]), ("body", C[1]), ("arm", C[0]), ("leg", C[2])):
        for f in faces(p): fill(p, f, 0, 99, dim(c, .8 if f in ("bottom", "back") else 1))
    side = ("front", "back", "left", "right")
    if k in ("walker", "runner", "bomber", "riot", "sleeper", "roper"):                                  # sleeves
        for f in side: fill("arm", f, 0, 9 if k in ("runner", "riot", "sleeper", "roper") else 5, C[1])
        fill("arm", "top", 0, 4, C[1])
    for f in side: fill("leg", f, 10, 12, (40, 36, 36))
    # face: sunken eyes, open mouth
    eye = dict(walker=(20, 20, 22), runner=(232, 50, 40), spitter=(240, 240, 120), bomber=(255, 190, 60), screamer=(16, 14, 16), riot=(240, 90, 50), sleeper=(120, 128, 114), tank=(232, 210, 120), roper=(250, 200, 90))[k]
    for x in (1, 2, 5, 6): dot("head", "front", x, 3, dim(C[0], .55)); dot("head", "front", x, 4, eye)
    for x in range(2, 6): dot("head", "front", x, 6, (70, 18, 20))
    if k == "runner":
        for f in side: fill("head", f, 0, 2 if f == "front" else 8, dim(C[1], .85))      # hood
        fill("head", "top", 0, 8, dim(C[1], .85))
        for y in range(12): dot("body", "front", 4, y, (214, 210, 200))
    if k == "spitter":
        for y in (5, 6, 7):
            for x in range(2, 6): dot("head", "front", x, y, (190, 240, 60) if (x + y) % 2 else (120, 180, 30))
        for y in range(9): dot("body", "front", 2 + (y * 3) % 5, y, (190, 240, 60))
    if k == "bomber":
        for f in ("front", "back"):
            for y in (2, 3, 8, 9): 
                for x in range(8): dot("body", f, x, y, (236, 200, 60) if (x + y) % 4 < 2 else (34, 32, 32))
        for x, y in ((2, 5), (5, 6), (3, 6), (4, 5)): dot("body", "front", x, y, (255, 90, 40))
    if k == "screamer":
        for f in ("back", "left", "right"): fill("head", f, 0, 8, (40, 34, 34))
        fill("head", "top", 0, 8, (40, 34, 34)); fill("head", "front", 0, 2, (40, 34, 34))
        for y in (5, 6, 7):
            for x in range(2, 6): dot("head", "front", x, y, (60, 8, 12))
        for x, y in ((1, 5), (6, 5), (1, 6), (6, 6)): dot("head", "front", x, y, (120, 20, 24))
        for x in range(8): dot("body", "front", x, 9 + x % 3, (120, 24, 26))
    if k == "tank":
        for f in ("front", "back"):
            for x in (3, 4): 
                for y in range(1, 11): dot("body", f, x, y, dim(C[1], .7))
            for y in (4, 7): 
                for x in range(8): dot("body", f, x, y, dim(C[1], .74))
        for f in side:
            for x, y in ((1, 2), (2, 3), (1, 6), (2, 7), (1, 8)): dot("arm", f, x, y, (178, 60, 56))
    if k == "riot":                                                          # helmet with a visor, vest
        for f in side: fill("head", f, 0, 3 if f == "front" else 6, (30, 34, 44))
        fill("head", "top", 0, 8, (30, 34, 44))
        for x in range(8): dot("head", "front", x, 3, (120, 160, 190)); dot("body", "front", x, 3, (206, 210, 216)); dot("body", "back", x, 3, (206, 210, 216))
        for f in side: fill("body", f, 9, 10, (70, 62, 44)); fill("leg", f, 5, 7, (52, 58, 70))
    if k == "sleeper":                                                       # pajamas, eyes shut
        for f in side:
            for y in range(12):
                for x in range(1, 8 if f in ("front", "back") else 4, 2): dot("body", f, x, y, (206, 214, 230)); (dot("leg", f, x, y, (188, 198, 220)) if x < 4 and y < 10 else None)
            for y in range(9):
                for x in (1, 3): dot("arm", f, x, y, (206, 214, 230))
        for x in range(2, 6): dot("head", "front", x, 6, dim(C[0], .7))
    if k == "roper":                                                         # a coil of rope over the shoulder, a cap, gloves
        rope, dark = (206, 172, 112), (150, 118, 70)
        for f, m in (("front", 0), ("back", 7)):
            for x in range(8):
                y = abs(x - m) + 1
                for i in range(3): dot("body", f, x, min(11, y + i), dark if (x + i) % 3 == 0 else rope)
        for f in side: fill("body", f, 10, 12, rope); fill("arm", f, 9, 12, (72, 52, 34)); fill("head", f, 0, 2 if f == "front" else 3, (60, 64, 76))
        for f in side:
            for x in range(0, 8 if f in ("front", "back") else 4, 2): dot("body", f, x, 11, dark)
        fill("head", "top", 0, 8, (60, 64, 76))
    if k == "walker":
        for x, y in ((2, 4), (3, 5), (3, 4), (6, 8), (5, 9)): dot("body", "front", x, y, (110, 26, 26))
    return im

# ---------------------------------------------------------------- defense textures and shapes (from, to, texture)
def textures():
    rnd = random.Random(5); out = {}
    def base(c, j=6):
        im = Image.new("RGBA", (16, 16)); p = im.load()
        for x in range(16):
            for y in range(16): p[x, y] = tuple(max(0, min(255, q + rnd.randint(-j, j))) for q in c) + (255,)
        return im, ImageDraw.Draw(im)
    R = lambda d, a, b, c, e, col: d.rectangle((a, b, c, e), fill=col + (255,))
    im, d = base((138, 98, 58))
    for x in (3, 7, 11, 15): R(d, x, 0, x, 15, (72, 48, 28))
    for y in (2, 11): R(d, 0, y, 15, y + 2, (112, 76, 44)); R(d, 0, y, 15, y, (164, 120, 76)); R(d, 0, y + 3, 15, y + 3, (60, 40, 24))
    for x in (1, 5, 9, 13): R(d, x, 3, x, 3, (190, 196, 206)); R(d, x, 12, x, 12, (190, 196, 206))
    out["barricade_wood"] = im
    im, d = base((108, 118, 132)); R(d, 0, 0, 15, 0, (190, 200, 212)); R(d, 0, 15, 15, 15, (52, 58, 68)); R(d, 0, 0, 0, 15, (150, 160, 176)); R(d, 15, 0, 15, 15, (62, 70, 82))
    R(d, 2, 7, 13, 8, (62, 70, 82)); R(d, 2, 9, 13, 9, (160, 170, 184))
    for x in (2, 13):
        for y in (2, 13): R(d, x, y, x, y, (222, 230, 240)); R(d, x, y + 1, x, y + 1, (52, 58, 68))
    for x, y in ((5, 4), (6, 4), (10, 12), (9, 5)): R(d, x, y, x, y, (150, 90, 54))
    out["barricade_steel"] = im
    im, d = base((70, 74, 84)); R(d, 0, 0, 15, 0, (108, 114, 126)); R(d, 0, 15, 15, 15, (40, 42, 50)); out["dark"] = im
    im, d = base((132, 162, 184), 5); R(d, 0, 0, 15, 5, (176, 204, 222)); d.line((2, 14, 9, 7), fill=(206, 226, 238, 255)); d.line((5, 14, 12, 7), fill=(206, 226, 238, 255)); R(d, 1, 8, 14, 10, (38, 44, 56)); R(d, 3, 9, 12, 9, (222, 226, 232)); out["riot"] = im
    im, d = base((176, 186, 200)); R(d, 0, 0, 15, 0, (226, 234, 244)); out["shiny"] = im
    im, d = base((176, 40, 34)); R(d, 0, 0, 15, 0, (226, 96, 80)); out["red"] = im
    im, d = base((108, 90, 64)); out["ground"] = im
    im, d = base((92, 104, 84)); R(d, 0, 0, 15, 0, (150, 164, 136)); R(d, 0, 15, 15, 15, (48, 56, 44)); R(d, 2, 4, 13, 12, (72, 82, 66)); R(d, 4, 6, 11, 6, (206, 170, 70)); R(d, 4, 8, 11, 8, (206, 170, 70)); R(d, 4, 10, 11, 10, (206, 170, 70)); out["crate"] = im
    im = Image.new("RGBA", (16, 16)); p = im.load()                           # twisted rope
    for x in range(16):
        for y in range(16): p[x, y] = ((150, 118, 70), (206, 172, 112), (190, 156, 98), (222, 192, 134))[(x + y) % 4] + (255,)
    out["rope"] = im
    return out
def crack(n):
    """Cracks growing out from the middle. n = 0 to 9."""
    r = random.Random(11); im = Image.new("RGBA", (16, 16)); 
    for arm in range(7):
        x, y, a = 7.5, 7.5, arm * .9 + r.random() * .6
        for s in range(12):
            a += r.uniform(-.7, .7); x += np.cos(a) * .9; y += np.sin(a) * .9; keep = s < 2 + n * 1.1 and arm < 3 + n / 2
            if keep and 0 <= x < 16 and 0 <= y < 16:
                im.putpixel((int(x), int(y)), (22, 18, 16, 255))
                if x + 1 < 16 and im.getpixel((int(x) + 1, int(y)))[3] == 0 and n > 5: im.putpixel((int(x) + 1, int(y)), (46, 38, 34, 255))
    return im
FULL = ((0, 0, 0), (16, 16, 16))
SHAPES = {
    "barricade_wood": [(*FULL, "barricade_wood")], "barricade_steel": [(*FULL, "barricade_steel")],
    "spikes": [((0, 0, 0), (16, 1.3, 16), "dark")] + [((x, 1.3, z), (x + 1.4, 7 + (x * 3 + z) % 3, z + 1.4), "shiny") for x in (1.5, 5.3, 9.3, 13.1) for z in (1.5, 5.3, 9.3, 13.1)],
    "wire": [((0, 0, 0), (16, 1.2, 16), "ground")] + [((0, y, z), (16, y + .6, z + .6), "shiny") for y, z in ((4, 2), (9, 4), (5, 8), (10, 11), (4, 13.4))] + [((x, y, 0), (x + .6, y + .6, 16), "dark") for x, y in ((2, 7), (6, 3.4), (9.4, 10.6), (13.4, 6))]
            + [((x, 1, z), (x + 1, 12, z + 1), "dark") for x, z in ((0, 0), (15, 0), (0, 15), (15, 15))],
    "mine": [((0, 0, 0), (16, 1.2, 16), "ground"), ((3, 1.2, 3), (13, 2.6, 13), "dark"), ((6, 2.6, 6), (10, 3.6, 10), "red")],
    "turret": [(*FULL, "crate")],
}
SHAPES.update(P.SHAPES)
# the part of the turret that turns: gun pointing at low z, turning around the middle, standing on y 0
# a riot shield, held upright: in pixels around the hand
RIOT_SHIELD = [((0, -9, 7), (16, 15, 8.4), "riot"), ((-.6, -9.6, 6.8), (16.6, -8.4, 8.6), "dark"), ((-.6, 14.4, 6.8), (16.6, 15.6, 8.6), "dark"), ((-.6, -9, 6.7), (.6, 15, 8.7), "dark"), ((15.4, -9, 6.7), (16.6, 15, 8.7), "dark")]
TURRET_HEAD = [((6, 0, 6), (10, 3, 10), "dark"), ((4.5, 3, 4), (11.5, 9, 13), "crate"), ((6, 5, -6), (7.4, 6.4, 4), "shiny"), ((8.6, 5, -6), (10, 6.4, 4), "shiny"), ((7.2, 9, 6), (8.8, 10.4, 8), "red")]
def icon(k):
    """Flat 16x16 picture for Bedrock menus and the turret item."""
    t = {**textures(), **P.textures()}
    if k.startswith("barricade"): return t[k]
    boxes = SHAPES[k] if k != "turret" else [((3, 0, 3), (13, 5, 13), "crate")] + [((a[0], a[1] + 5, a[2]), (b[0], b[1] + 5, b[2]), c) for a, b, c in TURRET_HEAD]
    im = Image.new("RGBA", (16, 16)); p = im.load()
    if k in P.MACHINES:                                                      # these have a front
        for a, b, c in sorted(SHAPES[k], key=lambda q: -q[0][2]):
            for x in range(max(0, round(a[0])), min(16, max(round(b[0]), round(a[0]) + 1))):
                for y in range(max(0, round(a[1])), min(16, max(round(b[1]), round(a[1]) + 1))): p[x, 15 - y] = t[c].getpixel((x, y))
        return im
    for a, b, c in sorted(boxes, key=lambda q: q[0][0]):                     # seen from the side
        col = t[c]
        for z in range(max(0, round(a[2])), min(16, max(round(b[2]), round(a[2]) + 1))):
            for y in range(max(0, round(a[1])), min(16, max(round(b[1]), round(a[1]) + 1))): p[z, 13 - y if y < 14 else 0] = col.getpixel((z, y))
    return im

# ---------------------------------------------------------------- sounds
def siren():
    """Up and down, twice."""
    from guns import SR
    n = int(SR * 2.4); t = np.arange(n) / SR; p = np.cumsum(620 + 340 * np.sin(2 * np.pi * t / 1.2 - np.pi / 2)) / SR * 2 * np.pi
    x = np.tanh((np.sin(p) + .5 * np.sin(2 * p) + .35 * np.sin(3 * p)) * 1.4) * np.minimum(1, t / .05) * np.minimum(1, (2.4 - t) / .2); return x / np.abs(x).max() * .7
def sounds():
    from guns import SR, lp, shot
    def voice(seed, length, f, rough, air, wob):
        r = np.random.default_rng(seed); n = int(SR * length); t = np.arange(n) / SR; p = np.cumsum(f(t / length) * (1 + wob * lp(r.normal(size=n), 14) * 12)) / SR * 2 * np.pi
        x = sum(np.sin(p * k + k) / k ** .7 for k in (1, 2, 3, 4, 5, 7)); x = x * (1 + rough * np.sign(np.sin(p / 2))) + air * (lambda c: c - lp(c, 900))(r.normal(size=n))
        x = np.tanh(x * 1.1) * np.minimum(1, t / .05) * np.minimum(1, (length - t) / .25); return x / np.abs(x).max() * .85
    howl = sum(np.pad(voice(30 + i, 2.2, lambda u, b=b: b * (1 + .5 * np.sin(np.pi * u)), .5, .3, .4), (int(SR * d), int(SR * 1.2) - int(SR * d))) for i, (b, d) in enumerate(((150, 0), (118, .3), (182, .6), (96, .9), (134, 1.2))))
    howl = lp(howl, 1500); rasp = lp(lp(voice(20, 2.0, lambda u: 210 + 190 * np.minimum(1, u * 5) - 110 * u, .7, .8, .6), 1300), 2200)      # hoarse, from the throat: not a whistle
    return {"scream": rasp / np.abs(rasp).max() * .8, "roar": voice(21, 1.6, lambda u: 78 - 26 * u, .8, .5, .6), "horde": howl / np.abs(howl).max() * .85, "turret": shot(22, .3, .02, 6800, 130, .8, .06), "alarm": siren()}
