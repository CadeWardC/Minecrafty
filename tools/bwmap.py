"""Shared Bed Wars map: islands as voxels, layouts, teams and prices.
Used by build_datapack.py (Java) and build_addon.py (Bedrock)."""
import math, random

# name, block colour, text colour, leather rgb, letter
TEAMS = [
    ("Red", "red", "red", 0xB02E26, "R"), ("Blue", "blue", "blue", 0x3C44AA, "B"),
    ("Green", "lime", "green", 0x80C71F, "G"), ("Yellow", "yellow", "yellow", 0xFED83D, "Y"),
    ("Aqua", "light_blue", "aqua", 0x3AB3DA, "A"), ("White", "white", "white", 0xF9FFFE, "W"),
    ("Pink", "pink", "light_purple", 0xF38BAA, "P"), ("Gray", "gray", "dark_gray", 0x474F52, "S"),
    ("Orange", "orange", "gold", 0xF9801D, "O"), ("Purple", "purple", "dark_purple", 0x8932B8, "V"),
    ("Forest", "green", "dark_green", 0x5E7C16, "F"), ("Cyan", "cyan", "dark_aqua", 0x169C9C, "C"),
    ("Brown", "brown", "dark_red", 0x835432, "N"), ("Silver", "light_gray", "gray", 0x9D9D97, "L"),
    ("Magenta", "magenta", "light_purple", 0xC74EBD, "M"), ("Black", "black", "dark_blue", 0x1D1D21, "K"),
]
SURFACE = 64          # y of the top block of every island
LOBBY = (0, 100, -500)

THEMES = {
    "sakura": dict(TOP="grass_block", SUB="dirt", ROCK="stone", DARK="deepslate", PATH="stone_bricks",
                   LOG="cherry_log", LEAF="cherry_leaves", PLANK="cherry_planks", SLAB="cherry_slab",
                   FENCE="cherry_fence", LAMP="lantern", CRYSTAL="amethyst_block", GLOW="sea_lantern",
                   TRIM="polished_deepslate", FLORA=["short_grass", "pink_tulip", "short_grass", "allium"]),
    "frost": dict(TOP="snow_block", SUB="packed_ice", ROCK="calcite", DARK="blue_ice", PATH="polished_andesite",
                  LOG="spruce_log", LEAF="spruce_leaves", PLANK="spruce_planks", SLAB="spruce_slab",
                  FENCE="spruce_fence", LAMP="soul_lantern", CRYSTAL="blue_ice", GLOW="sea_lantern",
                  TRIM="polished_diorite", FLORA=[]),
    "inferno": dict(TOP="crimson_nylium", SUB="netherrack", ROCK="blackstone", DARK="smooth_basalt",
                    PATH="polished_blackstone_bricks", LOG="crimson_stem", LEAF="nether_wart_block",
                    PLANK="crimson_planks", SLAB="crimson_slab", FENCE="crimson_fence", LAMP="lantern",
                    CRYSTAL="magma_block", GLOW="shroomlight", TRIM="gilded_blackstone",
                    FLORA=["crimson_roots", "crimson_fungus"]),
    "desert": dict(TOP="smooth_sandstone", SUB="sandstone", ROCK="red_sandstone", DARK="cut_red_sandstone", PATH="cut_sandstone",
                   LOG="acacia_log", LEAF="acacia_leaves", PLANK="acacia_planks", SLAB="acacia_slab",
                   FENCE="acacia_fence", LAMP="lantern", CRYSTAL="honeycomb_block", GLOW="ochre_froglight",
                   TRIM="chiseled_sandstone", FLORA=[]),
    "lagoon": dict(TOP="moss_block", SUB="dirt", ROCK="prismarine", DARK="dark_prismarine", PATH="prismarine_bricks",
                   LOG="mangrove_log", LEAF="mangrove_leaves", PLANK="warped_planks", SLAB="warped_slab",
                   FENCE="warped_fence", LAMP="soul_lantern", CRYSTAL="lapis_block", GLOW="verdant_froglight",
                   TRIM="dark_prismarine", FLORA=["short_grass", "fern", "azalea"]),
}

