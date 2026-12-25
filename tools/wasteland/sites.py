"""Places that came with titanium and uranium: a crashed plane, a ruined reactor, the city's power station and the locked bunker that a radio finds. world.py calls extend() at its end."""
import world as W
from city import letters, sign
from nuclear import BUNKER, RAD
from world import Piece, WALLS, building, decay, done, free, full, furnish, lot, wreck

def scorched(p, X, Z, near):
    """Burnt ground under a wreck, rougher further out."""
    for x in range(X):
        for z in range(Z):
            d = near(x, z); p.set(x, 0, z, p.r.choices(["black_concrete", "coarse_dirt", "gravel", "tuff"], [40, 30, 20, 10] if d < 3 else [10, 60, 25, 5])[0])
def crash(seed, big=False):
    """An airliner that did not make it: a tube in two pieces, a wing on its own, a trail behind it."""
    n = 40 if big else 32; Z = 25; m = 12; p = Piece(seed); scorched(p, n, Z, lambda x, z: abs(z - m) - 1); skin = ["white_concrete"] * 5 + ["light_gray_concrete", "polished_andesite"]
    cut = n * 5 // 9; r = 3
    for x in range(2, n - 1):
        if cut <= x < cut + 5: continue
        off = 0 if x < cut else 2; q = r if x > 4 else x - 1                        # the nose gets thin, the tail lies a little to the side
        for y in range(0, 2 * r + 1):
            for dz in range(-r, r + 1):
                d = ((y - r) ** 2 + dz ** 2) ** .5; at = (x, y, m + dz + off)
                if d > q + .4 or y > r + q: continue
                if d > q - .7 or x == 3: p.set(*at, p.r.choice(skin))
                else: p.set(*at, "smooth_stone" if y == 1 else "air")
        if x % 3 == 0 and q == r:
            for dz in (-r, r): p.set(x, r + 1, m + dz + off, p.r.choice(("gray_stained_glass", "air", "gray_stained_glass")))
        if x % 2 == 0 and 7 < x < n - 5:
            for dz in (-2, 2): p.set(x, 2, m + dz + off, p.r.choice(("blue_wool", "blue_wool", "gray_wool", "air")))
    for i in range(6):                                                              # tail fin, and what is left of the wings
        p.fill((n - 6 + i // 2, 7 + i, m + 2), (n - 3, 7 + i, m + 2), "blue_concrete" if i % 3 else "white_concrete")
    for i in range(9): p.fill((cut - 9 + i // 2, 2, m - 4 - i), (cut - 5 + i // 3, 2, m - 4 - i), "light_gray_concrete") if m - 4 - i >= 0 else None
    for i in range(8): p.fill((cut + 6 + i, 1, m + 6 + i // 2), (cut + 9 + i, 1, m + 6 + i // 2), "light_gray_concrete")
    p.fill((cut - 8, 1, m - 6), (cut - 5, 2, m - 5), "polished_blackstone"); p.fill((cut + 11, 1, m + 8), (cut + 13, 2, m + 9), "polished_blackstone")
    for y in (2, 3): p.set(8, y, m - 3, "air"); p.set(8, y, m - 2, "air")
    p.set(8, 1, m - 4, "slab"); a = (2, m - 5, n - 2, m + 7); decay(p, *a, 7, 9 if big else 6, 2.6)
    for x, z in ((6, m), (cut - 2, m - 1), (cut + 7, m + 2), (n - 6, m + 3)):       # on the floor of the cabin
        p.set(x, 1, z, "smooth_stone"); p.set(x, 0, z, "gravel"); p.loot(x, 2, z, "crash"); p.set(x, 3, z, "air")
    for x, z in ((cut + 2, m - 3), (cut + 2, m + 4), (4, 4), (n - 5, Z - 4)): p.set(x, 1, z, "fire"); p.set(x, 0, z, "black_concrete")
    p.loot(cut + 3, 1, m + 1, "crash"); p.loot(cut + 1, 1, m - 5, "home")
    for x, y, z in ((cut + 1, 1, m), (cut + 3, 1, m - 6), (10, 2, m), (3, 1, 2)):
        for h in (0, 1): p.set(x, y + h, z, "air")
        p.spot(x, y, z, "zombie")
    for _ in range(26):
        q = (p.r.randrange(n), 1, p.r.randrange(Z))
        if q not in p.b: p.set(*q, p.r.choice(("iron_bars", "slab", "light_gray_concrete", "cobble_slab", "blue_wool")))
    return done(p)

def reactor(seed):
    """What is left of a power plant. Everything in here is radioactive, and uranium lies in the crater."""
    N = 45; p = Piece(seed); c = 22
    for x in range(N):
        for z in range(N):
            d = ((x - c) ** 2 + (z - 27) ** 2) ** .5; p.set(x, 0, z, p.r.choices(["tuff", "coarse_dirt", "gravel", "black_concrete"], [40, 25, 20, 15] if d < 16 else [10, 55, 30, 5])[0])
    a = (11, 16, 33, 38); building(p, *a, 3, "gray", "light_gray_concrete", "iron_bars", ("north",), stairs=False)                      # the hall
    p.fill((12, 1, 17), (32, 11, 37), "air"); p.fill((20, 1, 16), (24, 5, 16), "air")
    for x in range(11, 34):
        for z in (16, 38): p.set(x, 9, z, "yellow_concrete" if x // 2 % 2 else "black_concrete")
    decay(p, *a, 12, 16, 4.2)
    for x in range(c - 8, c + 9):                                                   # the crater, 4 deep
        for z in range(27 - 8, 27 + 9):
            d = ((x - c) ** 2 + (z - 27) ** 2) ** .5
            if d + p.r.uniform(-1, 1) < 6.5: p.fill((x, 12, z), (x, 13, z), "air")      # it blew the roof off
            if d > 7.6: continue
            deep = 4 - int(d / 2)
            for y in range(-deep, 1): p.set(x, y, z, "air")
            for y in (-deep - 1, -deep - 2): p.set(x, y, z, p.r.choices(["uranium_ore", "lime_concrete", "tuff", "blackstone"], [30, 26, 24, 20] if d < 4 else [9, 14, 40, 37])[0])
    for x, z in ((c - 2, 25), (c + 2, 29), (c + 1, 24)): p.fill((x, -4, z), (x, p.r.randint(-1, 2), z), "iron_bars")
    for cx, h in ((6, 21), (38, 15)):                                               # cooling towers, narrower in the middle
        for y in range(1, h):
            R = 5.4 - 1.5 * (1 - abs(y - h * .62) / (h * .62)) if y < h * .9 else 5
            for x in range(cx - 6, cx + 7):
                for z in range(1, 14):
                    d = ((x - cx) ** 2 + (z - 7) ** 2) ** .5
                    if R - .9 < d <= R + .1 and 0 <= x < N and not (y < 4 and z > 7 and abs(x - cx) < 2): p.set(x, y, z, "white_concrete" if not (y % 7 == 5 and h > 16) else "red_concrete")
        decay(p, cx - 5, 2, cx + 5, 12, h, 6, 3.4)
    p.loot(6, 1, 7, "reactor"); p.loot(38, 1, 7, "reactor")
    b = (36, 22, 43, 31); building(p, *b, 1, "white", "smooth_stone", "glass_pane", ("west",), stairs=False); decay(p, *b, 4, 1, 1.8); furnish(p, *b, 1, ["reactor", "medical"], per=2, n=3)
    for x, z in ((13, 18), (31, 18), (13, 36), (31, 36)): p.set(x, 0, z, "smooth_stone"); p.loot(x, 1, z, "reactor"); p.set(x, 2, z, "air")
    for i in range(0, N, 1):                                                        # a fence, mostly
        for x, z in ((i, 0), (i, N - 1), (0, i), (N - 1, i)):
            if p.r.random() < .75 and not (x in range(20, 25) and z == 0): p.b.setdefault((x, 1, z), "iron_bars"); p.b.setdefault((x, 2, z), "iron_bars")
    for x, z in ((18, 0), (26, 0), (0, 22), (N - 1, 22), (22, N - 1)): p.set(x, 1, z, "yellow_concrete"); p.set(x, 2, z, "black_concrete"); p.set(x, 3, z, "yellow_concrete")
    for x in (17, 27): p.set(x, 1, 0, "smooth_stone"); p.set(x, 2, 0, "smooth_stone")
    for x in (18, 26): p.set(x, 2, 0, "yellow_concrete")
    p.spot(c, -3, 27, "rad")
    for x, z in ((20, 5), (24, 10), (15, 20), (30, 34), (8, 30), (40, 38)):
        for h in (1, 2): p.set(x, h, z, "air")
        p.spot(x, 1, z, "zombie")
    p.clear(least=24)
    sign_front(p); return p
def sign_front(p):
    """Warnings on the gate posts. After clear, so that there is air in front of them. They hang inside the first row, on the way in."""
    for x in (18, 26): p.fill((x, 1, 1), (x, 2, 1), "yellow_concrete"); sign(p, x, 2, 0, "north", "", "RADIATION", "Hazard Suit", "only")
def power_station(seed):
    """Fix the box on its wall and the lights of the city come back on."""
    p = lot(seed, 31, 27); a = (2, 5, 17, 23); building(p, *a, 2, "metal", "smooth_stone", "gray_stained_glass", ("north",), tall=True, step=3); p.fill((3, 4, 6), (16, 4, 22), "air")
    p.fill((2, 9, 5), (17, 9, 5), "yellow_concrete"); letters(p, 9, 10, 5, "POWER", "black_concrete", "yellow_concrete")
    decay(p, *a, 8, 5, 2.6)
    for z in (9, 14, 19):                                                           # turbines
        p.fill((5, 0, z), (13, 0, z + 2), "smooth_stone"); p.fill((6, 1, z), (12, 2, z + 2), "green_concrete"); p.fill((6, 3, z + 1), (12, 3, z + 1), "iron_bars"); p.fill((5, 1, z + 1), (5, 2, z + 1), "polished_andesite"); p.fill((13, 1, z + 1), (13, 2, z + 1), "polished_andesite")
    p.fill((18, 1, 6), (18, 2, 22), "air")
    for z in (8, 14, 20):                                                           # transformers in the yard
        p.fill((22, 1, z - 1), (25, 3, z + 1), "cyan_terracotta"); p.fill((21, 1, z - 1), (21, 3, z + 1), "iron_bars"); p.fill((26, 1, z - 1), (26, 3, z + 1), "iron_bars")
        for x in (22, 25): p.fill((x, 4, z), (x, 5, z), "orange_terracotta")
    for x in range(19, 30):
        for z in (4, 23): p.set(x, 1, z, "iron_bars"); p.set(x, 2, z, "iron_bars")
    for z in range(4, 24): p.set(29, 1, z, "iron_bars"); p.set(29, 2, z, "iron_bars")
    p.fill((23, 1, 4), (24, 2, 4), "air")
    p.fill((8, 1, 23), (11, 3, 23), "yellow_concrete"); [p.keep.add((x, y, z)) for x in range(8, 12) for y in range(0, 4) for z in (21, 22, 23)]
    for x in range(8, 12):
        for y in (1, 2, 3): p.set(x, y, 22, "air"); p.set(x, y, 21, "air") if y > 2 or x in (8, 11) else None
    p.fill((3, 1, 21), (16, 3, 22), "air"); p.fill((3, 0, 21), (16, 0, 22), "smooth_stone")
    p.spot(9, 1, 22, "grid"); sign(p, 11, 2, 22, "north", "CITY POWER", "needs repair")
    furnish(p, *a, 1, ["garage", "hardware"], per=3, props=("cobweb", "iron_bars", "cauldron"), n=3); p.spot(15, 1, 12, "zombie"); p.spot(4, 1, 17, "zombie"); p.spot(20, 1, 11, "zombie"); return done(p)
def locked(seed):
    """Not in any pool: it is put down once somebody comes close to the place a radio told them. G is the ground."""
    G, n = BUNKER["ground"], 2 * BUNKER["half"] + 1; p = Piece(seed); m = BUNKER["half"]; w = WALLS["bunker"]
    p.fill((0, 0, 0), (n - 1, 5, n - 1), "obsidian"); p.fill((1, 1, 1), (n - 2, 4, n - 2), "air"); p.fill((1, 0, 1), (n - 2, 0, n - 2), "smooth_stone")
    p.fill((1, 1, 5), (n - 2, 4, 5), "obsidian")                                    # the way in (north) and the store behind the door
    for x in (m - 1, m, m + 1): p.fill((x, 1, 5), (x, 3, 5), "reinforced_deepslate")
    for y in range(1, G + 1):                                                       # a shaft with a ladder
        p.fill((m - 2, y, 0), (m + 2, y, 4), w) if y > 5 else None
        if y > 4: p.fill((m - 1, y, 1), (m + 1, y, 3), "air")
        p.set(m, y, 1, "ladder_south")
        if y <= 5: p.set(m, y, 0, "obsidian")
    p.spot(m + 3, 2, 4, "keypad"); p.set(m - 3, 2, 4, "air"); sign(p, m - 3, 2, 4, "north", "", "AUTHORIZED", "ONLY")
    for x in (m - 2, m + 2): p.set(x, 5, 2, "redstone_lamp")
    for x, z in ((1, 7), (1, 9), (1, 11), (n - 2, 7), (n - 2, 9), (n - 2, 11)): p.loot(x, 1, z, "bunker")
    for x, z in ((3, n - 2), (n - 4, n - 2)): p.loot(x, 1, z, "medical")
    for x in (4, 5, 7, 8): p.set(x, 1, n - 2, "bookshelf" if x % 2 else "iron_bars")
    for x, z in ((3, 8), (n - 4, 8), (m, 10)): p.set(x, 4, z, "lantern_up")
    p.set(m, 1, 9, "crafting_table"); p.set(m - 1, 1, 9, "furnace")
    for x in range(m - 3, m + 4):                                                   # a hut on top, and a mast so that people see it
        for z in range(0, 7):
            p.set(x, G, z, "gray_concrete") if not (abs(x - m) < 2 and 1 <= z <= 3) else None
            rim = abs(x - m) == 3 or z in (0, 6)
            for y in range(1, 5): p.set(x, G + y, z, p.r.choice(w) if rim or y == 4 else "air")
            p.set(x, G + 5, z, "air")
    for x in (m - 1, m, m + 1): p.fill((x, G + 1, 6), (x, G + 3, 6), "air")
    p.set(m, G + 1, 1, "ladder_south"); p.fill((m - 3, G + 5, 0), (m - 3, G + 13, 0), "iron_bars"); p.set(m - 3, G + 14, 0, "redstone_lamp"); p.set(m - 2, G + 13, 0, "red_wool"); p.set(m - 2, G + 12, 0, "red_wool")
    for x in range(m - 3, m + 4): p.set(x, G + 4, 6, "yellow_concrete" if x % 2 else "black_concrete")
    return p

def extend(w):
    L = lambda f, *a: (lambda: f(*a))
    w.POOLS["crash"] = {"crash_1": (1, L(crash, 801)), "crash_2": (1, L(crash, 802, True))}; w.POOLS["reactor"] = {"reactor": (1, L(reactor, 811))}
    w.STRUCTURES["crash"] = ("crash", 1, 40, -w.FOOT, "beard_thin", 4); w.STRUCTURES["reactor"] = ("reactor", 1, 60, -w.FOOT, "beard_thin", 3)
    w.POOLS["lots_m"]["power_station"] = (4, L(power_station, 821))
    for n, t in enumerate(("burned", "overgrown", "military")): w.POOLS[f"lots_m_{t}"][f"power_station_{t}"] = (4, w.dressed(L(power_station, 822 + n), 822 + n, t))
    w.EXTRA["locked_bunker"] = L(locked, 831)
