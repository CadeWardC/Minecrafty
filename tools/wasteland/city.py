"""More of the cities: new buildings, signs, the subway, and what a burned, an overgrown or a military city looks like. world.py calls extend() at its end."""
import random
import world as W
from world import A, N, SIDES, WALLS, Z, building, collapsed, decay, done, farm_roof, free, full, furnish, lot, show, tile, wreck

# ---------------------------------------------------------------- letters of blocks and signs
FONT = {"A": "010101111101101", "B": "110101110101110", "C": "011100100100011", "D": "110101101101110", "E": "111100110100111", "F": "111100110100100", "H": "101101111101101", "I": "111010010010111", "K": "101101110101101", "L": "100100100100111", "M": "101111111101101", "N": "111101101101101",
        "O": "111101101101111", "P": "111101111100100", "R": "110101110101101", "S": "011100010001110", "T": "111010010010010", "W": "101101111111101", "U": "101101101101111", "Y": "101101010010010", "+": "000010111010000", "!": "010010010000010"}
def letters(p, cx, y, z, text, block, back=None, keep=True):
    """Letters 3 wide and 5 high on a front that faces north. Whoever reads them looks south, so they run towards low x."""
    w = 4 * len(text) - 1; x0 = cx + w // 2
    if back: p.fill((x0 - w, y - 1, z), (x0 + 1, y + 5, z), back)
    for i, c in enumerate(text):
        for q, on in enumerate(FONT[c]):
            if on == "1": at = (x0 - i * 4 - q % 3, y + 4 - q // 3, z); p.set(*at, block); p.keep.add(at)
ART = {"skull": ("0111110", "1111111", "1001001", "1111111", "0110110", "0111110", "0101010"), "arrow": ("0001000", "0011100", "0111110", "1101011", "0001000", "0001000"), "eye": ("0011100", "0100010", "1011101", "0100010", "0011100"),
       "cross": ("1000001", "0100010", "0010100", "0001000", "0010100", "0100010", "1000001"), "heart": ("0110110", "1111111", "1111111", "0111110", "0011100", "0001000"), "smile": ("0111110", "1000001", "1010101", "1000001", "1011101", "0111110")}
def paint(p, wall, a, y, at, what, col):
    """A picture sprayed on a wall that is there. wall: the side it is on ("x" runs along x at z = at, "z" the other way)."""
    for j, row in enumerate(reversed(ART[what])):
        for i, on in enumerate(row):
            q = (a + i, y + j, at) if wall == "x" else (at, y + j, a + i)
            if on == "1" and full(p.get(*q)): p.set(*q, col)
def sign(p, x, y, z, way, *text):
    p.set(x, y, z, "sign_" + way); p.signs[x, y, z] = [t[:15] for t in text] + [""] * (4 - len(text)); p.keep.add((x, y, z))
SAY = [("THEY HEAR", "YOU"), ("DO NOT", "GO AT NIGHT"), ("ANNA,", "WE WENT EAST"), ("NO FOOD", "LEFT HERE"), ("STAY QUIET"[:15],), ("GOD HELP US",), ("CURE = LIE",), ("TRADERS", "IN THE CAMP"), ("DAY 41", "STILL ALIVE"), ("WATER IS", "BAD"), ("DEAD INSIDE",), ("LOOK UP",)]
def scrawl(p, x, y, z, way): sign(p, x, y, z, way, "", *p.r.choice(SAY))
def awning(p, x0, x1, y, z, col, deep=2):
    for x in range(x0, x1 + 1):
        for i in range(deep): p.set(x, y, z - 1 - i, col if x % 2 else "white_wool")
def billboard(p, x, z, what=None):
    """On two legs, 9 wide."""
    col = p.r.choice(("red_concrete", "blue_concrete", "yellow_concrete", "cyan_terracotta", "green_concrete")); what = what or p.r.choice(("eye", "smile", "heart", "skull", "arrow"))
    for i in (1, 7): p.fill((x + i, 1, z), (x + i, 5, z), "polished_andesite")
    p.fill((x, 6, z), (x + 8, 13, z), col); paint(p, "x", x + 1, 7, z, what, "white_concrete")
    for _ in range(9): q = (x + p.r.randint(0, 8), p.r.randint(6, 13), z); p.set(*q, p.r.choice(("air", "spruce_planks", "iron_bars")))

# ---------------------------------------------------------------- new buildings
def school(seed):
    p = lot(seed, 37, 27, ["coarse_dirt", "gravel", "gray_concrete", "coarse_dirt"]); a = (2, 6, 34, 24); building(p, *a, 2, "brick", "light_gray_concrete", "glass_pane", ("north", "south"), tall=True)
    p.fill((13, 0, 1), (23, 0, 5), "gray_concrete")
    for f in (0, 4):
        for z in (13, 17):                       # a corridor with classrooms on both sides
            for x in range(3, 34):
                for y in (1, 2, 3):
                    if (x, f + y, z) not in p.keep and (x % 8 != 6 or y == 3): p.set(x, f + y, z, "white_terracotta")
        for x in (10, 18, 26):
            for z0, z1 in ((7, 12), (18, 23)):
                if (x, f + 1, z0) not in p.keep: p.fill((x, f + 1, z0), (x, f + 3, z1), "white_terracotta")
        for x0 in (11, 19, 27):
            for z0, board, seat in ((8, 7, "north"), (19, 23, "south")):
                p.fill((x0 + 1, f + 2, board), (x0 + 5, f + 3, board), "green_concrete")
                for x in range(x0 + 1, x0 + 7, 2):
                    for z in (z0 + 1, z0 + 3) if board == 7 else (z0, z0 + 2):
                        if p.r.random() < .75: p.set(x, f + 1, z, "oak_stairs_" + ("south" if seat == "north" else "north"))
        for x in range(4, 33, 3): p.set(x, f + 1, 14, "cyan_terracotta") if p.r.random() < .4 and (x, f + 1, 14) not in p.keep else None
    letters(p, 18, 10, 6, "SCHOOL", "white_concrete"); p.fill((6, 9, 6), (30, 9, 6), "bricks")
    decay(p, *a, 8, 7, 3.2); furnish(p, *a, 2, ["office", "home", "kitchen", "office", "shop"], per=5, props=("bookshelf", "bookshelf", "cobweb", "crafting_table"), n=9, dead=1)
    for i, x in enumerate(range(26, 35)): p.fill((x, 1, 2), (x, 3, 4), "yellow_concrete"); p.fill((x, 2, 2), (x, 2, 4), "gray_stained_glass" if i % 2 else "yellow_concrete")      # the bus
    p.fill((27, 1, 3), (33, 2, 3), "air"); p.set(26, 2, 3, "air"); p.set(26, 1, 3, "air")
    for x in (27, 33):
        for z in (2, 4): p.set(x, 1, z, "black_concrete")
    p.loot(33, 1, 3, "home"); p.fill((5, 1, 2), (5, 9, 2), "iron_bars"); p.fill((6, 8, 2), (8, 9, 2), "red_wool"); p.spot(9, 1, 15, "zombie"); p.spot(20, 1, 15, "runner_"[:-1] if False else "zombie"); p.spot(28, 5, 15, "zombie"); scrawl(p, 16, 2, 5, "north"); return done(p)
def fire_station(seed):
    p = lot(seed, 27, 23); a = (2, 5, 24, 20); building(p, *a, 2, "brick", "smooth_stone", "glass_pane", ("south",), tall=True)
    p.fill((3, 1, 6), (23, 3, 19), "air") if False else None
    for x0 in (4, 11, 18): p.fill((x0, 1, 5), (x0 + 4, 3, 5), "air"); p.fill((x0, 4, 5), (x0 + 4, 4, 5), "red_concrete"); p.fill((x0, 0, 1), (x0 + 4, 0, 5), "gray_concrete")
    letters(p, 13, 9, 5, "FIRE", "red_concrete", "white_concrete")
    p.fill((6, 1, 7), (8, 2, 15), "red_concrete"); p.fill((6, 3, 9), (8, 3, 15), "red_concrete"); p.fill((6, 2, 7), (8, 2, 7), "gray_stained_glass"); p.fill((6, 2, 11), (8, 2, 11), "white_concrete"); p.fill((7, 4, 9), (7, 4, 14), "air")
    for x in (6, 8):
        for z in (8, 14): p.set(x, 1, z, "black_concrete")
    decay(p, *a, 8, 4, 2.8)
    for x in range(12, 23, 2): p.set(x, 5, 17, "red_wool"); p.set(x, 5, 18, "white_wool")
    furnish(p, *a, 2, ["garage", "medical", "home", "kitchen"], per=3, props=("cauldron", "cobweb", "crafting_table"), n=5); p.fill((21, 9, 17), (24, 15, 20), "bricks"); p.fill((22, 9, 18), (23, 14, 19), "air"); p.fill((22, 15, 18), (23, 15, 19), "slab")
    show(p, 20, 11, "truck" if seed % 2 else "lucky_garage"); p.spot(13, 1, 14, "zombie"); p.spot(16, 5, 12, "zombie"); return done(p)
def hardware(seed):
    p = lot(seed, 23, 21); a = (2, 5, 20, 18); building(p, *a, 1, "gray", "smooth_stone", "glass_pane", ("north",), tall=True, stairs=False); p.fill((2, 4, 5), (20, 5, 5), "orange_terracotta")
    letters(p, 11, 7, 5, "TOOLS", "orange_terracotta", "white_concrete"); awning(p, 2, 20, 4, 5, "red_wool")
    for x in range(5, 19, 3):
        for z in range(9, 17):
            if p.r.random() < .8 and z != 12: p.set(x, 1, z, "spruce_planks"); p.set(x, 2, z, p.r.choice(("air", "spruce_planks", "polished_andesite", "crafting_table", "iron_bars", "log_x")))
    decay(p, *a, 4, 3, 2.6); furnish(p, *a, 1, ["hardware"], per=5, n=3, props=("crafting_table", "cauldron", "cobweb")); p.fill((15, 1, 2), (19, 1, 2), "log_x"); p.set(17, 2, 2, "log_x"); p.spot(11, 1, 8, "zombie"); p.spot(17, 1, 12, "zombie"); return done(p)
def dealership(seed):
    p = lot(seed, 35, 23); a = (2, 6, 22, 19); building(p, *a, 1, "white", "light_gray_concrete", "glass_pane", ("south",), tall=True, step=1, stairs=False); b = (23, 6, 32, 19); building(p, *b, 1, "metal", "gray_concrete", "glass_pane", ("north",), stairs=False)
    p.fill((9, 1, 6), (13, 3, 6), "air"); p.fill((2, 4, 6), (22, 4, 6), "blue_concrete"); letters(p, 12, 6, 6, "CARS", "white_concrete", "blue_concrete"); p.fill((22, 1, 12), (23, 2, 13), "air")
    p.fill((26, 1, 6), (30, 3, 6), "air"); decay(p, *a, 5, 4, 2.8); decay(p, *b, 5, 2, 2.4); furnish(p, *a, 1, ["office", "garage"], per=2, n=4, props=("bookshelf", "cobweb", "cauldron")); furnish(p, *b, 1, ["garage"], per=4, n=3, props=("crafting_table", "furnace", "black_concrete"))
    for x, what in ((6, "lucky_dealer"), (11, "muscle" if seed % 2 else "buggy"), (17, "bike" if seed % 2 else "van")): show(p, x, 11, what)
    show(p, 28, 11, "truck" if seed % 3 == 0 else "zombie")
    for x in (3, 17, 28):
        if p.r.random() < .7: wreck(p, x, 1, loot="garage" if x == 28 else None)
    for x in range(1, 34, 6): p.set(x, 1, 0, "oak_fence"); p.set(x, 2, 0, "oak_fence"); p.set(x, 3, 0, p.r.choice(("red_wool", "white_wool", "blue_wool")))
    p.spot(14, 1, 16, "zombie"); return done(p)
def bank(seed):
    """The vault at the back only opens when its lock gets power."""
    p = lot(seed, 25, 27, "smooth_stone"); a = (3, 5, 21, 23); building(p, *a, 2, "marble", "polished_andesite", "gray_stained_glass", ("north",), tall=True, step=4)
    for x in (4, 8, 16, 20): p.fill((x, 1, 3), (x, 7, 3), "quartz_block")
    p.fill((3, 8, 2), (21, 8, 5), "quartz_block"); p.fill((3, 0, 2), (21, 0, 4), "polished_andesite"); letters(p, 12, 9, 4, "BANK", "gold_block" if False else "yellow_concrete", "quartz_block")
    for x in range(8, 20): p.set(x, 1, 11, "spruce_planks"); p.set(x, 2, 11, "iron_bars" if x % 3 else "air")
    p.set(14, 1, 11, "air"); decay(p, *a, 8, 5, 3); furnish(p, *a, 2, ["office"], per=2, props=("bookshelf", "cobweb", "spruce_planks"), n=5)
    for x in range(8, 21):                       # last, so nothing bites into it
        for z in range(15, 23):
            for y in range(0, 5):
                rim = x in (8, 20) or z in (15, 22) or y in (0, 4); k = "obsidian" if rim else "air"; p.set(x, y, z, k); p.keep.add((x, y, z))
    p.marks = [m for m in p.marks if not (8 <= m[0] <= 20 and 14 <= m[2] <= 22 and m[1] < 5)]
    for x in (13, 14, 15):
        for y in (1, 2, 3): p.set(x, y, 15, "reinforced_deepslate"); p.set(x, y, 14, "air"); p.set(x, y, 13, "air")
    p.set(16, 1, 14, "air"); p.set(16, 2, 14, "air"); p.spot(16, 1, 14, "vault_lock"); p.set(17, 1, 14, "air")
    for x, z in ((9, 16), (9, 18), (9, 21), (19, 16), (19, 21)): p.loot(x, 1, z, "vault")
    for x, z in ((12, 21), (13, 21), (15, 21), (16, 21)): p.set(x, 1, z, "iron_block"); p.set(x, 2, z, "gold_block" if x == 13 else "iron_bars")
    p.set(14, 3, 18, "redstone_lamp"); p.spot(6, 1, 9, "zombie"); p.spot(17, 1, 8, "zombie"); sign(p, 12, 3, 13 if False else 14, "north", "VAULT", "needs 40 W") if full(p.get(12, 3, 15)) else None; return done(p)
def hospital_wing(seed):
    """Three floors with a wing and an ambulance bay."""
    p = lot(seed, 39, 27); a = (2, 4, 22, 23); b = (23, 8, 36, 23); building(p, *a, 3, "white", "smooth_stone", "glass_pane", ("north", "south")); building(p, *b, 2, "gray", "smooth_stone", "light_gray_stained_glass", ("north",), stairs=False)
    for f in (0, 4): p.fill((22, f + 1, 14), (23, f + 2, 15), "air")
    for f in range(3):
        for z in (12, 16):
            for x in range(4, 22):
                for y in (1, 2, 3):
                    if (x, f * 4 + y, z) not in p.keep and (x % 6 != 3 or y == 3): p.set(x, f * 4 + y, z, "white_terracotta")
        for x in range(7, 21, 4):
            for z in (7, 20): p.set(x, f * 4 + 1, z, "white_wool"); p.set(x, f * 4 + 1, z + 1, "white_wool"); p.set(x, f * 4 + 1, z + 2, "red_wool")
    p.fill((26, 5, 3), (34, 5, 8), "white_concrete"); [p.fill((x, 1, 3), (x, 4, 3), "polished_andesite") for x in (26, 34)]; letters(p, 30, 9, 8, "ER", "red_concrete", "white_concrete")
    p.fill((28, 1, 4), (30, 3, 4), "air"); letters(p, 12, 13, 4, "+", "red_concrete", "white_concrete")
    decay(p, *a, 12, 7, 3); decay(p, *b, 8, 3, 2.8); furnish(p, *a, 3, ["medical", "medical", "office"], per=3, props=("cauldron", "cobweb", "white_concrete"), n=6); furnish(p, *b, 2, ["medical", "kitchen"], per=2, props=("cauldron", "cobweb"), n=4)
    p.fill((29, 1, 2), (31, 2, 6), "white_concrete"); p.fill((29, 2, 2), (31, 2, 2), "gray_stained_glass"); p.set(30, 2, 4, "red_concrete"); p.loot(30, 1, 7, "medical"); p.spot(12, 1, 14, "zombie"); p.spot(30, 1, 14, "zombie"); return done(p)
def hospital_tower(seed):
    p = lot(seed, 25, 25); a = (3, 3, 21, 21); F = 6; building(p, *a, F, "white", "smooth_stone", "glass_pane", ("north", "south"), tall=True)
    for f in range(F):
        p.fill((3, f * 4, 3), (21, f * 4, 3), "cyan_terracotta") if f else None
        for x in (9, 15):
            for z in range(8, 21):
                for y in (1, 2, 3):
                    if z not in (12, 13) or y == 3: p.set(x, f * 4 + y, z, "white_terracotta")
        for z in (15, 18): p.set(12, f * 4 + 1, z, "white_wool"); p.set(13, f * 4 + 1, z, "red_wool")
    T = F * 4; letters(p, 12, T - 6, 3, "+", "red_concrete", "white_concrete"); decay(p, *a, T, F + 4, 3.2); furnish(p, *a, F, ["medical", "medical", "office"], per=2, props=("cauldron", "cobweb", "white_concrete"), n=4)
    for x in range(3, 22):
        for z in range(3, 22):
            d = ((x - 12) ** 2 + (z - 12) ** 2) ** .5
            if d < 7.4 and (x, T, z) not in p.keep: p.set(x, T, z, "yellow_concrete" if d > 6.3 else "white_concrete" if (x in (10, 14) and 9 <= z <= 15) or (z == 12 and 10 <= x <= 14) else "gray_concrete"); p.set(x, T + 1, z, "air") if d < 6.4 else None
    p.spot(12, T + 1, 12, "heli" if seed % 2 else "chopper"); return done(p)
def strip_mall(seed):
    """Five shops in a row, each with a front of its own, and the cars of those who came to buy."""
    p = lot(seed, 41, 25); a = (1, 9, 39, 22); building(p, *a, 1, "white", "light_gray_concrete", "glass_pane", ("south",), tall=True, step=1, stairs=False)
    cols, shops = ("red_wool", "green_wool", "blue_wool", "gray_wool", "red_wool"), (("shop", "FOOD", "OPEN 24 H"), ("home", "KLARAS", "CLOTHES"), ("hardware", "NUTS AND", "BOLTS"), ("medical", "PHARMACY", "NO PILLS LEFT"), ("office", "RADIO", "AND TV"))
    decay(p, *a, 5, 6, 2.8)
    for i, (kind, *text) in enumerate(shops):
        x0 = 1 + i * 8 - (i == 4) * 0; x1 = min(39, x0 + 7); c = ("red_concrete", "green_concrete", "blue_concrete", "white_concrete", "orange_terracotta")[i]
        if i: p.fill((x0, 1, 10), (x0, 3, 21), "white_terracotta"); p.fill((x0, 1, 18), (x0, 2, 18), "air")
        p.fill((x0, 4, 9), (x1, 5, 9), c); p.fill((x0 + 3, 1, 9), (x0 + 4, 3, 9), "air"); awning(p, x0, x1 - 1, 4, 9, cols[i]); sign(p, x0 + 2, 3, 8, "north", "", *text)
        s = free(p, x0, 9, x1, 22, 1)
        for _ in range(2):
            if s: p.loot(*s.pop(), kind)
        for _ in range(3):
            if s: p.set(*s.pop(), p.r.choice(("bookshelf", "oak_planks", "cobweb", "crafting_table")))
        if i % 2 == 0: p.spot(x0 + 4, 1, 15, "zombie")
    for x in range(4, 38, 7):
        for z in range(2, 7): p.set(x, 0, z, "white_concrete")
        if p.r.random() < .5: wreck(p, x + 2, 2, loot="garage" if p.r.random() < .3 else None)
    return done(p)
def department_store(seed):
    p = lot(seed, 31, 29); a = (2, 4, 28, 26); building(p, *a, 3, "stone", "light_gray_concrete", "light_gray_stained_glass", ("north", "south"), tall=True, step=1); p.fill((2, 4, 4), (28, 4, 4), "red_concrete"); letters(p, 15, 13, 4, "MALL", "red_concrete", "white_concrete")
    for f in (4, 8): p.fill((11, f, 11), (20, f, 19), "air"); [p.set(x, f + 1, z, "iron_bars") for x in range(10, 22) for z in (10, 20)]; [p.set(x, f + 1, z, "iron_bars") for z in range(10, 21) for x in (10, 21)]
    for x in range(11, 21):
        for z in range(11, 20): p.set(x, 12, z, "light_gray_stained_glass" if p.r.random() < .5 else "air")
    for f in range(3):
        for x in range(6, 27, 4):
            for z in (7, 23):
                if p.r.random() < .8 and (x, f * 4 + 1, z) not in p.keep: p.set(x, f * 4 + 1, z, "oak_planks"); p.set(x, f * 4 + 2, z, p.r.choice(("bookshelf", "red_wool", "blue_wool", "air", "glass")))
    decay(p, *a, 12, 9, 3.6); furnish(p, *a, 3, ["shop", "shop", "home", "hardware", "home"], per=4, props=("bookshelf", "cobweb", "crafting_table"), n=7, dead=1); show(p, 15, 14, "lucky_mall"); p.spot(12, 1, 18, "zombie"); return done(p)
def police_hq(seed):
    p = lot(seed, 33, 23); a = (2, 5, 22, 20); b = (23, 7, 30, 20); building(p, *a, 2, "stone", "smooth_stone", "iron_bars", ("north",)); building(p, *b, 1, "metal", "gray_concrete", "iron_bars", (), stairs=False); p.fill((25, 1, 7), (29, 3, 7), "air"); p.fill((22, 1, 17), (23, 2, 18), "air")
    p.fill((2, 4, 5), (22, 4, 5), "blue_concrete"); letters(p, 14, 10, 5, "POLICE", "blue_concrete", "white_concrete")
    for x in range(8, 22, 4):                    # cells
        p.fill((x, 1, 15), (x, 3, 19), "iron_bars")
        for xx in range(x, min(22, x + 4)): p.fill((xx, 1, 15), (xx, 3, 15), "iron_bars")
        p.fill((min(21, x + 2), 1, 15), (min(21, x + 2), 2, 15), "air")
    decay(p, *a, 8, 4, 2.8); furnish(p, *a, 2, ["police", "police", "office"], per=2, props=("iron_bars", "cobweb", "bookshelf"), n=5); p.loot(24, 1, 19, "police"); p.loot(29, 1, 19, "garage"); show(p, 27, 12, "muscle" if seed % 2 else "van")
    p.spot(10, 1, 18, "zombie"); p.spot(18, 1, 18, "zombie"); p.spot(12, 5, 10, "zombie"); sign(p, 10, 3, 4, "north", "", "TURN IN", "YOUR GUNS"); return done(p)
def precinct(seed):
    """A small one behind a wall, with a lookout on the roof."""
    p = tile(seed); a = (7, 9, 18, 19); building(p, *a, 3, "brick", "smooth_stone", "iron_bars", ("north",)); p.shell((A, 1, A), (Z, 2, Z), WALLS["stone"]); p.shell((A, 3, A), (Z, 3, Z), "iron_bars"); p.fill((11, 1, A), (13, 3, A), "air"); p.fill((7, 4, 9), (18, 4, 9), "blue_concrete")
    decay(p, *a, 12, 4, 2.6); furnish(p, *a, 3, ["police", "office", "police"], per=1, props=("iron_bars", "cobweb", "bookshelf"), n=4); p.fill((14, 13, 15), (17, 13, 18), "sandstone"); p.fill((15, 13, 16), (16, 13, 17), "air"); p.loot(15, 13, 16, "police"); p.spot(9, 1, 6, "zombie"); p.spot(16, 1, 6, "zombie"); sign(p, 10, 2, 3, "north", "", "POLICE") if False else None; return done(p)
def towers(seed):
    """Two towers, joined by a glass bridge halfway up and by planks from roof to roof."""
    p = lot(seed, 45, 21, "smooth_stone"); a, b = (2, 2, 17, 18), (27, 2, 42, 18); F, G = 8, 6
    for q, f in ((a, F), (b, G)):
        building(p, *q, f, "gray" if f == F else "metal", "smooth_stone", "light_gray_stained_glass", ("north", "south"), tall=True, step=1)
        for i in range(f):
            for x in (q[0], q[0] + 5, q[0] + 10, q[2]):
                for z in (2, 18): p.fill((x, i * 4 + 1, z), (x, i * 4 + 3, z), "polished_andesite") if i or x not in (q[0] + 5, q[0] + 10) else None
    decay(p, *a, F * 4, 8, 3.6); decay(p, *b, G * 4, 6, 3.2)
    B = 12; p.fill((17, B, 8), (27, B, 12), "smooth_stone")
    for x in range(18, 27):
        for z in (8, 12):
            for y in (1, 2, 3): p.set(x, B + y, z, "light_gray_stained_glass" if p.r.random() < .7 else "air")
        p.fill((x, B + 4, 8), (x, B + 4, 12), "light_gray_concrete"); p.fill((x, B + 1, 9), (x, B + 3, 11), "air")
    for x in (17, 27): p.fill((x, B + 1, 9), (x, B + 3, 11), "air")
    top = G * 4                                  # out of a window of the tall one, onto the low roof
    for x in range(17, 28): p.set(x, top, 6, "spruce_planks") if x < 27 else None; p.set(x, top, 7, p.r.choice(("spruce_planks", "oak_planks", "air")) if 17 < x < 27 else p.get(x, top, 7)); p.keep.add((x, top, 6))
    for y in (1, 2, 3): p.set(17, top + y, 6, "air"); p.set(27, top + y, 6, "air")
    furnish(p, *a, F, ["office", "office", "home"], props=("bookshelf", "spruce_planks", "cobweb"), n=4, dead=.4); furnish(p, *b, G, ["office", "home", "kitchen"], props=("bookshelf", "crafting_table", "cobweb"), n=4, dead=.4)
    p.loot(35, top + 1, 10, "military"); p.set(33, top + 1, 10, "campfire"); p.spot(22, B + 1, 10, "zombie"); return done(p)
def tent(p, x0, z0, long=6, col="green_wool", kind="military"):
    for z in range(z0, z0 + long):
        for i in range(3):
            for x in (x0 + i, x0 + 4 - i): p.set(x, 1 + i, z, col)
        for x in (1, 2, 3): p.set(x0 + x, 1, z, "air")
        p.set(x0 + 2, 2, z, "air")
    p.loot(x0 + 2, 1, z0 + 1, kind); p.set(x0 + 1, 1, z0 + 3, "white_wool"); p.set(x0 + 3, 1, z0 + 3, "hay")
def bags(p, cells):
    """Sandbags, two high here and there."""
    for x, z in cells:
        if p.r.random() < .9: p.set(x, 1, z, "sandstone"); p.set(x, 2, z, "sand_slab") if p.r.random() < .6 else None
def lookout(p, x, z, h=9):
    for q in ((x, z), (x + 3, z), (x, z + 3), (x + 3, z + 3)): p.fill((q[0], 1, q[1]), (q[0], h + 3, q[1]), "log_y")
    p.fill((x, h, z), (x + 3, h, z + 3), "spruce_planks"); p.fill((x, h + 4, z), (x + 3, h + 4, z + 3), "plank_slab"); [p.set(q[0], h + 1, q[1], "oak_fence") for i in range(4) for q in ((x + i, z), (x + i, z + 3), (x, z + i), (x + 3, z + i)) if p.get(q[0], h + 1, q[1]) in (None, "air")]
    for y in range(1, h + 1): p.set(x + 1, y, z + 3, "ladder_north"); p.keep.add((x + 1, y, z + 3))
    for y in range(1, h + 1): p.set(x + 1, y, z + 4, "spruce_planks")
    p.set(x + 1, h + 1, z + 3, "air"); p.loot(x + 2, h + 1, z + 1, "military")
def barracks(seed):
    p = lot(seed, 29, 25, ["coarse_dirt", "gravel", "coarse_dirt"], 1); E, D = 28, 24
    bags(p, [(x, 1) for x in range(1, E) if not 12 <= x <= 16] + [(x, D - 1) for x in range(1, E)] + [(1, z) for z in range(1, D)] + [(E - 1, z) for z in range(1, D)])
    tent(p, 3, 4); tent(p, 10, 13, 8, "green_wool", "military"); tent(p, 3, 14, 6, "white_wool", "medical"); lookout(p, 21, 16); show(p, 22, 7, "lucky_base")
    for x, z in ((17, 5), (18, 5), (17, 6), (10, 5), (11, 5)): p.set(x, 1, z, "spruce_planks"); p.set(x, 2, z, "dark_oak_planks") if p.r.random() < .4 else None
    p.loot(19, 1, 6, "military"); p.fill((14, 1, 8), (14, 9, 8), "iron_bars"); p.fill((15, 8, 8), (17, 9, 8), "green_wool"); p.set(13, 1, 10, "campfire")
    for q in ((8, 9), (18, 12), (20, 20), (13, 4)): p.spot(q[0], 1, q[1], "zombie")
    return done(p)
def checkpoint(seed):
    p = tile(seed); bags(p, [(x, 5) for x in range(A, Z + 1) if x not in (11, 12, 13)] + [(A, z) for z in range(5, Z + 1)] + [(Z, z) for z in range(5, Z + 1)] + [(x, Z) for x in range(A, Z + 1)])
    for x in (10, 14): p.fill((x, 1, 5), (x, 3, 5), "polished_andesite"); p.set(x, 4, 5, "redstone_lamp")
    for i, x in enumerate((11, 12, 13)): p.set(x, 1, 6, "yellow_concrete" if i % 2 else "black_concrete")
    p.set(12, 1, 6, "air"); a = (6, 8, 10, 12); building(p, *a, 1, "bunker", "smooth_stone", "iron_bars", ("east",), stairs=False); p.loot(7, 1, 9, "police"); tent(p, 14, 13, 6); p.fill((5, 0, 14), (11, 0, 19), "gravel")
    if seed % 2: wreck(p, 7, 14, loot="military")
    else: show(p, 8, 16, "lucky_base")
    p.spot(12, 1, 10, "zombie"); p.spot(16, 1, 9, "zombie"); sign(p, 14, 2, 4, "north", "", "STOP", "WE WILL SHOOT"); return done(p)
def jam(seed):
    """Everybody wanted to leave at once."""
    p = lot(seed, 29, 17, "gray_concrete")
    for x in range(2, 26, 5):
        for z in (1, 9):
            if p.r.random() < .85: wreck(p, x + p.r.randint(0, 1), z + p.r.randint(0, 2), loot="garage" if p.r.random() < .25 else "home" if p.r.random() < .2 else None)
    billboard(p, 10, 16); p.spot(6, 1, 7, "zombie"); p.spot(15, 1, 7, "zombie"); p.spot(24, 1, 7, "zombie"); return done(p)

# ---------------------------------------------------------------- the subway: the hall lies under the middle of a city, its tunnels run north and south from there
RAIL = -17                                       # height of the hall's floor under the square
LOW = RAIL - 2                                   # the lowest layer of a city, so every middle of a city starts there
TILE_ = ["light_gray_terracotta", "white_terracotta", "light_gray_terracotta", "white_concrete"]; DARKW = ["stone_bricks", "cracked_stone_bricks", "stone_bricks", "mossy_stone_bricks"]
def train(p, x, y, z, n, front=False):
    """A carriage 5 wide and n long that has seen people."""
    for i in range(n):
        for dx in range(5):
            edge = dx in (0, 4) or i in (0, n - 1); p.set(x + dx, y, z + i, "polished_andesite")
            for h in (1, 2, 3): p.set(x + dx, y + h, z + i, ("light_gray_concrete" if h != 2 else "gray_stained_glass" if i % 3 else "light_gray_concrete") if edge else "air")
            p.set(x + dx, y + 4, z + i, "light_gray_concrete")
        if i % 5 in (2, 3) and 0 < i < n - 1:
            for h in (1, 2): p.set(x, y + h, z + i, "air"); p.set(x + 4, y + h, z + i, "air")
    for i in (0, n - 1):
        for h in (1, 2): p.set(x + 2, y + h, z + i, "air")
def tunnel(seed, what):
    """11 wide, 32 long. y = 0 is the floor."""
    n = 32; p = W.Piece(seed); m = 5
    for z in range(n):
        for x in range(11):
            for y in range(-2, 8):
                rim = x in (0, 1, 9, 10) or y in (-2, -1, 0, 6, 7); p.set(x, y, z, ("gravel" if y == 0 and 2 <= x <= 8 else p.r.choice(DARKW)) if rim else "air")
        for y in (5,):
            for x in (2, 8): p.set(x, y, z, p.r.choice(DARKW))
        p.set(3, 1, z, "rail"); p.set(7, 1, z, "rail") if what != "train" else None
        if z % 8 == 4: p.set(2, 4, z, "redstone_lamp" if p.r.random() < .5 else "iron_bars")
    if what == "train": [p.set(3, 1, z, "air") for z in range(n)]; train(p, 3, 0, 5, 20); p.loot(4, 1, 7, "home"); p.loot(6, 1, 16, "office"); p.loot(4, 1, 21, "police"); p.spot(5, 1, 12, "sleeper"); p.spot(5, 1, 18, "sleeper"); p.spot(5, 1, 28, "zombie")
    if what == "camp":
        for x in range(2, 9): p.set(x, 1, 10, p.r.choice(("spruce_planks", "oak_planks", "cobblestone"))) if x not in (5, 6) else None; p.set(x, 1, 22, p.r.choice(("spruce_planks", "oak_planks", "iron_bars"))) if x not in (5, 6) else None
        [p.set(x, 1, z, "air") for x in (3, 7) for z in range(11, 22)]; p.set(5, 1, 16, "campfire"); p.set(3, 1, 13, "red_wool"); p.set(3, 1, 14, "white_wool"); p.set(7, 1, 18, "blue_wool"); p.set(7, 1, 19, "white_wool"); p.loot(8, 1, 13, "kitchen"); p.loot(2, 1, 19, "medical"); p.loot(8, 1, 20, "home"); scrawl(p, 5, 3, 1, "south") if False else None
        p.spot(5, 1, 4, "sleeper"); p.spot(5, 1, 27, "sleeper"); p.spot(4, 1, 19, "zombie")
    if what == "fallen":
        for z in range(8, 26):
            for x in range(2, 9):
                h = round(3.6 - abs(z - 17) * .42 - (x == 5 or x == 6) * 1.6 + p.r.uniform(-1, 1))
                for y in range(1, max(0, min(5, h)) + 1): p.set(x, y, z, p.r.choice(("cobblestone", "gravel", "stone_bricks", "coarse_dirt")))
        p.fill((5, 1, 8), (6, 2, 26), "air"); p.loot(8, 1, 3, "garage"); p.spot(4, 1, 5, "sleeper"); p.spot(5, 1, 29, "sleeper")
    if what == "plain": p.spot(5, 1, 8, "sleeper"); p.spot(6, 1, 16, "sleeper"); p.spot(4, 1, 25, "sleeper"); p.loot(8, 1, 15, p.r.choice(("garage", "office")))
    for _ in range(12): q = (p.r.choice((2, 8)), p.r.randint(1, 4), p.r.randint(1, n - 2)); p.set(*q, "cobweb") if p.get(*q) == "air" else None
    for z, way in ((0, "north"), (n - 1, "south")): p.set(m, 1, z, "air"); p.link(m, 1, z, way, "wl:rail", "wl:rail", "wl:subway", 3)
    return p
def platform(p, x0, z0, x1, z1, y, m):
    """A hall with the tracks in the middle and a platform on both sides. y: its floor."""
    for x in range(x0, x1 + 1):
        for z in range(z0, z1 + 1):
            for yy in range(y - 2, y + 9):
                rim = x in (x0, x1) or z in (z0, z1) or yy < y + 1 or yy > y + 6
                p.set(x, yy, z, (p.r.choice(TILE_) if y < yy < y + 7 else "smooth_stone" if yy == y and abs(x - m) > 3 else "gravel" if yy == y else p.r.choice(DARKW)) if rim else "air")
    for z in range(z0 + 1, z1):
        for x in (*range(x0 + 1, m - 3), *range(m + 4, x1)): p.set(x, y + 1, z, "yellow_concrete" if x in (m - 4, m + 4) else "smooth_stone")
        for x in (m - 2, m + 2): p.set(x, y + 1, z, "rail")
        if z % 6 == 2:
            for x in (m - 6, m + 6): p.fill((x, y + 2, z), (x, y + 6, z), "polished_andesite")
    for z in range(z0, z1 + 1, 5):
        for x in (m - 8, m + 8): p.set(x, y + 7, z, "redstone_lamp") if x0 < x < x1 else None
    for z, way in ((z0, "north"), (z1, "south")):
        p.fill((m - 3, y + 1, z), (m + 3, y + 4, z), "air"); p.link(m, y + 1, z, way, "wl:rail", "wl:rail", "wl:subway", 3)
def station(seed):
    """Another stop on the line. Nobody can get up from here any more."""
    p = W.Piece(seed); m = 10; n = 36; platform(p, 0, 0, 20, n - 1, 0, m); train(p, m - 4 + 2, 0, 9, 18)
    p.fill((m - 2, 5, 9), (m + 2, 5, 26), "air") if False else None
    for x, z in ((2, 3), (18, 12), (2, 24), (18, 31)): p.loot(x, 2, z, p.r.choice(("shop", "police", "military", "hardware")))
    p.loot(m, 1, 20, "medical"); [p.spot(x, 2, z, "sleeper") for x, z in ((4, 10), (16, 6), (16, 22), (4, 29))]; p.spot(m, 1, 14, "sleeper"); p.set(1, 4, 17, "sign_east"); sign(p, 1, 4, 17, "east", "", "OAK STREET", "NO EXIT")
    for z in range(6, 32, 6):
        for x in (1, 19): p.set(x, 2, z, "oak_stairs_" + ("west" if x == 1 else "east"))
    return p
def dig(p, m):
    """The way down from the square, and the hall under it."""
    w = 2 * m + 1; y0 = RAIL
    for x in range(w):
        for z in range(w):
            for y in range(LOW, -W.FOOT): p.b.setdefault((x, y, z), "stone")
    platform(p, 1, 0, w - 2, w - 1, y0, m)
    for i in range(-RAIL):                       # stairs, 3 wide, one down for every step south
        z = 3 + i; y = -i
        if z > w - 3: break
        for x in (3, 4, 5):
            p.set(x, y, z, "stone_brick_stairs_north"); p.set(x, y - 1, z, "stone_bricks") if y - 1 > y0 else None
            for h in range(1, 5): p.set(x, y + h, z, "air") if y + h < 1 or h < 4 else None
        if y < 0:
            for x in (2, 6):
                for h in range(-1, 5): p.set(x, y + h, z, p.r.choice(TILE_)) if y0 + 6 < y + h < 0 else None
            for x in (3, 4, 5): p.set(x, y + 5, z, p.r.choice(DARKW)) if y0 + 6 < y + 5 < 0 else None
    for x in (2, 6): p.fill((x, 1, 3), (x, 1, 8), "iron_bars")
    for z in range(3, 8): [p.set(x, 0, z, "air") for x in (3, 4, 5) if -(z - 3) < 0]
    p.fill((2, 1, 9), (6, 1, 9), "iron_bars"); p.fill((2, 1, 2), (2, 4, 2), "polished_andesite"); p.fill((6, 1, 2), (6, 4, 2), "polished_andesite"); p.fill((2, 5, 2), (6, 5, 2), "blue_concrete"); sign(p, 4, 5, 1, "north", "", "SUBWAY")
    for x, z, k in ((w - 4, 4, "shop"), (w - 4, w - 5, "police"), (3, 2, "home")): p.loot(x, y0 + 2, z, k) if p.get(x, y0 + 1, z) == "smooth_stone" else None
    for x, z in ((w - 5, 9), (w - 5, 18), (m, 6), (m, w - 8), (8, 12)): p.spot(x, y0 + (2 if abs(x - m) > 3 else 1), z, "sleeper")

# ---------------------------------------------------------------- what a whole city looks like
THEMES = {
    "burned": dict(name="Burned", swap={"stone_bricks": ["polished_blackstone_bricks", "blackstone", "stone_bricks"], "cracked_stone_bricks": ["cracked_polished_blackstone_bricks", "blackstone"], "bricks": ["bricks", "blackstone", "polished_blackstone_bricks"], "terracotta": ["blackstone"], "white_concrete": ["light_gray_concrete", "gray_concrete", "white_concrete"],
        "light_gray_concrete": ["gray_concrete", "light_gray_concrete", "black_concrete"], "andesite": ["basalt", "andesite"], "light_gray_terracotta": ["gray_concrete", "light_gray_terracotta"], "brown_terracotta": ["black_concrete"], "white_terracotta": ["gray_concrete", "light_gray_terracotta"], "oak_planks": ["dark_oak_planks", "dark_oak_planks", "coal_block"], "spruce_planks": ["dark_oak_planks", "coal_block"],
        "glass_pane": ["air", "air", "glass_pane"], "light_gray_stained_glass": ["air", "gray_stained_glass", "air"], "gray_stained_glass": ["air", "gray_stained_glass"], "coarse_dirt": ["coarse_dirt", "black_concrete", "gravel"], "dirt": ["coarse_dirt", "tuff"], "gravel": ["gravel", "tuff"], "green_wool": ["black_wool"], "white_wool": ["gray_wool"], "red_wool": ["black_wool", "red_wool"], "bookshelf": ["dark_oak_planks", "cobweb"], "hay": ["coal_block"]}),
    "overgrown": dict(name="Overgrown", swap={"stone_bricks": ["mossy_stone_bricks", "mossy_stone_bricks", "stone_bricks"], "cracked_stone_bricks": ["mossy_stone_bricks"], "cobblestone": ["mossy_cobblestone"], "coarse_dirt": ["grass_block", "grass_block", "coarse_dirt"], "dirt": ["grass_block", "dirt"], "gray_concrete": ["gray_concrete", "gray_concrete", "moss_block", "grass_block"], "gravel": ["moss_block", "gravel"], "smooth_stone": ["smooth_stone", "smooth_stone", "moss_block"],
        "glass_pane": ["glass_pane", "leaves", "air"], "light_gray_stained_glass": ["light_gray_stained_glass", "leaves", "air"], "dead_bush": ["fern", "short_grass"], "short_dry_grass": ["short_grass"], "tall_dry_grass": ["fern"], "campfire": ["short_grass"], "cobweb": ["cobweb", "leaves"]}),
    "military": dict(name="Military", swap={"glass_pane": ["glass_pane", "spruce_planks", "iron_bars"], "light_gray_stained_glass": ["light_gray_stained_glass", "light_gray_stained_glass", "spruce_planks"], "white_wool": ["green_wool", "white_wool"]})}
def themed(p, theme, seed):
    r = random.Random(f"{theme}{seed}"); T = THEMES[theme]["swap"]; loot = {(x, y - 1, z) for x, y, z, k in p.marks}; low = {q[:3] for q in p.links}
    for q, k in list(p.b.items()):
        if q[1] < -1 or q in low or q not in p.b: continue
        if k in T and not (q in p.keep and p.b.get(q) == "air"):
            new = r.choice(T[k])
            if q[1] >= 0 and (full(new) or q not in loot): p.b[q] = new
    solid = lambda x, y, z: full(p.get(x, y, z)); empty = lambda x, y, z: p.get(x, y, z) in (None, "air"); spots = {(x, y + h, z) for x, y, z, k in p.marks for h in (0, 1, 2)}
    tops = [(x, y + 1, z) for (x, y, z), k in list(p.b.items()) if y >= 0 and full(k) and empty(x, y + 1, z) and (x, y + 1, z) not in spots and (x, y + 1, z) not in p.keep and (x, y + 1, z) not in low]
    r.shuffle(tops); flat = p.tall
    if theme == "burned":
        p.marks = [(x, y, z, "loot:ashes" if k in ("loot:home", "loot:office", "loot:shop") and r.random() < .3 else k) for x, y, z, k in p.marks]
        for x, y, z in tops[:len(tops) // 9]: p.set(x, y, z, "gray_carpet") if y + 1 else None
        n = 0
        for x, y, z in tops:
            if n >= 3 or flat: break
            if all(p.get(x + a, y, z + b) in (None, "air", "gray_carpet") for a in (-1, 0, 1) for b in (-1, 0, 1)) and "plank" not in str(p.get(x, y - 1, z)): p.set(x, y, z, "fire"); n += 1
        if not flat:
            for (x, y, z), k in list(p.b.items()):
                if y > 4 and k not in ("air", "barrel") and (x, y, z) not in p.keep and r.random() < .05: p.set(x, y, z, "air")
    if theme == "overgrown":
        for x, y, z in tops[:len(tops) // 3]:
            under = p.get(x, y - 1, z)
            if under in ("grass_block", "moss_block", "dirt"): p.set(x, y, z, r.choice(("short_grass", "short_grass", "fern", "moss_carpet")))
            elif y > 1 and not flat: p.set(x, y, z, "moss_carpet")
            elif r.random() < .2: p.set(x, y, z, "moss_carpet")
        for (x, y, z), k in list(p.b.items()):                       # dead trees live again
            if k.startswith("log_") and y >= 3 and not flat:
                for a, b, c in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, 0, 1), (0, 0, -1), (1, 1, 0), (-1, 1, 0), (0, 1, 1), (0, 1, -1)):
                    if (x + a, y + b, z + c) in p.b and empty(x + a, y + b, z + c) and r.random() < .7 and (x + a, y + b, z + c) not in spots: p.set(x + a, y + b, z + c, "leaves")
        if not flat:                                                 # vines down the walls, bushes along their feet
            walls = [(x, y, z, s) for (x, y, z), k in list(p.b.items()) if y > 3 and full(k) and (x, y, z) not in p.keep for s, (a, b) in SIDES.items() if (x + a, z + b) in {(x + a, z + b)} and empty(x + a, y, z + b) and (x + a, y, z + b) in p.b]
            r.shuffle(walls)
            for x, y, z, s in walls[:len(walls) // 14]:
                a, b = SIDES[s]; back = {"north": "south", "south": "north", "east": "west", "west": "east"}[s]
                for h in range(r.randint(2, 7)):
                    q = (x + a, y - h, z + b)
                    if not empty(*q) or q in spots or q in p.keep or q[1] < 1: break
                    p.set(*q, "vine_" + back)
    if theme == "military" and not flat:
        p.marks = [(x, y, z, "loot:military" if k in ("loot:home", "loot:office", "loot:shop") and r.random() < .22 else k) for x, y, z, k in p.marks]
        roof = [q for q in tops if q[1] > 6]
        for x, y, z in roof[:1]:
            for a, b in ((-1, -1), (0, -1), (1, -1), (-1, 0), (1, 0)): p.set(x + a, y, z + b, "sandstone") if empty(x + a, y, z + b) and solid(x + a, y - 1, z + b) else None
    return p
def road_works(p, theme, seed):
    """Extra things on the streets of a themed city. Every column is on its own, so only things that stand by themselves."""
    r = random.Random(seed * 7 + len(theme)); xs = [q[0] for q in p.b]; zs = [q[2] for q in p.b]; w, n = max(xs), max(zs)
    if theme == "military" and n > 20:
        for z in (6, n - 6):
            for x in range(1, w):
                if abs(x - w // 2) > 1 and p.get(x, 1, z) in (None, "air"): p.set(x, 1, z, r.choice(("sandstone", "sandstone", "light_gray_concrete"))); r.random() < .4 and p.set(x, 2, z, "iron_bars")
    return p

def extend(w):
    """Puts everything into the pools of world.py."""
    P, L = w.POOLS, lambda f, *a: (lambda: f(*a)); add = lambda pool, **k: P[pool].update(k)
    add("lots_d", bank=(3, L(bank, 401)), towers=(3, L(towers, 402)), hospital_2=(2, L(hospital_wing, 403)), hospital_3=(2, L(hospital_tower, 404)), mall_2=(2, L(department_store, 405)), police_2=(2, L(police_hq, 406)))
    add("lots_m", school=(3, L(school, 411)), fire_station=(3, L(fire_station, 412)), hardware=(3, L(hardware, 413)), dealership=(3, L(dealership, 414)), strip_mall=(3, L(strip_mall, 415)), police_3=(2, L(precinct, 416)), jam=(2, L(jam, 417)))
    add("lots_s", hardware_2=(2, L(hardware, 421)), jam_2=(1, L(jam, 422)), fire_station_2=(1, L(fire_station, 423)))
    def deep(kind, seed):
        def f(): p = w.plaza(seed, kind); dig(p, {"park": 15, "square": 13}[kind]); return p
        return f
    P["center"] = {"plaza_1": (1, deep("park", 30)), "plaza_2": (1, deep("square", 31))}
    P["subway"] = {"tunnel_1": (3, L(tunnel, 501, "plain")), "tunnel_2": (3, L(tunnel, 502, "train")), "tunnel_3": (2, L(tunnel, 503, "fallen")), "tunnel_4": (2, L(tunnel, 504, "camp")), "station": (2, L(station, 505))}
    small, house, hi, off, slab, apt = w.small_house, w.house, w.highrise, w.offices, w.slab, w.apartments
    LOTS = {
        "burned": ({"highrise_1": (4, L(hi, 601, 10, True)), "highrise_2": (3, L(hi, 602, 7, True)), "offices": (3, L(off, 603, 6)), "slab": (3, L(slab, 605, 5)), "hospital": (2, L(hospital_wing, 604)), "police": (2, L(police_hq, 607)), "bank": (2, L(bank, 608)), "collapsed": (3, L(collapsed, 609))},
            {"apartments": (4, L(apt, 611, 4)), "school": (3, L(school, 612)), "fire_station": (3, L(fire_station, 613)), "store": (2, L(w.store, 614)), "church": (2, L(w.church, 615)), "dealership": (2, L(dealership, 616)), "collapsed_2": (3, L(collapsed, 617)), "jam": (2, L(jam, 618))},
            {**{f"small_{i}": (4, L(small, 620 + i)) for i in range(4)}, "house": (4, L(house, 625)), "trailers": (3, L(w.trailers, 626)), "hardware": (2, L(hardware, 627)), "gas": (2, L(w.gas, 628))}),
        "overgrown": ({"towers": (4, L(towers, 631)), "highrise": (4, L(hi, 632, 12)), "offices": (3, L(off, 633, 8)), "mall": (3, L(department_store, 634)), "hospital": (2, L(hospital_tower, 635)), "park": (3, L(w.park, 636)), "deck": (2, L(w.deck, 637)), "police": (2, L(w.police, 638))},
            {"apartments": (4, L(apt, 641, 5)), "slab": (3, L(slab, 642, 4)), "school": (3, L(school, 643)), "strip_mall": (3, L(strip_mall, 644)), "clinic": (2, L(w.clinic, 645)), "park_2": (3, L(w.park, 646)), "church": (2, L(w.church, 647)), "garage": (2, L(w.garage, 648))},
            {**{f"small_{i}": (4, L(small, 650 + i)) for i in range(4)}, "house": (4, L(house, 655)), "trailers": (3, L(w.trailers, 656)), "yard": (3, L(w.park, 657)), "hardware": (2, L(hardware, 658))}),
        "military": ({"highrise": (3, L(hi, 661, 9)), "offices": (3, L(off, 662, 7)), "slab": (3, L(slab, 663, 6)), "hospital": (3, L(hospital_wing, 664)), "bank": (2, L(bank, 665)), "barracks": (4, L(barracks, 666)), "checkpoint": (2, L(checkpoint, 667)), "police": (2, L(police_hq, 668))},
            {"apartments": (4, L(apt, 671, 4)), "barracks_2": (3, L(barracks, 672)), "checkpoint_2": (3, L(checkpoint, 673)), "warehouse": (3, L(w.warehouse, 674)), "garage": (2, L(w.garage, 675)), "precinct": (3, L(precinct, 676)), "school": (2, L(school, 677)), "clinic": (2, L(w.clinic, 678))},
            {**{f"small_{i}": (4, L(small, 680 + i)) for i in range(4)}, "house": (3, L(house, 685)), "trailers": (2, L(w.trailers, 686)), "checkpoint_3": (2, L(checkpoint, 687)), "warehouse_2": (2, L(w.warehouse, 688))})}
    LINKS = {f"wl:{k}" for k in ("street_d", "street_m", "street_s", "cross_m", "cross_s", "lots_d", "lots_m", "lots_s")}
    for n, (t, lots) in enumerate(LOTS.items()):
        s = 700 + n * 40
        def dress(f, seed, t=t):
            def g():
                p = f(); q = themed(p, t, seed); q.links = [(*l[:6], l[6] + "_" + t if l[6] in LINKS else l[6], l[7]) for l in q.links]; return road_works(q, t, seed) if q.tall else q
            return g
        w.dressed = lambda f, seed, theme: dress(f, seed, theme)
        pools = {"center": {"plaza": (1, deep("square" if t == "military" else "park", s))},
                 "street_d": {"street_d0": (3, L(w.street, s + 1, "d", 42, (10, 31))), "street_d1": (3, L(w.street, s + 2, "d", 38, (18,)))}, "street_m": {"street_m0": (3, L(w.street, s + 3, "m", 40, (10, 30))), "street_m1": (3, L(w.street, s + 4, "m", 28, (14,)))},
                 "street_s": {"street_s0": (3, L(w.street, s + 5, "s", 38, (9, 28))), "street_s1": (3, L(w.street, s + 6, "s", 24, (12,))), "street_s2": (2, L(w.jog, s + 7, "s", 9, 26))},
                 "cross_m": {"cross_m0": (2, L(w.cross, s + 8, "m", "nesw")), "cross_m1": (4, L(w.cross, s + 9, "m", "nes")), "cross_m2": (4, L(w.cross, s + 10, "m", "new"))}, "cross_s": {"cross_s0": (3, L(w.cross, s + 11, "s", "nes")), "cross_s1": (3, L(w.cross, s + 12, "s", "new")), "cross_s2": (3, L(w.cross, s + 13, "s", "ne")), "cross_s3": (3, L(w.cross, s + 14, "s", "nw")), "cross_s4": (3, L(w.cross, s + 15, "s", "n"))},
                 "lots_d": lots[0], "lots_m": lots[1], "lots_s": lots[2], "gaps": {"alley_1": (1, L(w.alley, s + 16)), "alley_2": (1, L(w.alley, s + 17)), "alley_3": (1, L(w.alley, s + 18, 3))}}
        for pool, pieces in pools.items(): P[f"{pool}_{t}"] = {f"{k}_{t}": (weight, dress(f, s + i)) for i, (k, (weight, f)) in enumerate(pieces.items())}
        for z in "dms": w.FALLBACK[f"lots_{z}_{t}"] = f"gaps_{t}"
        w.STRUCTURES[f"city_{t}"] = (f"center_{t}", 10, 116, LOW, "beard_thin", 3)
    w.STRUCTURES["city"] = ("center", 10, 116, LOW, "beard_thin", 5); w.STRUCTURES["town"] = (*w.STRUCTURES["town"][:5], 9)
    # in every building of a city one of the zombies may be a survivor instead
    def lodged(f, k):
        def g():
            p = f(); r = random.Random("survivor" + k); them = [i for i, m in enumerate(p.marks) if m[3] == "zombie"]
            if them: i = r.choice(them); p.marks[i] = (*p.marks[i][:3], "lucky_survivor")
            return p
        return g
    for pool, pieces in P.items():
        if pool.startswith("lots_"): P[pool] = {k: (n, lodged(f, k)) for k, (n, f) in pieces.items()}