class Vox:
    """Sparse voxel grid: (x,y,z) -> (block, props). y=0 is the island surface."""
    def __init__(s, theme, seed):
        s.t = THEMES[theme]; s.b = {}; s.r = random.Random(seed)
    def set(s, x, y, z, block, **p):
        s.b[(x, y, z)] = (s.t.get(block, block), {k.rstrip("_"): str(v) for k, v in p.items()})
    def fill(s, a, b, block, **p):
        for x in range(a[0], b[0] + 1):
            for y in range(a[1], b[1] + 1):
                for z in range(a[2], b[2] + 1): s.set(x, y, z, block, **p)
    def rm(s, a, b):
        for k in [k for k in s.b if all(a[i] <= k[i] <= b[i] for i in range(3))]: del s.b[k]
    def land(s, rad, depth, squash=1.0):
        """Floating island: wobbly round top with a tapering rocky underside."""
        ph = [s.r.uniform(0, 6.28) for _ in range(3)]; R = int(rad + 3)
        for x in range(-R, R + 1):
            for z in range(-R, R + 1):
                a = math.atan2(z, x); d = math.hypot(x, z * squash)
                edge = rad + .9 * math.sin(3 * a + ph[0]) + .6 * math.sin(5 * a + ph[1])
                if d > edge: continue
                f = 1 - (d / edge) ** 1.6
                bottom = 1 + int(depth * f + s.r.random() * 2 * (f + .2) + 1.2 * math.sin(x * .9 + ph[2]) * f)
                s.set(x, 0, z, "TOP")
                for y in range(1, bottom + 1):
                    s.set(x, -y, z, "SUB" if y < 3 else ("DARK" if s.r.random() < .1 + .5 * y / (depth + 3) else "ROCK"))
    def tree(s, x, z, h=5, r=2.6):
        for y in range(1, h + 1): s.set(x, y, z, "LOG", axis="y")
        leaf = s.t["LEAF"]; props = {"persistent": "true"} if leaf.endswith("leaves") else {}
        R = int(r + 1)
        for dx in range(-R, R + 1):
            for dy in range(-1, 3):
                for dz in range(-R, R + 1):
                    if math.hypot(dx, dy * 1.5, dz) <= r + s.r.uniform(-.5, .2) and (x + dx, h + dy, z + dz) not in s.b:
                        s.b[(x + dx, h + dy, z + dz)] = (leaf, dict(props))
    def flora(s, chance, keep):
        if not s.t["FLORA"]: return
        for (x, y, z), (n, _) in list(s.b.items()):
            if y == 0 and n == s.t["TOP"] and (x, 1, z) not in s.b and not keep(x, z) and s.r.random() < chance:
                s.set(x, 1, z, s.r.choice(s.t["FLORA"]))

# Island features, island-local, island faces +z (towards the middle)
ISLAND = dict(gen=(0, 1, -8), spawn=(0, 1, -4), shop=(-6, 1, -5), upg=(6, 1, -5), foot=(0, 1, 5), head=(0, 1, 6))
# Shop chests on the counters, used by the Bedrock addon only. Never next to each other: Bedrock would join them into one double chest
SHOP_CHESTS = [("item", (-5, 1, -6)), ("item", (-5, 1, -4)), ("upg", (5, 1, -6)), ("upg", (5, 1, -4))]

def island(theme, color, seed=7, chests=False):
    v = Vox(theme, seed); v.land(12, 9)
    acc = color + "_concrete"
    v.fill((-1, 0, -6), (1, 0, 10), "PATH")
    # forge pavilion
    v.fill((-2, 0, -10), (2, 0, -6), "PATH"); v.fill((-1, 0, -9), (1, 0, -7), acc); v.set(0, 0, -8, "gold_block")
    for x in (-2, 2):
        for z in (-10, -6):
            v.set(x, 1, z, "TRIM"); v.fill((x, 2, z), (x, 4, z), "LOG", axis="y")
    v.fill((-3, 5, -11), (3, 5, -5), "SLAB", type="bottom"); v.fill((-2, 5, -10), (2, 5, -6), "PLANK")
    v.fill((-1, 6, -9), (1, 6, -7), acc); v.set(0, 7, -8, "GLOW"); v.set(0, 4, -8, "LAMP", hanging="true")
    v.set(-3, 1, -8, "chest", facing="west"); v.set(3, 1, -8, "ender_chest", facing="east")
    # market stalls: item shop on the left, upgrades on the right
    for s in (-1, 1):
        v.fill((min(s*5, s*8), 0, -7), (max(s*5, s*8), 0, -3), "PATH")
        for z in (-7, -3): v.fill((s*8, 1, z), (s*8, 3, z), "FENCE"); v.fill((s*5, 1, z), (s*5, 3, z), "FENCE")
        v.fill((s*8, 1, -6), (s*8, 2, -4), "PLANK")
        for z in range(-7, -2):
            for x in range(5, 9): v.set(s*x, 4, z, acc if z % 2 else "white_concrete")
        v.set(s*7, 3, -5, "LAMP", hanging="true")
        if chests: v.set(s*5, 1, -5, "TRIM")
    for _, (x, y, z) in SHOP_CHESTS if chests else []: v.set(x, y, z, "chest", facing="east" if x < 0 else "west")
    # bed dais
    v.fill((-2, 0, 3), (2, 0, 8), "TRIM"); v.fill((-1, 0, 4), (1, 0, 7), acc)
    v.set(0, 1, 5, color + "_bed", part="foot", facing="south", occupied="false")
    v.set(0, 1, 6, color + "_bed", part="head", facing="south", occupied="false")
    # gate towers and bridge stub
    for x in (-4, 4):
        v.fill((x, 0, 9), (x, 1, 9), "TRIM"); v.fill((x, 2, 9), (x, 4, 9), acc); v.set(x, 5, 9, "GLOW"); v.set(x, 6, 9, "SLAB", type="bottom")
    v.fill((-1, 0, 11), (1, 0, 14), "PLANK")
    for x in (-1, 1): v.set(x, 1, 14, "FENCE"); v.set(x, 2, 14, "LAMP", hanging="false")
    v.tree(-8, 2); v.tree(8, 3, 6, 2.9)
    v.flora(.16, lambda x, z: abs(x) < 3 or (abs(x) > 3 and -8 < z < -2))
    return v

def diamond(theme, seed=11):
    v = Vox(theme, seed); v.land(5.2, 6)
    v.fill((-1, 0, -1), (1, 0, 1), "TRIM"); v.set(0, 0, 0, "diamond_block")
    for x in (-3, 3):
        for z in (-3, 3): v.set(x, 0, z, "TRIM"); v.fill((x, 1, z), (x, 2, z), "FENCE"); v.set(x, 3, z, "LAMP", hanging="false")
    return v

def middle(theme, big, seed=13):
    """Central island: crystal spire, four trees, 2 or 4 emerald altars (on the x, then z axis)."""
    R = 20 if big else 16; g = GEN_MID[big]
    v = Vox(theme, seed); v.land(R, 13)
    for i in range(-R + 2, R - 1):
        for w in (-1, 0, 1): v.set(i, 0, w, "PATH"); v.set(w, 0, i, "PATH")
    for x in range(-6, 7):
        for z in range(-6, 7):
            d = math.hypot(x, z)
            if d <= 5.5: v.set(x, 0, z, "TRIM" if d > 4.4 else "PATH")
    H = 17 if big else 14
    for y in range(1, H + 1):                       # twisting spire
        r = 2.7 * (1 - y / (H + 1)) + .3; ox, oz = .8 * math.cos(y * .55), .8 * math.sin(y * .55)
        for x in range(-4, 5):
            for z in range(-4, 5):
                if math.hypot(x - ox, z - oz) <= r: v.set(x, y, z, "GLOW" if v.r.random() < .16 else "CRYSTAL")
    for k in range(8):                              # lantern pillars around the spire
        a = math.pi / 8 + k * math.pi / 4; x, z = round(6.4 * math.cos(a)), round(6.4 * math.sin(a))
        v.set(x, 0, z, "TRIM"); v.set(x, 1, z, "TRIM"); v.fill((x, 2, z), (x, 3 + k % 2, z), "FENCE"); v.set(x, 4 + k % 2, z, "LAMP", hanging="false")
    for x, z in ([(g, 0), (-g, 0), (0, g), (0, -g)] if big else [(g, 0), (-g, 0)]):
        v.fill((x - 1, 0, z - 1), (x + 1, 0, z + 1), "TRIM"); v.set(x, 0, z, "emerald_block")
    q = round(R * .56)
    for i, (x, z) in enumerate([(q, q), (-q, q), (q, -q), (-q, -q)]): v.tree(x, z, 6 + i % 2, 3.3)
    v.flora(.14, lambda x, z: abs(x) < 3 or abs(z) < 3 or math.hypot(x, z) < 8)
    return v
GEN_MID = {False: 11, True: 14}

def lobby(theme="sakura", seed=17):
    v = Vox(theme, seed); v.land(15, 11)
    for x in range(-15, 16):
        for z in range(-15, 16):
            d = math.hypot(x, z)
            if d <= 6.4: v.set(x, 0, z, "TRIM" if d > 5.4 else "PATH")
    for i in range(16):                             # ring of team colours
        a = i * math.pi / 8; v.set(round(8 * math.cos(a)), 0, round(8 * math.sin(a)), TEAMS[i][1] + "_concrete")
    for x in (-4, 4):
        for z in (-10, -6): v.fill((x, 1, z), (x, 4, z), "LOG", axis="y")
    v.fill((-4, 0, -10), (4, 0, -6), "PATH"); v.fill((-5, 5, -11), (5, 5, -5), "SLAB", type="bottom"); v.fill((-3, 5, -9), (3, 5, -7), "PLANK")
    v.fill((-2, 6, -8), (2, 6, -8), "red_concrete"); v.set(-3, 4, -8, "LAMP", hanging="true"); v.set(3, 4, -8, "LAMP", hanging="true")
    v.tree(-9, 5, 6, 3.2); v.tree(9, 6, 7, 3.4); v.tree(11, -4); v.tree(-11, -3)
    v.flora(.15, lambda x, z: math.hypot(x, z) < 9 or z < -4)
    top = {(x, z) for (x, y, z) in v.b if y == 0}   # invisible fence round the rim
    for x, z in top:
        for dx, dz in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            if (x + dx, z + dz) not in top:
                for y in range(0, 5): v.b.setdefault((x + dx, y, z + dz), ("barrier", {}))
    return v

ROTS = {"south": 0, "west": 1, "north": 2, "east": 3}     # quarter turns clockwise from +z
def rot(x, z, q):
    for _ in range(q): x, z = -z, x
    return x, z

# key -> name, tooltip
LAYOUTS = {
    "classic": ("Classic", "A ring of islands. Diamonds sit between neighbours."),
    "path": ("Diamond Path", "Every island has a diamond island between it and the emeralds."),
    "rush": ("Rush", "Islands close to the middle. Diamonds are out at the edge."),
    "neighbors": ("Neighbors", "Islands come in close pairs, with wide gaps and diamonds between the pairs."),
    "far": ("Far Apart", "Long bridges everywhere. Diamonds circle the middle."),
}
MAX_R = 108           # an island centre this far out still fits inside the area that gets wiped

def layout(kind, n):
    """Island positions for n teams. All coordinates are world x,z of island centres."""
    big = n > 4; full = 2 * math.pi; base = 38 * n / full      # base = tightest ring for n islands
    top = math.pi / 2; ang = [top + full * i / n for i in range(n)]; gap = [top + full * (i + .5) / n for i in range(n)]
    some = gap if n <= 4 else gap[::2]
    if kind == "classic":
        R = max(62 if big else 56, round(base)); dia = [(round(R * (.7 if n <= 8 else .62)), a) for a in some]      # the original maps: keep as is
    elif kind == "path":
        R = max(70 if big else 64, base + 4); inner = 23 if big else 19
        dia = [((inner + R - 15) / 2, a) for a in ang]
    elif kind == "rush":
        R = max(49 if big else 44, base); dia = [(min(R + 26, 116), a) for a in some]
    elif kind == "neighbors":
        near, wide = (34 if n > 3 else 54), 50
        gaps = [near if i % 2 == 0 and i + 1 < n else wide for i in range(n)]
        R = max(62, sum(gaps) / full); near = 2 * math.asin(near / 2 / R); pairs = n // 2
        wide = (full - near * pairs) / (n - pairs); ang, dia, a = [], [], top - near / 2
        for i in range(n):
            ang.append(a)
            if i % 2 == 0 and i + 1 < n: a += near
            else: dia.append((R * (.72 if n < 9 else .9), a + wide / 2)); a += wide
    elif kind == "far":
        R = min(MAX_R, max(62 if big else 56, base) + 26); dia = [(R * .52, a) for a in some]
    at = lambda r, a: (round(r * math.cos(a)), round(r * math.sin(a)))
    teams = []
    for a in ang:
        x, z = at(R, a); f = ("south" if z < 0 else "north") if abs(z) >= abs(x) else ("east" if x < 0 else "west")
        teams.append((x, z, ROTS[f]))
    dia = [at(r, a) for r, a in dia]; g = GEN_MID[big]
    E = max([abs(c) + 17 for t in teams for c in t[:2]] + [abs(c) + 8 for d in dia for c in d])     # reach of the whole map
    assert E <= 126, (kind, n, E)
    return dict(E=E, big=big, teams=teams, dia=dia, eme=[(g, 0), (-g, 0)] + ([(0, g), (0, -g)] if big else []))

# --- shop -------------------------------------------------------------
# key, tab, name, amount, currency, price (solo/doubles), price (3s/4s), tooltip
I, G, D, E = "iron", "gold", "diamond", "emerald"
ITEMS = [
    ("wool", "blocks", "Wool", 16, I, 4, 4, "Great for bridging. Takes your team colour."),
    ("clay", "blocks", "Hardened Clay", 16, I, 12, 12, "Basic block to defend your bed."),
    ("glass", "blocks", "Blast-Proof Glass", 4, I, 12, 12, "Immune to explosions."),
    ("endstone", "blocks", "End Stone", 12, I, 24, 24, "Solid block to defend your bed."),
    ("ladder", "blocks", "Ladder", 8, I, 4, 4, "Save cats stuck in trees."),
    ("planks", "blocks", "Oak Planks", 16, G, 4, 4, "Good against pickaxes."),
    ("obsidian", "blocks", "Obsidian", 4, E, 4, 4, "Extreme protection. Needs a diamond pickaxe."),
    ("stone_sword", "combat", "Stone Sword", 1, I, 10, 10, "Lost on death."),
    ("iron_sword", "combat", "Iron Sword", 1, G, 7, 7, "Lost on death."),
    ("diamond_sword", "combat", "Diamond Sword", 1, E, 3, 4, "Lost on death."),
    ("kbstick", "combat", "Knockback Stick", 1, G, 5, 10, "Knock them into the void."),
    ("arrow", "combat", "Arrows", 6, G, 2, 2, "Ammunition."),
    ("bow", "combat", "Bow", 1, G, 12, 12, "Plain bow."),
    ("bow2", "combat", "Bow (Power I)", 1, G, 20, 20, "Stronger bow."),
    ("bow3", "combat", "Bow (Power I, Punch I)", 1, E, 6, 6, "Knocks enemies off bridges."),
    ("chain", "armor", "Chainmail Armor", 1, I, 30, 40, "Permanent leggings and boots."),
    ("ironarmor", "armor", "Iron Armor", 1, G, 12, 12, "Permanent leggings and boots."),
    ("diaarmor", "armor", "Diamond Armor", 1, E, 6, 6, "Permanent leggings and boots."),
    ("shears", "tools", "Permanent Shears", 1, I, 20, 20, "Cut wool fast. Kept on death."),
    ("speed", "utility", "Speed II (45s)", 1, E, 1, 1, "Potion."),
    ("jump", "utility", "Jump Boost V (45s)", 1, E, 1, 1, "Potion."),
    ("invis", "utility", "Invisibility (30s)", 1, E, 2, 2, "Hides you and your armor until you are hit."),
    ("gapple", "utility", "Golden Apple", 1, G, 3, 3, "Well-rounded healing."),
    ("bedbug", "utility", "Bed Bug", 1, I, 30, 30, "Throw it to spawn a silverfish for 15s."),
    ("golem", "utility", "Dream Defender", 1, I, 120, 120, "Iron golem that guards your base for 4 minutes."),
    ("fireball", "utility", "Fireball", 1, I, 40, 40, "Right-click to launch. Breaks blocks and bridges."),
    ("tnt", "utility", "TNT", 1, G, 4, 8, "Lights itself when placed."),
    ("pearl", "utility", "Ender Pearl", 1, E, 4, 4, "The quickest way to an enemy base."),
    ("water", "utility", "Water Bucket", 1, G, 3, 6, "Protects against explosions."),
    ("egg", "utility", "Bridge Egg", 1, E, 1, 2, "Builds a bridge behind it as it flies."),
    ("milk", "utility", "Magic Milk", 1, G, 4, 4, "Enemy traps ignore you for 30s."),
    ("sponge", "utility", "Sponge", 4, G, 3, 6, "Soaks up water."),
    ("tower", "utility", "Popup Tower", 1, I, 24, 24, "Builds a wool tower in front of you."),
]
QUICK = ["wool", "endstone", "stone_sword", "iron_sword", "ironarmor", "shears", "fireball", "tnt", "bow", "arrow", "gapple", "planks"]
PICKS = [("Wooden Pickaxe", "wooden_pickaxe", I, 10, 1), ("Iron Pickaxe", "iron_pickaxe", I, 10, 2),
         ("Golden Pickaxe", "golden_pickaxe", G, 3, 3), ("Diamond Pickaxe", "diamond_pickaxe", G, 6, 3)]
AXES = [("Wooden Axe", "wooden_axe", I, 10, 1), ("Stone Axe", "stone_axe", I, 10, 1),
        ("Iron Axe", "iron_axe", I + "", 0, 2), ("Diamond Axe", "diamond_axe", G, 6, 3)]
AXES[2] = ("Iron Axe", "iron_axe", G, 3, 2)
# key, name, level names, costs small, costs big, tooltip
UPGRADES = [
    ("sharp", "Sharpened Swords", [4], [8], "Sharpness I on every sword your team holds."),
    ("prot", "Reinforced Armor", [2, 4, 8, 16], [5, 10, 20, 30], "Protection on all armor, up to IV."),
    ("haste", "Maniac Miner", [2, 4], [4, 6], "Permanent Haste for your team."),
    ("forge", "Forge", [2, 4, 6, 8], [4, 8, 12, 16], "I: +50%  II: +100%  III: emeralds  IV: +200%"),
    ("pool", "Heal Pool", [1], [3], "Regeneration near your base."),
    ("dragon", "Dragon Buff", [5], [5], "One extra dragon in sudden death."),
]
TRAPS = [("It's a Trap!", "Blindness and Slowness for 8s."), ("Counter-Offensive", "Speed II and Jump II for allies for 15s."),
         ("Alarm Trap", "Reveals invisible enemies."), ("Miner Fatigue", "Mining Fatigue for 10s.")]
TRAP_COST = [1, 2, 4]
# forge level -> rate %, iron cap, gold cap, emeralds per drop
FORGE = [(100, 32, 8, 0), (150, 41, 14, 0), (200, 48, 21, 0), (200, 64, 29, 1), (300, 120, 80, 2)]
DIAMOND = [(30, 4), (24, 6), (12, 8)]      # seconds, cap per tier
EMERALD = [(70, 4), (50, 6), (30, 8)]
EVENTS = [(360, "Diamond II"), (720, "Emerald II"), (1080, "Diamond III"), (1440, "Emerald III"),
          (1800, "Beds gone"), (2400, "Sudden Death"), (3000, "Game End")]
TOWER_WALL = [(x, z) for x in range(-1, 2) for z in range(-1, 2) if (x, z) != (0, 0)]
