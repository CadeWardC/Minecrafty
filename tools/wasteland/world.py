"""The wasteland world, shared by both editions: every ruin block by block, what is in the containers, and where things stand.
Run `python world.py out.png` for a picture of all ruins."""
import json, random, sys
import nbt, nuclear, people
sys.modules["world"] = sys.modules[__name__]

# ---------------------------------------------------------------- blocks: our name -> (java, bedrock). A string means both use minecraft:<string>
SAME = """stone_bricks cracked_stone_bricks cobblestone mossy_cobblestone smooth_stone andesite polished_andesite tuff gravel coarse_dirt dirt sand gray_concrete light_gray_concrete white_concrete black_concrete
yellow_concrete red_concrete cyan_terracotta brown_terracotta orange_terracotta red_terracotta white_terracotta light_gray_terracotta oak_planks spruce_planks dark_oak_planks bookshelf crafting_table glass
light_gray_stained_glass gray_stained_glass iron_bars glass_pane oak_fence redstone_lamp cobbled_deepslate blackstone gray_wool green_wool white_wool red_wool polished_blackstone sandstone short_dry_grass tall_dry_grass air
blue_concrete green_concrete black_wool blue_wool obsidian reinforced_deepslate iron_block gold_block coal_block moss_block moss_carpet gray_carpet mossy_stone_bricks polished_blackstone_bricks cracked_polished_blackstone_bricks short_grass fern stone grass_block lime_concrete""".split()
BLOCKS = {k: ((k, {}), (k, {})) for k in SAME}
BLOCKS |= {"bricks": (("bricks", {}), ("brick_block", {})), "terracotta": (("terracotta", {}), ("hardened_clay", {})), "cobweb": (("cobweb", {}), ("web", {})), "dead_bush": (("dead_bush", {}), ("deadbush", {})),
    "water": (("water", {"level": "0"}), ("water", {"liquid_depth": 0})), "furnace": (("furnace", {"facing": "north", "lit": "false"}), ("furnace", {"minecraft:cardinal_direction": "north"})), "cauldron": (("cauldron", {}), ("cauldron", {"cauldron_liquid": "water", "fill_level": 0})),
    "barrel": (("barrel", {"facing": "up", "open": "false"}), ("barrel", {"facing_direction": 1, "open_bit": nbt.Byte(0)})), "campfire": (("campfire", {"facing": "north", "lit": "false", "signal_fire": "false", "waterlogged": "false"}), ("campfire", {"minecraft:cardinal_direction": "north", "extinguished": nbt.Byte(1)})),
    "fire": (("campfire", {"facing": "north", "lit": "true", "signal_fire": "false", "waterlogged": "false"}), ("campfire", {"minecraft:cardinal_direction": "north", "extinguished": nbt.Byte(0)})), "lantern": (("lantern", {"hanging": "false", "waterlogged": "false"}), ("lantern", {"hanging": nbt.Byte(0)})),
    "hay": (("hay_block", {"axis": "y"}), ("hay_block", {"deprecated": 0, "pillar_axis": "y"})), "slab": (("smooth_stone_slab", {"type": "bottom", "waterlogged": "false"}), ("smooth_stone_slab", {"minecraft:vertical_half": "bottom"})),
    "cobble_slab": (("cobblestone_slab", {"type": "bottom", "waterlogged": "false"}), ("cobblestone_slab", {"minecraft:vertical_half": "bottom"})), "plank_slab": (("oak_slab", {"type": "bottom", "waterlogged": "false"}), ("oak_slab", {"minecraft:vertical_half": "bottom"}))}
BLOCKS |= {"quartz_block": (("quartz_block", {}), ("quartz_block", {"pillar_axis": "y"})), "basalt": (("basalt", {"axis": "y"}), ("basalt", {"pillar_axis": "y"})), "rail": (("rail", {"shape": "north_south", "waterlogged": "false"}), ("rail", {"rail_direction": 0})), "sand_slab": (("sandstone_slab", {"type": "bottom", "waterlogged": "false"}), ("sandstone_slab", {"minecraft:vertical_half": "bottom"})),
    "leaves": (("oak_leaves", {"distance": "7", "persistent": "true", "waterlogged": "false"}), ("oak_leaves", {"persistent_bit": nbt.Byte(1), "update_bit": nbt.Byte(0)}))}
for d, face, bit in (("north", 2, 4), ("south", 3, 1), ("west", 4, 2), ("east", 5, 8)):
    BLOCKS[f"sign_{d}"] = (("oak_wall_sign", {"facing": d, "waterlogged": "false"}), ("wall_sign", {"facing_direction": face}))
    BLOCKS[f"vine_{d}"] = (("vine", {q: "true" if q == d else "false" for q in ("north", "south", "west", "east", "up")}), ("vine", {"vine_direction_bits": bit}))      # d: the side its wall is on
BLOCKS |= {"lantern_up": (("lantern", {"hanging": "true", "waterlogged": "false"}), ("lantern", {"hanging": nbt.Byte(1)})), "uranium_ore": (("emerald_ore", {}), ("wl:uranium_ore", {})),
    "street_lamp": (("waxed_weathered_copper_bulb", {"lit": "false", "powered": "false"}), ("waxed_weathered_copper_bulb", {"lit": nbt.Byte(0), "powered_bit": nbt.Byte(0)}))}      # street lamps come on when somebody fixes the city's power station
for a in "xyz": BLOCKS[f"log_{a}"] = (("oak_log", {"axis": a}), ("oak_log", {"pillar_axis": a}))
for i, (d, face) in enumerate((("east", 5), ("west", 4), ("south", 3), ("north", 2))):
    for s in ("stone_brick", "brick", "oak", "spruce"): BLOCKS[f"{s}_stairs_{d}"] = ((f"{s}_stairs", {"facing": d, "half": "bottom", "shape": "straight", "waterlogged": "false"}), (f"{s}_stairs", {"weirdo_direction": i, "upside_down_bit": nbt.Byte(0)}))
    BLOCKS[f"ladder_{d}"] = (("ladder", {"facing": d, "waterlogged": "false"}), ("ladder", {"facing_direction": face}))
THIN = {"glass_pane", "iron_bars", "oak_fence"}; NOTFULL = THIN | {"air", "cobweb", "dead_bush", "water", "campfire", "fire", "lantern", "lantern_up", "slab", "cobble_slab", "plank_slab", "short_dry_grass", "tall_dry_grass", "cauldron", "moss_carpet", "gray_carpet", "short_grass", "fern", "rail", "sand_slab"}
full = lambda k: k is not None and k not in NOTFULL and "stairs" not in k and not k.startswith(("ladder", "sign", "vine"))
SIDES = {"north": (0, -1), "south": (0, 1), "west": (-1, 0), "east": (1, 0)}

# ---------------------------------------------------------------- containers
ROLLS = dict(ashes=(3, 5), kitchen=(2, 4), home=(2, 4), office=(2, 3), shop=(3, 5), medical=(2, 4), police=(3, 5), military=(3, 6), garage=(2, 4), oil=(1, 2), farm=(3, 5), hangar=(3, 5), hardware=(3, 6), vault=(4, 6), crash=(3, 5), reactor=(2, 4), bunker=(4, 6))
# kind -> [(item, weight, min, max)]. Ours by their key, the game's own with "minecraft:" in front
M = "minecraft:"
LOOT = {
    "kitchen":  [(M+"bread", 20, 1, 3), (M+"baked_potato", 15, 1, 4), (M+"apple", 12, 1, 3), (M+"cooked_beef", 6, 1, 2), (M+"potato", 8, 1, 3), (M+"carrot", 8, 1, 3), (M+"bowl", 6, 1, 1), (M+"bone_meal", 5, 1, 3), ("scrap", 12, 1, 3), (M+"coal", 8, 1, 4), ("fat", 6, 1, 3), ("copper_wire", 5, 2, 5)],
    "home":     [("scrap", 20, 1, 4), (M+"leather", 10, 1, 3), (M+"string", 10, 1, 4), (M+"paper", 10, 1, 4), (M+"torch", 12, 2, 6), (M+"stick", 8, 2, 6), ("bandage", 8, 1, 2), (M+"glass", 6, 1, 4), (M+"oak_sapling", 4, 1, 2), (M+"bread", 8, 1, 2), ("ammo_pistol", 6, 4, 12), ("ammo_shell", 4, 2, 6), ("copper_wire", 9, 2, 6), ("old_tire", 4, 1, 1), ("cable", 3, 1, 3)],
    "office":   [(M+"paper", 20, 2, 6), ("scrap", 18, 1, 4), (M+"redstone", 14, 1, 5), (M+"copper_ingot", 10, 1, 4), (M+"iron_ingot", 8, 1, 3), (M+"glass", 8, 1, 4), ("battery", 3, 1, 1), ("lens", 4, 1, 1), ("bandage", 5, 1, 1), ("circuit", 9, 1, 2), ("copper_wire", 14, 3, 9), ("cable", 6, 1, 4), ("plastic", 8, 1, 3), ("motor", 3, 1, 1)],
    "shop":     [(M+"bread", 12, 1, 4), (M+"apple", 10, 1, 4), (M+"torch", 12, 4, 10), (M+"string", 8, 1, 4), (M+"bucket", 5, 1, 1), (M+"glass", 6, 2, 6), ("scrap", 12, 2, 5), ("bandage", 8, 1, 2), (M+"coal", 8, 2, 6), (M+"leather", 8, 1, 4), ("ammo_pistol", 6, 6, 16), (M+"wheat_seeds", 6, 2, 6), ("copper_wire", 6, 2, 6), ("silicon", 4, 1, 2), ("lamp", 4, 1, 2), ("plastic", 7, 1, 3)],
    "medical":  [("bandage", 40, 1, 3), ("medkit", 15, 1, 1), ("painkillers", 12, 1, 2), ("adrenaline", 5, 1, 1), (M+"paper", 10, 1, 4), (M+"string", 12, 1, 4), (M+"golden_apple", 3, 1, 1), (M+"glass", 8, 1, 3), (M+"redstone", 5, 1, 3), ("scrap", 7, 1, 2)],
    "police":   [("ammo_pistol", 24, 10, 28), ("ammo_shell", 16, 4, 12), ("ammo_magnum", 10, 4, 10), ("ammo_rifle", 8, 8, 16), ("pistol", 9, 1, 1), ("pump", 4, 1, 1), ("smg", 3, 1, 1), ("magnum", 2, 1, 1), ("magazine", 6, 1, 2), ("trigger", 5, 1, 1), ("barrel", 5, 1, 1), ("red_dot", 3, 1, 1), ("bandage", 6, 1, 2), (M+"iron_helmet", 3, 1, 1), (M+"iron_chestplate", 2, 1, 1), ("barricade_steel", 5, 2, 4), ("circuit", 4, 1, 1), ("spotlight", 2, 1, 1), ("flashlight", 4, 1, 1), ("silencer", 2, 1, 1), ("plastic_chestplate", 1, 1, 1), ("ammo_shock", 3, 6, 14), ("bolt", 2, 1, 1)],
    "military": [("ammo_rifle", 24, 12, 32), ("ammo_magnum", 8, 6, 14), ("ammo_shell", 10, 6, 14), ("rifle", 4, 1, 1), ("hunting", 3, 1, 1), ("auto_shotgun", 2, 1, 1), ("lmg", 1, 1, 1), ("compact", 4, 1, 1), ("scope", 4, 1, 1), ("sniper4", 3, 1, 1), ("sniper", 2, 1, 1), ("receiver", 7, 1, 2), ("barrel", 8, 1, 2), ("steel", 14, 2, 6), ("medkit", 7, 1, 1), ("mine", 6, 1, 3), ("wire", 5, 2, 5), ("turret", 2, 1, 1), (M+"gunpowder", 10, 3, 8), (M+"iron_chestplate", 3, 1, 1), ("circuit", 6, 1, 2), ("spotlight", 3, 1, 1), ("generator", 1, 1, 1), ("fence", 3, 2, 4), ("launcher", 1, 1, 1), ("grenade", 4, 1, 4), ("pipe_bomb", 5, 1, 2), ("ammo_ap", 5, 8, 18), ("ammo_fire", 4, 8, 18), ("laser", 2, 1, 1), ("ext_mag", 3, 1, 1), ("silencer", 1, 1, 1), ("rifled_barrel", 4, 1, 1), ("bolt", 4, 1, 1), ("transformer", 2, 1, 1)],
    "garage":   [("scrap", 26, 2, 7), ("steel", 12, 1, 3), ("empty_can", 10, 1, 2), ("fuel_can", 9, 1, 1), ("repair_kit", 9, 1, 2), ("wheel", 9, 1, 2), ("battery", 6, 1, 1), ("engine", 4, 1, 1), ("chassis", 3, 1, 1), ("wing", 1, 1, 1), ("propeller", 1, 1, 1), ("rotor", 1, 1, 1), (M+"iron_ingot", 8, 1, 3), (M+"raw_iron", 6, 2, 5), (M+"redstone", 6, 1, 4), (M+"leather", 6, 1, 3), ("old_tire", 20, 1, 4), ("acid", 7, 1, 1), ("copper_wire", 10, 2, 7), ("cable", 5, 1, 4), ("generator", 2, 1, 1), ("flashlight", 3, 1, 1), ("plastic", 5, 1, 3), ("gearbox", 6, 1, 1), ("suspension", 6, 1, 1), ("v8", 1, 1, 1), ("motor", 4, 1, 1)],
    "hangar":   [("scrap", 18, 2, 6), ("steel", 16, 2, 6), ("fuel_can", 14, 1, 2), ("empty_can", 8, 1, 2), ("repair_kit", 14, 1, 2), ("wing", 9, 1, 1), ("propeller", 6, 1, 1), ("rotor", 5, 1, 1), ("engine", 6, 1, 1), ("battery", 6, 1, 1), ("ammo_rifle", 5, 8, 20), ("copper_wire", 10, 4, 10), ("circuit", 6, 1, 2), ("old_tire", 8, 1, 3), ("cable", 6, 2, 5), ("generator", 3, 1, 1), ("turbine", 4, 1, 1), ("landing_gear", 7, 1, 1), ("control_panel", 7, 1, 1), ("motor", 4, 1, 1), ("transformer", 3, 1, 1)],
    "oil":      [("crude_oil", 40, 1, 2), ("empty_can", 12, 1, 1), ("scrap", 12, 1, 3), ("old_tire", 8, 1, 2)],
    "farm":     [(M+"wheat_seeds", 16, 2, 6), (M+"potato", 14, 2, 5), (M+"carrot", 14, 2, 5), (M+"beetroot_seeds", 6, 2, 5), (M+"oak_sapling", 8, 1, 3), (M+"bone_meal", 10, 2, 6), (M+"leather", 12, 2, 5), ("fat", 14, 2, 5), (M+"bucket", 5, 1, 1), ("scrap", 10, 1, 4), ("ammo_shell", 6, 2, 8), (M+"wheat", 8, 2, 6), ("old_tire", 7, 1, 2)],
    "hardware": [("steel", 16, 1, 4), ("scrap", 16, 2, 6), (M+"stick", 10, 4, 10), ("copper_wire", 14, 4, 12), ("cable", 10, 2, 6), ("repair_kit", 10, 1, 2), ("motor", 5, 1, 1), ("transformer", 3, 1, 1), ("circuit", 6, 1, 2), (M+"glass", 8, 2, 6), ("rubber", 9, 1, 4), ("silicon", 7, 1, 3), (M+"torch", 8, 4, 12), ("barricade_wood", 7, 2, 5), ("barricade_steel", 5, 2, 4), ("wire", 5, 2, 4), ("lamp", 5, 1, 2), ("battery", 4, 1, 1), ("flashlight", 4, 1, 1), ("tripwire", 4, 2, 4), (M+"iron_pickaxe", 3, 1, 1), (M+"redstone", 8, 2, 6)],
    "vault":    [("scrap", 26, 16, 40), (M+"gold_ingot", 18, 4, 10), (M+"diamond", 10, 1, 4), (M+"emerald", 10, 2, 6), ("lmg", 4, 1, 1), ("rifle", 6, 1, 1), ("sniper", 5, 1, 1), ("laser", 5, 1, 1), ("ammo_ap", 9, 16, 32), ("circuit", 8, 3, 6), ("medkit", 7, 1, 2), (M+"golden_apple", 5, 1, 2)],
    "crash":    [("titanium", 26, 1, 3), ("raw_titanium", 12, 1, 3), ("scrap", 14, 3, 8), ("steel", 10, 2, 5), ("wing", 5, 1, 1), ("landing_gear", 5, 1, 1), ("turbine", 4, 1, 1), ("control_panel", 5, 1, 1), ("copper_wire", 10, 4, 10), ("circuit", 7, 1, 3), ("bandage", 9, 1, 3), ("medkit", 4, 1, 1), (M+"leather", 7, 1, 4), (M+"bread", 8, 1, 4), ("plastic", 9, 2, 5)],
    "reactor":  [("railgun", 3, 1, 1), ("ammo_slug", 5, 4, 10), ("uranium", 18, 1, 3), ("uranium_rod", 3, 1, 1), ("hazard_helmet", 5, 1, 1), ("hazard_chestplate", 4, 1, 1), ("hazard_leggings", 4, 1, 1), ("hazard_boots", 5, 1, 1), ("transformer", 9, 1, 1), ("motor", 8, 1, 2), ("circuit", 12, 1, 3), ("copper_wire", 12, 4, 12), ("plastic", 10, 2, 5), ("rubber", 9, 2, 5), ("control_panel", 5, 1, 1), ("titanium", 6, 1, 2), ("painkillers", 7, 1, 2)],
    "bunker":   [("rocket", 7, 1, 1), ("sniper12", 5, 1, 1), ("sniper", 5, 1, 1), ("ammo_rocket", 9, 2, 5), ("titanium", 16, 3, 7), ("uranium_rod", 6, 1, 1), ("lmg", 5, 1, 1), ("rifle", 6, 1, 1), ("hunting", 5, 1, 1), ("auto_shotgun", 5, 1, 1), ("launcher", 5, 1, 1), ("grenade", 9, 3, 8), ("ammo_ap", 10, 16, 40), ("ammo_fire", 8, 16, 40), ("ammo_rifle", 12, 24, 64), ("medkit", 9, 1, 2), ("adrenaline", 6, 1, 3), ("turret", 5, 1, 1), ("transformer", 7, 1, 2), ("titanium_helmet", 2, 1, 1), ("titanium_chestplate", 2, 1, 1), ("titanium_leggings", 2, 1, 1), ("titanium_boots", 2, 1, 1), ("generator", 4, 1, 1), ("v8", 4, 1, 1), ("turbine", 4, 1, 1), (M+"golden_apple", 5, 1, 2)],
    "ashes":    [("flamer", 4, 1, 1), ("ammo_flame", 16, 20, 50), ("molotov", 12, 1, 2), ("fuel_can", 12, 1, 1), ("fat", 12, 2, 5), ("scrap", 20, 2, 6), ("ammo_fire", 8, 8, 18), (M+"coal", 14, 2, 8), ("bandage", 8, 1, 2), ("steel", 8, 1, 3)],
}
KINDS = list(LOOT); SPOTS = ["zombie", "buggy", "truck", "bike", "muscle", "van", "armored", "heli", "chopper", "plane", "cargo"]
POSTS = ["haven", "guns", "garage", "doctor", "guard"]       # in a safe zone: its middle, and where its people stand
# A chance of something rare: kind of spot -> (what, percent, what stands there otherwise). They come after the others, so that spots in worlds from before keep their number
LUCKY = {"lucky_garage": ("ebike", 15, "buggy"), "lucky_gas": ("ebike", 12, None), "lucky_deck": ("ecar", 25, "muscle"), "lucky_mall": ("ecar", 15, None)}
ALL_SPOTS = [*SPOTS, *POSTS, *LUCKY, "gas_pump"]
LUCKY |= {"lucky_dealer": ("ecar", 35, "muscle"), "lucky_base": ("armored", 30, None)}; FIXED = [*nuclear.FIXED]      # FIXED: machines that belong to a place
ALL_SPOTS += ["lucky_dealer", "lucky_base", "vault_lock", "sleeper", "rad", "grid", "keypad", "oil_pump", "lucky_survivor"]
LUCKY |= {"lucky_survivor": ("survivor", people.SURVIVOR["chance"], "zombie")}      # somebody who holds out in a city, or one more of them
WRECK_HP = (20, 70); WRECK_FUEL = (0, 250)      # cars found in garages: a little health and a few blocks of fuel

# ---------------------------------------------------------------- drawing
class Piece:
    def __init__(self, seed): self.b, self.marks, self.links, self.r = {}, [], [], random.Random(seed); self.keep = set(); self.tall = 0; self.signs = {}
    def set(self, x, y, z, k): self.b[x, y, z] = k
    def get(self, x, y, z): return self.b.get((x, y, z))
    def fill(self, a, b, k):
        for x in range(a[0], b[0] + 1):
            for y in range(a[1], b[1] + 1):
                for z in range(a[2], b[2] + 1): self.b[x, y, z] = self.r.choice(k) if isinstance(k, list) else k
    def shell(self, a, b, k):
        for x in range(a[0], b[0] + 1):
            for y in range(a[1], b[1] + 1):
                for z in range(a[2], b[2] + 1):
                    if x in (a[0], b[0]) or z in (a[2], b[2]): self.b[x, y, z] = self.r.choice(k) if isinstance(k, list) else k
    def loot(self, x, y, z, kind): self.b[x, y, z] = "barrel"; self.marks.append((x, y, z, "loot:" + kind)); self.keep.add((x, y, z))
    def spot(self, x, y, z, what): self.marks.append((x, y, z, what))
    def box(self): return [max(p[i] for p in self.b) + 1 for i in range(3)]
    def link(self, x, y, z, way, name, target, pool, first=0): self.b.setdefault((x, y, z), "air"); self.links.append((x, y, z, way, name, target, pool, first))
    def clear(self, up=3, least=12):
        """Everything above the ground that is not built on becomes air, so hills don't fill the rooms. Below it goes a foundation, so nothing hangs in the air."""
        h = max(max(q[1] for q in self.b) + up, least); ground = {(x, z) for x, y, z in self.b if y == 0}
        for x, z in ground:
            edge = any((x + a, z + b) not in ground for a, b in ((0, 1), (1, 0), (0, -1), (-1, 0)))
            for y in range(1, h): self.b.setdefault((x, y, z), "air")
            for y in range(-FOOT, 0): self.b.setdefault((x, y, z), self.r.choice(("cobblestone", "stone_bricks", "cobblestone", "cracked_stone_bricks")) if edge else "dirt")
FOOT = 8                                         # how deep the ground under a building reaches

WALLS = {"stone": ["stone_bricks"] * 3 + ["cracked_stone_bricks"] * 2, "brick": ["bricks"] * 5 + ["terracotta"], "white": ["white_concrete"] * 4 + ["light_gray_concrete"], "gray": ["light_gray_concrete"] * 4 + ["andesite"], "clay": ["light_gray_terracotta"] * 4 + ["brown_terracotta"], "metal": ["polished_andesite"] * 3 + ["andesite"], "marble": ["quartz_block"] * 5 + ["white_concrete"], "bunker": ["gray_concrete"] * 5 + ["cobbled_deepslate"]}
RUBBLE = ["cobblestone", "gravel", "cobble_slab", "cobblestone", "andesite", "slab"]

def building(p, x0, z0, x1, z1, floors, wall, floor="oak_planks", window="glass_pane", doors=("north",), tall=False, stairs=True, step=2):
    """Walls, floors, windows, openings and a flight of stairs per storey. Every storey is 4 high."""
    w = WALLS[wall]
    for f in range(floors):
        F = f * 4; p.fill((x0, F, z0), (x1, F, z1), floor); p.shell((x0, F, z0), (x1, F + 3, z1), w)
        for x in range(x0 + 2, x1 - 1):
            if (x - x0) % step == 0:
                for z in (z0, z1):
                    for y in ((F + 2, F + 3) if tall else (F + 2,)): p.set(x, y, z, window if p.r.random() < .6 else "air")
        for z in range(z0 + 2, z1 - 1):
            if (z - z0) % step == 0:
                for x in (x0, x1):
                    for y in ((F + 2, F + 3) if tall else (F + 2,)): p.set(x, y, z, window if p.r.random() < .6 else "air")
    T = floors * 4; p.fill((x0, T, z0), (x1, T, z1), w); p.shell((x0, T + 1, z0), (x1, T + 1, z1), w)
    mx, mz = (x0 + x1) // 2, (z0 + z1) // 2
    for d in doors:
        for y in (1, 2, 3):
            for i in (0, 1):
                if d in ("north", "south"): p.set(mx + i, y, z0 if d == "north" else z1, "air")
                else: p.set(x0 if d == "west" else x1, y, mz + i, "air")
    if stairs:
        for f in range(floors):                      # the last flight leads to the roof
            F, up = f * 4, f % 2 == 0; x = x0 + 1 + f % 2
            for i in range(4):
                z = z0 + 2 + i if up else z0 + 5 - i
                p.set(x, F + 1 + i, z, "stone_brick_stairs_" + ("south" if up else "north")); p.keep.add((x, F + 1 + i, z))
                if i < 3: p.set(x, F + 4, z, "air"); p.keep.add((x, F + 4, z))
                for y in range(F + 2 + i, F + 5 + i): p.keep.add((x, y, z))
            for zz in (z0 + 1, z0 + 6):
                for xx in (x0 + 1, x0 + 2): p.keep.add((xx, F, zz)); p.keep.add((xx, F + 4, zz)); p.keep.add((xx, F + 1, zz))

def decay(p, x0, z0, x1, z1, top, hits, big=3.2):
    """Bites chunks out of a building, mostly high up, and lets the rubble lie around."""
    for _ in range(hits):
        side = p.r.random() < .75; cx, cz = p.r.uniform(x0, x1), p.r.uniform(z0, z1); cy = top - abs(p.r.gauss(0, top * .35)); R = p.r.uniform(1.6, big)
        if side:
            if p.r.random() < .5: cx = p.r.choice((x0, x1))
            else: cz = p.r.choice((z0, z1))
        gone = 0
        for (x, y, z), k in list(p.b.items()):
            if y < 1 or k == "air" or (x, y, z) in p.keep: continue
            if ((x - cx) ** 2 + ((y - cy) * .9) ** 2 + (z - cz) ** 2) ** .5 < R * p.r.uniform(.75, 1.1): p.set(x, y, z, "air"); gone += 1
        for _ in range(gone // 9):
            x, z = round(cx + p.r.gauss(0, 2.5)), round(cz + p.r.gauss(0, 2.5))
            if (x, 0, z) not in p.b: continue
            y = int(cy)
            while y > 1 and not full(p.get(x, y - 1, z)): y -= 1
            if p.get(x, y, z) in (None, "air") and (x, y, z) not in p.keep and full(p.get(x, y - 1, z)) and p.get(x, y - 1, z) not in ("gravel",): p.set(x, y, z, p.r.choice(RUBBLE))

def free(p, x0, z0, x1, z1, y, wall=True):
    """Places on a floor where something can stand, at the walls first."""
    out = []
    for x in range(x0 + 1, x1):
        for z in range(z0 + 1, z1):
            if p.get(x, y, z) in (None, "air") and p.get(x, y + 1, z) in (None, "air") and full(p.get(x, y - 1, z)) and (x, y, z) not in p.keep and (x, y - 1, z) not in p.keep:
                n = [p.get(x + dx, y, z + dz) for dx, dz in SIDES.values()]
                if (sum(full(k) for k in n) in (1, 2)) == wall and any(k in (None, "air") for k in n): out.append((x, y, z))
    p.r.shuffle(out); return out
def furnish(p, x0, z0, x1, z1, floors, kinds, per=1, props=("bookshelf", "crafting_table", "cauldron", "cobweb", "plank_slab"), n=5, dead=.5):
    for f in range(floors):
        y = f * 4 + 1; s = free(p, x0, z0, x1, z1, y)
        for i in range(per + (p.r.random() < .4)):
            if s: p.loot(*s.pop(), p.r.choice(kinds))
        for _ in range(n):
            if s: p.set(*s.pop(), p.r.choice(props))
        s = free(p, x0, z0, x1, z1, y, False)
        if s and p.r.random() < dead: p.spot(*s.pop(), "zombie")
        if s and p.r.random() < .5: p.set(*s.pop(), "cobweb")

CAR = ["red_terracotta", "cyan_terracotta", "orange_terracotta", "white_terracotta", "light_gray_concrete", "brown_terracotta"]
def wreck(p, x, z, along="z", y=1, loot=None):
    """A burnt-out car, 3 wide and 5 long."""
    col = p.r.choice(CAR); at = lambda a, b: (x + a, z + b) if along == "z" else (x + b, z + a)
    for a in range(3):
        for b in range(5):
            X, Z = at(a, b); tire = a != 1 and b in (0, 4)
            if tire: p.set(X, y, Z, "black_concrete" if p.r.random() < .8 else "air")
            else: p.set(X, y, Z, col if p.r.random() < .9 else "iron_bars")
            if 1 <= b <= 3: p.set(X, y + 1, Z, p.r.choice(["gray_stained_glass", "gray_stained_glass", "iron_bars", "air"]) if a != 1 or b != 2 else "slab")
    if loot: X, Z = at(1, 4); p.loot(X, y, Z, loot)

# ---------------------------------------------------------------- lots: a piece of ground with a building on it. Its front faces north, where the street is
N = 25; A, Z = 4, 20
def tile(seed, lot="gray_concrete"):
    """A lot of 19 x 19 with a sidewalk around the 17 x 17 that are built on."""
    p = Piece(seed)
    for x in range(3, 22):
        for z in range(3, 22):
            if min(x, z, 24 - x, 24 - z) == 3: k = p.r.choices(["smooth_stone", "andesite", "gravel"], [80, 14, 6])[0]
            else: k = p.r.choices([lot, "gravel", "coarse_dirt"], [90, 6, 4])[0] if isinstance(lot, str) else p.r.choice(lot)
            p.set(x, 0, z, k)
    p.link(12, 1, 3, "north", "wl:lot", "wl:lot", "minecraft:empty"); return p
def lot(seed, w, d, ground="gray_concrete", rim=1):
    """Any other size. x from 0 to w - 1, z from 0 to d - 1."""
    p = Piece(seed)
    for x in range(w):
        for z in range(d):
            if min(x, z, w - 1 - x, d - 1 - z) < rim: k = p.r.choices(["smooth_stone", "andesite", "gravel"], [80, 14, 6])[0]
            else: k = p.r.choices([ground, "gravel", "coarse_dirt"], [90, 6, 4])[0] if isinstance(ground, str) else p.r.choice(ground)
            p.set(x, 0, z, k)
    p.link(w // 2, 1, 0, "north", "wl:lot", "wl:lot", "minecraft:empty"); return p
def done(p, *_): p.clear(); return p

def apartments(seed, floors):
    p = tile(seed); a = (A, A + 1, Z, Z - 1); building(p, *a, floors, p.r.choice(("brick", "clay", "stone")), doors=("north", "south"))
    for f in range(floors):                      # a wall across the middle splits each storey into two flats
        for z in range(A + 2, Z - 1):
            for y in (1, 2, 3):
                if not (z in (10, 11, 16) and y < 3): p.set(12, f * 4 + y, z, "white_terracotta")
    decay(p, *a, floors * 4, floors + 3); furnish(p, *a, floors, ["kitchen", "home", "home"], per=1); return done(p)
def offices(seed, floors):
    p = tile(seed); a = (A, A, Z, Z); building(p, *a, floors, "gray", "smooth_stone", "light_gray_stained_glass", ("north", "south", "east"), tall=True, step=1)
    for f in range(floors):
        for x, z in ((A, A), (Z, A), (A, Z), (Z, Z), (12, A), (12, Z), (A, 12), (Z, 12)): p.fill((x, f * 4 + 1, z), (x, f * 4 + 3, z), "polished_andesite") if (x, z) not in ((12, A), (12, Z), (Z, 12)) or f else None
        for x in range(9, 18, 4):
            for z in range(8, 18, 4): p.set(x, f * 4 + 1, z, "spruce_planks"); p.set(x, f * 4 + 1, z + 1, "spruce_stairs_south")
    decay(p, *a, floors * 4, floors + 4, 4.2); furnish(p, *a, floors, ["office"], props=("bookshelf", "bookshelf", "cobweb", "redstone_lamp"), n=6); return done(p)
def house(seed):
    p = tile(seed, ["coarse_dirt", "coarse_dirt", "dirt", "gravel"]); wall = p.r.choice(("white", "brick", "clay")); a = (6, 6, 18, 16); building(p, *a, 1, wall, doors=("north", "south"), stairs=False); farm_roof(p, 6, 6, 18, 16)
    for z in range(7, 16):
        for y in (1, 2, 3):
            if z not in (11, 12) or y == 3: p.set(12, y, z, "white_terracotta")
    decay(p, *a, 8, 3, 2.6); furnish(p, *a, 1, ["kitchen", "home"], per=2)
    for x in range(A, Z + 1):
        for z in (A, Z):
            if x not in (11, 12, 13) and p.r.random() < .7: p.set(x, 1, z, "oak_fence")
    for _ in range(6): x, z = p.r.randint(5, 19), p.r.randint(17, 19); p.set(x, 0, z, "coarse_dirt"); p.set(x, 1, z, p.r.choice(("dead_bush", "short_dry_grass", "tall_dry_grass")))
    return done(p)
def farm_roof(p, x0, z0, x1, z1):
    """A gable roof running along x."""
    for x in range(x0, x1 + 1):
        for i in range((z1 - z0) // 2 + 1):
            y = 4 + i; p.set(x, y, z0 + i, "spruce_stairs_south"); p.set(x, y, z1 - i, "spruce_stairs_north")
            if x in (x0, x1):
                for z in range(z0 + i + 1, z1 - i): p.set(x, y, z, "spruce_planks")
            else:
                for z in range(z0 + i + 1, z1 - i): p.set(x, y, z, "air")
        m = z0 + (z1 - z0) // 2
        if (z1 - z0) % 2 == 0: p.set(x, 4 + (z1 - z0) // 2, m, "spruce_planks")
    p.fill((x0, 5 + (z1 - z0) // 2, z0), (x1, 5 + (z1 - z0) // 2, z1), "air")
def store(seed):
    p = tile(seed); a = (A, A + 2, Z, Z); building(p, *a, 1, p.r.choice(("white", "gray")), "light_gray_concrete", "glass_pane", ("north",), tall=True, stairs=False)
    for x in range(A + 1, Z): p.set(x, 4, A + 2, p.r.choice(("red_concrete", "red_concrete", "white_concrete")))
    for x in range(7, 19, 3):
        for z in range(9, 18):
            if p.r.random() < .8 and z != 13:
                for y in (1, 2): p.set(x, y, z, p.r.choice(("bookshelf", "oak_planks", "air")) if y == 2 else "oak_planks")
    decay(p, *a, 4, 3); furnish(p, *a, 1, ["shop"], per=4, n=2); p.spot(12, 1, 8, "zombie"); return done(p)
def gas(seed, city=True):
    p = tile(seed) if city else Piece(seed)
    if not city:
        for x in range(N):
            for z in range(N): p.set(x, 0, z, p.r.choices(["gray_concrete", "cobbled_deepslate", "gravel"], [80, 10, 10])[0])
    a = (A, 14, 15, Z); building(p, *a, 1, "white", "light_gray_concrete", "glass_pane", ("north",), tall=True, stairs=False)
    for x in range(6, 19):
        for z in range(5, 11): p.set(x, 5, z, "red_concrete" if x in (6, 18) or z in (5, 10) else "white_concrete")
    for x in (8, 16):
        for y in range(1, 5): p.set(x, y, 7, "polished_andesite"); p.set(x, y, 8, "polished_andesite")
        for z in (6, 9):                         # one of two still works, once it has power
            if (x == 8) == (z == 6): p.keep |= {(x, 1, z), (x, 2, z)}; p.set(x, 1, z, "air"); p.set(x, 2, z, "air"); p.spot(x, 1, z, "gas_pump")
            else: p.set(x, 1, z, "red_concrete"); p.set(x, 2, z, "redstone_lamp")
    decay(p, 6, 5, 18, 10, 6, 1, 2.4); furnish(p, *a, 1, ["shop", "garage", "kitchen"], per=2, n=3); p.loot(17, 1, 16, "garage"); p.loot(18, 1, 16, "garage")
    if p.r.random() < .6: wreck(p, 10, 5, loot=None)
    p.spot(12, 1, 12, "zombie"); show(p, 7, 12, "lucky_gas"); return done(p)
def police(seed):
    p = tile(seed); a = (A, A + 1, Z, Z - 1); building(p, *a, 2, "stone", "smooth_stone", "iron_bars", ("north",))
    for x in range(A + 1, Z): p.set(x, 4, A + 1, "cyan_terracotta")
    for z in (13, 17):                           # cells
        for x in range(12, Z):
            for y in (1, 2, 3): p.set(x, y, z, "iron_bars")
    for x in (14, 17): 
        for y in (1, 2): p.set(x, y, 13, "air")
    p.set(16, 1, 17, "air"); p.set(16, 2, 17, "air")
    decay(p, *a, 8, 3, 2.6); p.loot(18, 1, 18, "police"); p.loot(13, 1, 18, "police"); furnish(p, *a, 2, ["police", "office"], per=1, props=("iron_bars", "cobweb", "bookshelf")); p.spot(14, 1, 15, "zombie"); p.spot(9, 1, 9, "zombie"); return done(p)
def clinic(seed):
    p = tile(seed); a = (A, A + 1, Z, Z - 1); building(p, *a, 2, "white", "smooth_stone", "glass_pane", ("north", "south"))
    for x, y in ((12, 5), (12, 6), (12, 7), (11, 6), (13, 6)): p.set(x, y, A + 1, "red_concrete"); p.keep.add((x, y, A + 1))
    for f in (0, 1):
        for x in range(8, 19, 3): p.set(x, f * 4 + 1, 16, "white_wool"); p.set(x, f * 4 + 1, 15, "white_wool"); p.set(x, f * 4 + 1, 17, "red_wool")
    decay(p, *a, 8, 4, 2.8); furnish(p, *a, 2, ["medical"], per=2, props=("cauldron", "cobweb", "white_concrete")); p.spot(12, 1, 11, "zombie"); return done(p)
def show(p, x, z, what):
    """Something that may stand here, with room around it."""
    for xx in (x - 1, x, x + 1):
        for zz in range(z - 2, z + 3):
            for y in (1, 2, 3):
                if (xx, y, zz) not in p.keep: p.set(xx, y, zz, "air")
    p.marks = [m for m in p.marks if m[1] != 1 or abs(m[0] - x) > 1 or abs(m[2] - z) > 2 or m[3].startswith("loot")]; p.spot(x, 1, z, what)
def garage(seed, car="lucky_garage"):
    p = tile(seed); a = (A, A + 2, Z, Z); building(p, *a, 1, "metal", "gray_concrete", "glass_pane", ("north",), stairs=False)
    for x in (*range(6, 10), *range(15, 19)):
        for y in (1, 2, 3): p.set(x, y, A + 2, "air")
    p.fill((13, 1, 8), (13, 2, 18), "iron_bars"); p.set(13, 1, 12, "air"); p.set(13, 2, 12, "air")
    decay(p, *a, 5, 2, 2.4); furnish(p, *a, 1, ["garage"], per=4, props=("crafting_table", "cauldron", "furnace", "black_concrete"), n=4); p.spot(8, 1, 12, car); p.spot(16, 1, 14, "zombie")
    for x in range(6, 11):
        for z in range(9, 16):
            for y in (1, 2, 3): p.set(x, y, z, "air") if (x, y, z) not in p.keep else None
    return done(p)
def parking(seed):
    p = tile(seed)
    for x in range(A + 1, Z, 5):
        for z in (*range(5, 10), *range(14, 20)):
            if p.r.random() < .8: p.set(x, 0, z, "white_concrete")
    for x in (6, 11, 16):
        for z in (5, 14):
            if p.r.random() < .55: wreck(p, x, z, loot="garage" if p.r.random() < .35 else None)
    for _ in range(2): x, z = p.r.randint(5, 19), 12; p.spot(x, 1, z, "zombie")
    return done(p)
def dead_tree(p, x, z, y=1, h=None):
    h = h or p.r.randint(4, 7)
    for i in range(h): p.set(x, y + i, z, "log_y")
    for _ in range(p.r.randint(2, 4)):
        dx, dz = p.r.choice(list(SIDES.values())); yy = y + p.r.randint(h // 2, h - 1)
        for i in range(1, p.r.randint(2, 4)): p.set(x + dx * i, yy + (i > 1), z + dz * i, "log_x" if dx else "log_z")
def park(seed, center=False):
    p = tile(seed, ["coarse_dirt", "coarse_dirt", "dirt", "gravel", "coarse_dirt"])
    for i in range(A, Z + 1): p.set(12, 0, i, "gravel"); p.set(i, 0, 12, "gravel")
    if center:
        p.fill((10, 0, 10), (14, 0, 14), "stone_bricks"); p.shell((10, 1, 10), (14, 1, 14), "cracked_stone_bricks"); p.fill((11, 1, 11), (13, 1, 13), "water"); p.fill((12, 1, 12), (12, 4, 12), "stone_bricks"); p.set(12, 5, 12, "cracked_stone_bricks")
        p.loot(5, 1, 5, "home"); p.loot(19, 1, 19, "shop")
    for x, z in ((7, 7), (17, 7), (7, 17), (17, 17)):
        if p.r.random() < .75: dead_tree(p, x + p.r.randint(-1, 1), z + p.r.randint(-1, 1))
    for _ in range(14):
        x, z = p.r.randint(A, Z), p.r.randint(A, Z)
        if p.get(x, 1, z) is None and p.get(x, 0, z) == "coarse_dirt": p.set(x, 1, z, p.r.choice(("dead_bush", "short_dry_grass", "tall_dry_grass")))
    for x in (9, 15): p.set(x, 1, 11, "oak_stairs_north")
    p.spot(12, 1, 8, "zombie"); return done(p)
def collapsed(seed):
    p = tile(seed, ["cobblestone", "gravel", "coarse_dirt"]); a = (A, A, Z, Z); w = WALLS[p.r.choice(("brick", "stone", "gray"))]
    for x in range(A, Z + 1):
        for z in range(A, Z + 1):
            edge = x in (A, Z) or z in (A, Z); h = p.r.randint(1, 5) if edge else max(0, round(3.4 - ((x - 12) ** 2 + (z - 12) ** 2) ** .5 * .45 + p.r.uniform(-1, 1)))
            for y in range(1, h + 1): p.set(x, y, z, p.r.choice(w) if edge else p.r.choice(("cobblestone", "andesite", "stone_bricks", "cobblestone")))
            if not edge and h and p.r.random() < .2: p.set(x, h + 1, z, p.r.choice(("iron_bars", "cobble_slab", "slab")))
    for y in (1, 2, 3):
        for i in (0, 1): p.set(12 + i, y, A, "air"); p.set(12 + i, y, Z, "air")
    for s in free(p, *a, 1)[:2]: p.loot(*s, p.r.choice(("home", "office", "police")))
    return done(p)
def warehouse(seed):
    p = tile(seed); a = (A, A, Z, Z); w = WALLS["metal"]; p.fill((A, 0, A), (Z, 0, Z), "gray_concrete"); p.shell((A, 1, A), (Z, 7, Z), w); p.fill((A, 8, A), (Z, 8, Z), w)
    for x in range(9, 16):
        for y in range(1, 5): p.set(x, y, A, "air")
    for i in range(A + 2, Z, 3):
        for q in ((A, 6, i), (Z, 6, i)): p.set(*q, "glass_pane")
    for x in (6, 7, 10, 14, 17, 18):
        for z in range(8, 18):
            if p.r.random() < .6 and z != 12:
                for y in range(1, p.r.randint(2, 4)): p.set(x, y, z, p.r.choice(("oak_planks", "spruce_planks", "hay", "dark_oak_planks")))
    decay(p, *a, 9, 4, 3); furnish(p, *a, 1, ["garage", "shop", "home"], per=4, n=2); p.spot(12, 1, 12, "truck" if seed % 2 else "van"); p.spot(12, 1, 17, "zombie")
    for x in range(10, 15):
        for z in range(9, 16):
            for y in (1, 2, 3): p.set(x, y, z, "air") if (x, y, z) not in p.keep and (x, y, z) in p.b else None
    return done(p)

def broken_top(p, x0, z0, x1, z1, top, low):
    """The upper floors have come down on one side."""
    sx, sz = p.r.choice(((1, .4), (-1, .4), (.4, 1), (.4, -1))); mx, mz = (x0 + x1) / 2, (z0 + z1) / 2; span = (x1 - x0) * abs(sx) / 2 + (z1 - z0) * abs(sz) / 2
    for (x, y, z), k in list(p.b.items()):
        if y > 1 and k != "air" and x0 <= x <= x1 and z0 <= z <= z1:
            h = low + (top - low) * ((x - mx) * sx + (z - mz) * sz + span) / (2 * span) + ((x * 7 + z * 13) % 5 - 2) * .6
            if y > h: p.set(x, y, z, "air"); p.keep.discard((x, y, z))
    p.links, links = [], p.links; p.links = links; p.marks = [m for m in p.marks if p.get(m[0], m[1] - 1, m[2]) != "air"]
def highrise(seed, floors, broken=False):
    p = lot(seed, 21, 21, "smooth_stone"); a = (2, 2, 18, 18); wall = p.r.choice(("gray", "metal", "stone")); building(p, *a, floors, wall, "smooth_stone", p.r.choice(("light_gray_stained_glass", "gray_stained_glass")), ("north", "south"), tall=True, step=1)
    for f in range(floors):
        for i in (2, 6, 10, 14, 18):
            for q in ((i, 2), (i, 18), (2, i), (18, i)):
                if f or i != 10: p.fill((q[0], f * 4 + 1, q[1]), (q[0], f * 4 + 3, q[1]), "polished_andesite")
        for x, z in ((8, 8), (12, 8), (8, 12), (12, 12)): p.fill((x, f * 4 + 1, z), (x, f * 4 + 3, z), "light_gray_concrete")      # the core
    T = floors * 4; furnish(p, *a, floors, ["office", "office", "home"], props=("bookshelf", "spruce_planks", "cobweb", "crafting_table"), n=5, dead=.35)
    if broken: broken_top(p, *a, T + 2, T * p.r.uniform(.3, .55)); decay(p, *a, T * .7, floors, 3.6)
    else: decay(p, *a, T, floors + 5, 4.4); p.fill((9, T + 1, 9), (12, T + 3, 12), "metal" if False else "andesite"); p.fill((10, T + 4, 10), (10, T + 9, 10), "iron_bars"); p.set(10, T + 10, 10, "redstone_lamp")
    p.marks = [m for m in p.marks if not m[3].startswith("loot") or p.get(*m[:3]) == "barrel"]; return done(p)
def slab(seed, floors):
    """A long block of flats."""
    p = lot(seed, 35, 17, ["coarse_dirt", "gravel", "coarse_dirt", "dirt"]); a = (1, 3, 33, 13); building(p, *a, floors, p.r.choice(("white", "clay", "brick", "stone")), doors=("north", "south"), step=3)
    for f in range(floors):
        for x in (9, 17, 25):
            for z in range(4, 13):
                for y in (1, 2, 3):
                    if z not in (8, 9) or y == 3: p.set(x, f * 4 + y, z, "white_terracotta") if (x, f * 4 + y, z) not in p.keep else None
        if f:
            for x in range(4, 32, 6): p.fill((x, f * 4, 1), (x + 2, f * 4, 2), "smooth_stone"); p.fill((x, f * 4 + 1, 1), (x + 2, f * 4 + 1, 1), "iron_bars")      # balconies
    if seed % 2: broken_top(p, 1, 1, 33, 13, floors * 4 + 6, floors * 1.6)
    decay(p, *a, floors * 4, floors + 5, 3.6); furnish(p, *a, floors, ["kitchen", "home", "home", "kitchen"], per=2, n=6); return done(p)
def hospital(seed):
    p = lot(seed, 35, 23); a = (2, 3, 32, 19); F = 4; building(p, *a, F, "white", "smooth_stone", "glass_pane", ("north", "south"), step=2)
    for f in range(F):
        for z in (9, 13):                        # a corridor with rooms on both sides
            for x in range(3, 32):
                for y in (1, 2, 3):
                    if x % 7 != 3 or y == 3: p.set(x, f * 4 + y, z, "white_terracotta") if (x, f * 4 + y, z) not in p.keep else None
        for x in range(9, 32, 7):
            for y in (1, 2, 3): p.fill((x, f * 4 + y, 4), (x, f * 4 + y, 8), "white_terracotta"); p.fill((x, f * 4 + y, 14), (x, f * 4 + y, 18), "white_terracotta")
        for x in range(11, 32, 7): p.set(x, f * 4 + 1, 5, "white_wool"); p.set(x, f * 4 + 1, 6, "white_wool"); p.set(x, f * 4 + 1, 4, "red_wool")
    for x, y in ((17, 9), (17, 10), (17, 11), (17, 12), (17, 13), (15, 11), (16, 11), (18, 11), (19, 11)): p.set(x, y, 3, "red_concrete"); p.keep.add((x, y, 3))
    decay(p, 2, 3, 9, 19, 14, 6, 3); T = F * 4; furnish(p, *a, F, ["medical", "medical", "medical", "office"], per=3, props=("cauldron", "cobweb", "white_concrete"), n=7)
    for x in range(17, 32):                      # the helipad
        for z in range(4, 19):
            d = ((x - 24) ** 2 + (z - 11) ** 2) ** .5
            if d < 7.4: p.set(x, T, z, "yellow_concrete" if d > 6.3 else "white_concrete" if (x in (22, 26) and 8 <= z <= 14) or (z == 11 and 22 <= x <= 26) else "gray_concrete")
    p.spot(24, T + 1, 11, "chopper" if seed % 2 else "heli"); p.loot(30, T + 1, 17, "medical"); return done(p)
def mall(seed):
    p = lot(seed, 39, 29); a = (2, 4, 36, 26); building(p, *a, 2, "white" if seed % 2 else "gray", "light_gray_concrete", "light_gray_stained_glass", ("north", "south"), tall=True, step=1)
    for x in range(3, 36): p.set(x, 4, 4, p.r.choice(("red_concrete", "red_concrete", "orange_terracotta"))); p.set(x, 8, 4, "cyan_terracotta")
    p.fill((12, 4, 12), (26, 4, 18), "air")      # a hall two floors high under a glass roof
    for x in range(12, 27):
        for z in range(12, 19): p.set(x, 8, z, "light_gray_stained_glass" if p.r.random() < .5 else "air")
    for x in range(11, 28): p.set(x, 5, 11, "iron_bars"); p.set(x, 5, 19, "iron_bars")
    for f in (0, 4):
        for x in (10, 19, 28):
            for y in (1, 2, 3): p.fill((x, f + y, 5), (x, f + y, 8), "white_terracotta"); p.fill((x, f + y, 22), (x, f + y, 25), "white_terracotta")
        for x in range(5, 35, 3):
            for z in (6, 24):
                if p.r.random() < .7: p.set(x, f + 1, z, "oak_planks"); p.set(x, f + 2, z, p.r.choice(("bookshelf", "air", "glass")))
    p.shell((17, 1, 13), (21, 1, 17), "stone_bricks"); p.fill((18, 1, 14), (20, 1, 16), "water")
    decay(p, *a, 8, 10, 3.6); furnish(p, *a, 2, ["shop", "shop", "shop", "home", "medical"], per=6, props=("bookshelf", "cobweb", "crafting_table"), n=8); p.spot(14, 1, 15, "zombie"); p.spot(24, 1, 15, "zombie"); p.spot(19, 1, 21, "zombie"); show(p, 14, 21, "lucky_mall"); return done(p)
def deck(seed):
    """A parking deck: three open floors with ramps."""
    p = lot(seed, 29, 23); x0, z0, x1, z1 = 1, 2, 27, 20
    for f in range(4):
        y = f * 4
        if f: p.fill((x0, y, z0), (x1, y, z1), ["smooth_stone", "smooth_stone", "light_gray_concrete"])
        for x in range(x0, x1 + 1):
            for z in (z0, z1):
                if f or not 11 <= x <= 17: p.set(x, y + 1, z, "light_gray_concrete")
        for z in range(z0, z1 + 1): p.set(x0, y + 1, z, "light_gray_concrete"); p.set(x1, y + 1, z, "light_gray_concrete")
        if f < 3:
            for x in range(x0, x1 + 1, 13):
                for z in (z0, 11, z1): p.fill((x, y + 1, z), (x, y + 3, z), "polished_andesite")
        for x in range(3, 26, 4):
            for z in (3, 4, 5, 6, 16, 17, 18, 19): p.set(x, y, z, "white_concrete")
    for f in range(3):                           # ramps along the middle, one block up for every two forward
        up = f % 2 == 0
        for i in range(8):
            x = 6 + 2 * i if up else 21 - 2 * i
            for xx in (x, x + 1):
                for z in (9, 10, 11, 12, 13):
                    h = f * 4 + (i + 1) / 2
                    if i == 7: h = f * 4 + 4
                    p.set(xx, int(h), z, "smooth_stone" if h == int(h) else p.get(xx, int(h), z) if f * 4 == int(h) else "smooth_stone")
                    if h != int(h): p.set(xx, int(h) + 1, z, "slab")
                    for y in range(int(h) + (1 if h == int(h) else 2), f * 4 + 8):
                        if y != f * 4 + 4 or i < 7: p.set(xx, y, z, "air")
    decay(p, x0, z0, x1, z1, 13, 6, 3.4)
    for f in range(4):
        for x in (4, 8, 16, 20):
            for z in (3, 15):
                if p.r.random() < .34 and all(full(p.get(x + a, f * 4, z + b)) for a in range(3) for b in range(5)): wreck(p, x, z, y=f * 4 + 1, loot="garage" if p.r.random() < .4 else None)
    p.spot(24, 1, 5, "lucky_deck" if seed % 2 else "bike"); p.spot(13, 5, 5, "zombie"); p.spot(13, 9, 17, "zombie"); return done(p)
def church(seed):
    p = lot(seed, 17, 29, ["coarse_dirt", "gravel", "dirt", "coarse_dirt"]); a = (3, 8, 13, 26); building(p, *a, 2, "stone", "spruce_planks", "light_gray_stained_glass", ("north",), tall=True, stairs=False, step=3)
    p.fill((4, 4, 9), (12, 8, 25), "air")
    for z in range(8, 27):
        for i in range(6): p.set(3 + i, 8 + i, z, "spruce_stairs_east"); p.set(13 - i, 8 + i, z, "spruce_stairs_west"); p.fill((4 + i, 8 + i, z), (12 - i, 8 + i, z), "air" if 8 < z < 26 else "stone_bricks") if i < 5 else None
    p.shell((5, 0, 2), (11, 17, 8), WALLS["stone"]); p.fill((6, 0, 3), (10, 0, 7), "spruce_planks"); p.fill((6, 1, 3), (10, 16, 7), "air")
    for x, z in ((8, 2), (8, 8)): p.fill((x - (z == 8), 1, z), (x + (z == 8), 3, z), "air")
    for q in ((8, 2), (8, 8), (5, 5), (11, 5)): p.fill((q[0], 13, q[1]), (q[0], 15, q[1]), "air")
    for i in range(4): p.shell((5 + i, 18 + i, 2 + i), (11 - i, 18 + i, 8 - i), "spruce_planks")
    for z in range(12, 23, 2):
        for x in (5, 6, 10, 11):
            if p.r.random() < .75: p.set(x, 1, z, "oak_stairs_south")
    decay(p, 3, 2, 13, 26, 12, 7, 3); p.loot(8, 1, 25, "home"); p.loot(5, 1, 24, "kitchen"); p.loot(11, 1, 24, "medical"); p.spot(8, 1, 14, "zombie"); p.spot(8, 1, 19, "zombie"); return done(p)
def small_house(seed):
    """Two floors, a driveway and a yard."""
    p = lot(seed, 17, 21, ["coarse_dirt", "coarse_dirt", "dirt", "gravel"], 0); a = (2, 5, 11, 14); F = 1 + seed % 2; building(p, *a, F, p.r.choice(("white", "brick", "clay")), "spruce_planks", doors=("north", "south"), stairs=F > 1); T = F * 4
    for x in range(2, 12):
        for i in range(5):
            p.set(x, T + i, 5 + i, "spruce_stairs_south"); p.set(x, T + i, 14 - i, "spruce_stairs_north")
            for z in range(6 + i, 14 - i): p.set(x, T + i, z, "spruce_planks" if x in (2, 11) or (i == 0 and F == 1) else "air")
    p.fill((2, T + 5, 5), (11, T + 5, 14), "air"); p.fill((13, 0, 0), (15, 0, 12), ["gray_concrete", "gray_concrete", "gravel"]); decay(p, *a, T + 3, 3, 2.7); furnish(p, *a, F, ["kitchen", "home"], per=2, n=4)
    for i in range(17):
        if p.r.random() < .7: p.set(i, 1, 20, "oak_fence")
    for _ in range(9):
        x, z = p.r.randint(0, 16), p.r.randint(15, 19); p.set(x, 0, z, "coarse_dirt"); p.set(x, 1, z, p.r.choice(("dead_bush", "short_dry_grass", "tall_dry_grass")))
    if p.r.random() < .6: dead_tree(p, 14, 17)
    if seed % 4 == 1: p.spot(14, 1, 6, ("bike", "buggy", "muscle", "van")[seed // 4 % 4])
    elif p.r.random() < .5: wreck(p, 13, 5, loot="garage" if p.r.random() < .4 else None)
    return done(p)
def trailers(seed):
    p = lot(seed, 25, 19, ["gravel", "coarse_dirt", "coarse_dirt", "dirt"], 0)
    for i, x in enumerate((1, 9, 17)):
        a = (x, 4, x + 5, 15); w = WALLS[p.r.choice(("white", "metal", "clay"))]; p.fill((x, 1, 4), (x + 5, 1, 15), "oak_planks"); p.shell((x, 2, 4), (x + 5, 4, 15), w); p.fill((x, 5, 4), (x + 5, 5, 15), "smooth_stone"); p.fill((x + 1, 2, 5), (x + 4, 4, 14), "air")
        for z in (6, 12): p.set(x, 3, z, "glass_pane"); p.set(x + 5, 3, z, "glass_pane")
        for y in (2, 3): p.set(x + 5, y, 9, "air")
        p.set(x + 6, 1, 9, "cobble_slab"); decay(p, *a, 5, 1, 2.3)
        for q in free(p, *a, 2)[:2]: p.loot(*q, p.r.choice(("home", "kitchen")))
        if i == seed % 3: p.spot(x + 2, 2, 9, "zombie")
    for _ in range(6): x, z = p.r.randint(0, 24), p.r.choice((1, 2, 17)); p.set(x, 1, z, p.r.choice(("dead_bush", "short_dry_grass", "tall_dry_grass"))) if p.get(x, 0, z) != "gravel" else None
    p.set(8, 1, 17, "campfire"); return done(p)
def alley(seed, w=5):
    """Fills a gap between two buildings: rubbish, a barricade, a fire."""
    p = lot(seed, w, 13, ["gravel", "gray_concrete", "coarse_dirt", "cobblestone"], 0)
    for _ in range(w * 3): x, z = p.r.randint(0, w - 1), p.r.randint(2, 12); p.set(x, 1, z, p.r.choice(("cobble_slab", "cobblestone", "oak_planks", "barrel" if False else "gravel", "spruce_planks", "cobweb", "slab")))
    for x in range(w): p.set(x, 1, 12, "oak_fence")
    if seed % 2: p.set(w // 2, 1, 6, "campfire")
    p.set(w // 2, 1, 1, "air"); p.loot(w - 1, 1, 10, p.r.choice(("home", "shop", "garage"))); return done(p)

# ---------------------------------------------------------------- streets. They follow the ground, column by column, so nothing that has to stay in one piece can stand on them
ZONE = {"d": dict(w=13, walk=2, mix=(80, 9, 7, 4)), "m": dict(w=11, walk=2, mix=(76, 10, 9, 5)), "s": dict(w=7, walk=1, mix=(56, 10, 22, 12))}      # downtown, the middle, the edge of town
NEXT = {"d": "wl:cross_m", "m": "wl:cross_s", "s": "wl:cross_s"}
def paved(p, zone, x, z, walk):
    p.set(x, 0, z, p.r.choices(["smooth_stone", "andesite", "gravel"] if zone != "s" else ["gravel", "coarse_dirt", "andesite"], [80, 14, 6])[0] if walk else p.r.choices(["gray_concrete", "cobbled_deepslate", "gravel", "coarse_dirt"], ZONE[zone]["mix"])[0])
def clutter(p, zone, x, z):
    """On the sidewalk: lamps, dead trees, rubble."""
    q = p.r.random()
    if q < .3:
        for y in range(1, 5): p.set(x, y, z, "iron_bars")
        p.set(x, 5, z, "street_lamp")
    elif q < .45: p.set(x, 0, z, "dirt"); [p.set(x, y, z, "log_y") for y in range(1, p.r.randint(3, 6))]
    elif q < .6: p.set(x, 1, z, p.r.choice(("cobble_slab", "slab", "cobblestone")))
def street(seed, zone, n, lots):
    """n long, with an entrance for a lot on both sides at each place in lots."""
    c = ZONE[zone]; w = c["w"]; p = Piece(seed); p.tall = 24; m = w // 2
    for z in range(n):
        for x in range(w): paved(p, zone, x, z, min(x, w - 1 - x) < c["walk"])
        if zone != "s" and z % 5 < 3 and p.r.random() < .8: p.set(m, 0, z, "yellow_concrete")
        if zone != "s" and z in (1, 2, n - 2, n - 3) and n > 12:
            for x in range(c["walk"], w - c["walk"], 2): p.set(x, 0, z, "white_concrete")
    for z in range(4, n - 3, 6):
        for x in (0, w - 1):
            if zone != "s" or p.r.random() < .4: clutter(p, zone, x, z)
    if zone != "s" or p.r.random() < .3:
        for _ in range(max(1, n // 14)): wreck(p, p.r.choice((c["walk"], w - c["walk"] - 3)), p.r.randint(3, max(3, n - 9)))
    if p.r.random() < .3:                        # somebody tried to stop them here
        for x in range(1, w - 1):
            if p.r.random() < .7 and x != m: p.set(x, 1, n // 2, p.r.choice(("sand", "cobblestone", "iron_bars", "sand")))
    for z, way in ((0, "north"), (n - 1, "south")): p.b.pop((m, 1, z), None); p.link(m, 1, z, way, "wl:street", "wl:street", NEXT[zone], 2)
    for z in lots:
        for x, way in ((0, "west"), (w - 1, "east")): p.b.pop((x, 1, z), None); p.link(x, 1, z, way, "wl:side", "wl:lot", "wl:lots_" + zone)
    return p
def cross(seed, zone, ways="nesw"):
    """Where streets meet. ways = the sides a street leaves from. The first way is where you come from."""
    c = ZONE[zone]; w = c["w"]; p = Piece(seed); p.tall = 24; m = w // 2; k = c["walk"]
    for x in range(w):
        for z in range(w):
            side = [q for q, on in (("n", z < k), ("s", z >= w - k), ("w", x < k), ("e", x >= w - k)) if on]; paved(p, zone, x, z, len(side) == 2 or (side and side[0] not in ways))
    for q, (x, z, way) in dict(n=(m, 0, "north"), s=(m, w - 1, "south"), w=(0, m, "west"), e=(w - 1, m, "east")).items():
        if q in ways: p.link(x, 1, z, way, "wl:street", "wl:street", {"d": "wl:street_d", "m": "wl:street_m", "s": "wl:street_s"}[zone], 2)
        elif zone != "s" or len(ways) > 1: p.link(x, 1, z, way, "wl:side", "wl:lot", "wl:lots_" + zone)
    if len(ways) > 2 and zone != "s":
        for x, z in ((0, 0), (w - 1, w - 1)):
            for y in range(1, 5): p.set(x, y, z, "iron_bars")
            p.set(x, 5, z, "street_lamp")
    if zone == "d" and p.r.random() < .5: wreck(p, m - 1, m - 2)
    if len(ways) == 1:
        for x in range(w):
            if p.r.random() < .8: p.set(x, 1, w - 1, p.r.choice(("cobblestone", "sand", "oak_fence")))
    return p
def jog(seed, zone, shift, n):
    """A street that swings to the side."""
    c = ZONE[zone]; w = c["w"]; p = Piece(seed); p.tall = 24; m = w // 2
    for z in range(n):
        t = max(0, min(1, (z - 2) / (n - 5))); off = round(shift * (3 * t * t - 2 * t ** 3))
        for x in range(w): paved(p, zone, x + off, z, min(x, w - 1 - x) < c["walk"])
    p.link(m, 1, 0, "north", "wl:street", "wl:street", NEXT[zone], 2); p.link(m + shift, 1, n - 1, "south", "wl:street", "wl:street", NEXT[zone], 2); return p
def plaza(seed, kind):
    """The middle of a city or a town, with a street on every side."""
    w = {"park": 31, "square": 27, "town": 19}[kind]; p = Piece(seed); m = w // 2; zone = "s" if kind == "town" else "d"
    for x in range(w):
        for z in range(w):
            d = min(x, z, w - 1 - x, w - 1 - z); p.set(x, 0, z, p.r.choices(["smooth_stone", "andesite", "gravel"], [80, 14, 6])[0] if d < 2 or kind == "square" else "gravel" if m in (x, z) else p.r.choice(("coarse_dirt", "coarse_dirt", "dirt", "gravel")))
    if kind == "square":                         # a monument, and the camp of those who tried to hold the place
        for i, h in enumerate((1, 1, 9)): p.fill((m - 3 + i, 1 + i, m - 3 + i), (m + 3 - i, h + i, m + 3 - i), "stone_bricks" if i < 2 else "polished_andesite") if i < 2 else p.fill((m, 3, m), (m, 12, m), "polished_andesite")
        for i in range(3, w - 3):
            for q in ((i, 3), (i, w - 4), (3, i), (w - 4, i)):
                if abs(i - m) > 2 and p.r.random() < .75: p.set(q[0], 1, q[1], p.r.choice(("sand", "sand", "cobblestone"))); p.set(q[0], 2, q[1], "iron_bars") if p.r.random() < .3 else None
        p.loot(8, 1, 8, "military"); p.loot(w - 7, 1, w - 7, "military"); p.loot(6, 1, w - 7, "medical"); p.spot(m, 1, 6, "zombie"); p.spot(m, 1, w - 7, "zombie"); p.spot(w - 7, 1, 7, "armored" if seed % 2 else "zombie")
    else:
        p.fill((m - 2, 0, m - 2), (m + 2, 0, m + 2), "stone_bricks"); p.shell((m - 2, 1, m - 2), (m + 2, 1, m + 2), "cracked_stone_bricks"); p.fill((m - 1, 1, m - 1), (m + 1, 1, m + 1), "water"); p.fill((m, 1, m), (m, 4, m), "stone_bricks"); p.set(m, 5, m, "cracked_stone_bricks")
        for x in range(5, w - 4, 6):
            for z in range(5, w - 4, 6):
                if max(abs(x - m), abs(z - m)) > 4 and p.r.random() < .8: dead_tree(p, x, z)
        p.loot(w - 4, 1, 3, "home"); p.loot(w - 4, 1, w - 4, "shop"); p.spot(m + 4, 1, 4, "zombie")
    for x, z, way in ((m, 0, "north"), (m, w - 1, "south"), (0, m, "west"), (w - 1, m, "east")): p.b.pop((x, 1, z), None); p.link(x, 1, z, way, "wl:street", "wl:street", "wl:street_" + zone, 2)
    return done(p)

# ---------------------------------------------------------------- out in the wastes
def farm(seed):
    p = Piece(seed)
    for x in range(N):
        for z in range(N): p.set(x, 0, z, p.r.choice(("coarse_dirt", "coarse_dirt", "dirt", "gravel")))
    a = (2, 2, 13, 12); building(p, *a, 1, p.r.choice(("white", "brick")), doors=("east", "south"), stairs=False); farm_roof(p, *a); decay(p, *a, 8, 2, 2.4); furnish(p, *a, 1, ["kitchen", "home", "farm"], per=2)
    b = (15, 14, 23, 23); building(p, *b, 1, "clay", "coarse_dirt", "air", ("north", "west"), stairs=False); decay(p, *b, 5, 2, 2); furnish(p, *b, 1, ["farm"], per=2, props=("hay", "hay", "cobweb"), n=5)
    p.shell((18, 1, 5), (20, 1, 7), "cobblestone"); p.set(19, 0, 6, "water"); p.set(19, 1, 6, "air")      # a well
    for x, z in ((18, 5), (20, 7)): p.set(x, 2, z, "oak_fence"); p.set(x, 3, z, "oak_fence")
    p.fill((18, 4, 5), (20, 4, 7), "plank_slab")
    for i in range(2, 13):
        if p.r.random() < .75: p.set(i, 1, 23, "oak_fence"); p.set(1, 1, i + 11, "oak_fence")
    p.spot(16, 1, 11, "zombie"); 
    p.spot(8, 1, 18, "buggy" if seed % 2 else "bike")
    return done(p)
def rig(seed):
    p = Piece(seed)
    for x in range(21):
        for z in range(21): p.set(x, 0, z, p.r.choice(("gravel", "coarse_dirt", "gravel", "black_concrete" if 3 < x < 13 and 3 < z < 13 else "coarse_dirt")))
    for y in range(1, 17):                       # derrick: four legs that lean in, braces, a platform with a rail
        i = y // 5
        for x, z in ((4 + i, 4 + i), (12 - i, 4 + i), (4 + i, 12 - i), (12 - i, 12 - i)): p.set(x, y, z, "polished_andesite" if y < 16 else "iron_bars")
        if y % 5 == 4 or y == 1:
            for j in range(5 + i, 12 - i):
                for q in ((j, 4 + i), (j, 12 - i), (4 + i, j), (12 - i, j)):
                    if y > 1: p.set(q[0], y, q[1], "iron_bars")
    p.fill((8, 1, 8), (8, 15, 8), "iron_bars"); p.fill((7, 1, 7), (9, 1, 9), "polished_blackstone"); p.fill((7, 16, 7), (9, 16, 9), "polished_andesite"); p.set(8, 17, 8, "redstone_lamp")
    for cx, cz in ((16, 4), (16, 10)):           # tanks
        for x in range(cx - 2, cx + 3):
            for z in range(cz - 2, cz + 3):
                if abs(x - cx) + abs(z - cz) < 4: p.fill((x, 1, z), (x, 4, z), "white_terracotta" if p.r.random() < .8 else "brown_terracotta")
        p.set(cx, 5, cz, "slab")
    p.loot(9, 1, 6, "oil"); p.loot(6, 1, 8, "oil"); p.loot(13, 1, 7, "oil")
    # the pump: a machine, the post its beam rocks on, and the well. power.RIG knows where it is
    p.fill((12, 1, 13), (20, 6, 19), "air"); p.fill((12, 0, 15), (20, 0, 17), "light_gray_concrete"); p.spot(19, 1, 16, "oil_pump"); p.set(18, 1, 16, "polished_blackstone"); p.fill((16, 1, 16), (16, 3, 16), "iron_bars"); p.set(13, 1, 16, "polished_blackstone"); city.sign(p, 18, 1, 15, "north", "", "OIL PUMP", "needs repair")
    a = (3, 14, 10, 19); building(p, *a, 1, "metal", "oak_planks", "glass_pane", ("north",), stairs=False); decay(p, *a, 5, 1, 2); furnish(p, *a, 1, ["garage", "oil"], per=2, n=2); p.spot(12, 1, 15, "zombie"); p.spot(10, 1, 10, "zombie"); return done(p, 21, 21)
def tower(seed):
    p = Piece(seed)
    for x in range(17):
        for z in range(17): p.set(x, 0, z, p.r.choice(("gravel", "coarse_dirt", "coarse_dirt")))
    p.fill((9, 0, 5), (13, 0, 9), "light_gray_concrete")
    for y in range(1, 25):
        i = 0 if y < 13 else 1
        for x, z in ((9 + i, 5 + i), (13 - i, 5 + i), (9 + i, 9 - i), (13 - i, 9 - i)): p.set(x, y, z, "red_concrete" if y // 4 % 2 else "white_concrete")
        if y % 4 == 0:
            for j in range(10 + i, 13 - i):
                for q in ((j, 5 + i), (j, 9 - i), (9 + i, j - 4), (13 - i, j - 4)): p.set(q[0], y, q[1], "iron_bars")
        p.set(11, y, 7, "polished_andesite"); p.set(11, y, 8, "ladder_south"); p.keep.add((11, y, 8))
    p.fill((9, 25, 5), (13, 25, 9), "polished_andesite"); p.set(11, 25, 8, "ladder_south"); p.shell((9, 26, 5), (13, 26, 9), "iron_bars"); p.fill((11, 26, 7), (11, 30, 7), "iron_bars"); p.set(11, 31, 7, "redstone_lamp"); p.loot(10, 26, 6, "military")
    a = (2, 2, 7, 9); building(p, *a, 1, "gray", "smooth_stone", "iron_bars", ("south",), stairs=False); decay(p, *a, 5, 1, 1.8); furnish(p, *a, 1, ["office", "police"], per=2, n=2); p.spot(5, 1, 12, "zombie")
    for i in range(17):
        for q in ((i, 0), (i, 16), (0, i), (16, i)):
            if p.r.random() < .8 and i not in (7, 8, 9): p.set(q[0], 1, q[1], "iron_bars")
    return done(p, 17, 17)
def camp(seed):
    p = Piece(seed)
    for x in range(17):
        for z in range(17): p.set(x, 0, z, p.r.choice(("gravel", "coarse_dirt", "coarse_dirt", "dirt")))
    for x0, z0, c in ((2, 2, "green_wool"), (10, 3, "gray_wool"), (3, 10, "green_wool")):
        for z in range(z0, z0 + 5):
            for i in range(3):
                for x in (x0 + i, x0 + 4 - i):
                    if p.r.random() < .92: p.set(x, 1 + i, z, c)
            p.set(x0 + 1, 1, z, "air"); p.set(x0 + 2, 1, z, "air"); p.set(x0 + 3, 1, z, "air"); p.set(x0 + 2, 2, z, "air")
        p.loot(x0 + 2, 1, z0 + 1, p.r.choice(("military", "medical", "military", "home")))
    p.set(11, 1, 12, "campfire")
    for x, z, d in ((9, 12, "west"), (13, 12, "east")): p.set(x, 1, z, "oak_stairs_" + d)
    for i in range(17):
        for q in ((i, 0), (i, 16), (0, i), (16, i)):
            if i not in (7, 8, 9): p.set(q[0], 1, q[1], p.r.choice(("sand", "cobblestone", "sand", "gravel")) if p.r.random() < .8 else "air")
    p.spot(8, 1, 8, "zombie"); p.spot(12, 1, 10, "zombie"); return done(p, 17, 17)
def haven(seed):
    """A safe zone: a walled yard with two gates, a watchtower in every corner, three traders and a fire in the middle. Nothing in it is broken."""
    p = Piece(seed); E = 36; C = E // 2; wall = ["polished_andesite"] * 3 + ["andesite", "stone_bricks"]
    for x in range(E + 1):
        for z in range(E + 1): p.set(x, 0, z, "gray_concrete" if abs(x - C) <= 2 else "smooth_stone" if max(abs(x - C), abs(z - C)) <= 6 else p.r.choice(("gravel", "coarse_dirt", "coarse_dirt")))
    p.shell((1, 1, 1), (E - 1, 4, E - 1), wall)
    for i in range(1, E):                        # iron on top, with teeth
        for q in ((i, 1), (i, E - 1), (1, i), (E - 1, i)): p.set(q[0], 5, q[1], "iron_bars" if i % 3 else "polished_andesite")
    for z in (1, E - 1):                         # gates
        for x in range(C - 2, C + 3):
            for y in (1, 2, 3, 4): p.set(x, y, z, "air")
            p.set(x, 5, z, "spruce_planks"); p.set(x, 6, z, "green_wool" if abs(x - C) == 1 else "white_wool")
        for x in (C - 3, C + 3):
            for y in range(1, 7): p.set(x, y, z, "log_y")
            p.set(x, 7, z, "lantern")
    for x0 in (2, E - 5):                        # towers with a guard on top
        for z0 in (2, E - 5):
            for x in (x0, x0 + 3):
                for z in (z0, z0 + 3): p.fill((x, 1, z), (x, 8, z), "log_y")
            p.fill((x0, 6, z0), (x0 + 3, 6, z0 + 3), "spruce_planks")
            for i in range(4):
                for q in ((x0 + i, z0), (x0 + i, z0 + 3), (x0, z0 + i), (x0 + 3, z0 + i)):
                    if p.get(q[0], 7, q[1]) in (None, "air"): p.set(q[0], 7, q[1], "oak_fence")
            p.fill((x0, 9, z0), (x0 + 3, 9, z0 + 3), "plank_slab"); p.set(x0 + 1, 7, z0 + 1, "lantern"); p.spot(x0 + 2, 7, z0 + 2, "guard")
    def stall(x0, z0, face, cloth, who, goods):  # a counter under a roof of cloth. face: which way the customers stand, -1 west, 1 east
        front = x0 + 4 if face > 0 else x0; back = x0 if face > 0 else x0 + 4
        p.fill((x0, 0, z0), (x0 + 4, 0, z0 + 6), "oak_planks")
        for z in range(z0, z0 + 7):
            p.fill((back, 1, z), (back, 3, z), "spruce_planks"); p.set(front, 1, z, "log_z")
            for i in range(5): p.set(x0 + i, 4, z, cloth if z % 2 else "white_wool")
        for x in range(x0, x0 + 5): p.fill((x, 1, z0), (x, 3, z0), "spruce_planks"); p.fill((x, 1, z0 + 6), (x, 3, z0 + 6), "spruce_planks")
        for i, k in enumerate(goods): p.set(back + face, 1, z0 + 1 + i * 2, k); p.set(back + face, 2, z0 + 1 + i * 2, "lantern" if i == 1 else k)
        p.spot(front - face, 1, z0 + 3, who)
    stall(8, 9, 1, "red_wool", "guns", ("bookshelf", "crafting_table", "bookshelf")); stall(24, 9, -1, "green_wool", "doctor", ("hay", "bookshelf", "bookshelf")); stall(24, 21, -1, "gray_wool", "garage", ("furnace", "crafting_table", "furnace"))
    p.fill((9, 0, 21), (13, 0, 27), "dirt")      # beds under a tent, where a fourth stall would be
    for z in range(21, 28):
        for i in range(3): p.set(8 + i, 1 + i, z, "green_wool"); p.set(14 - i, 1 + i, z, "green_wool")
        p.set(11, 4, z, "green_wool")
    for z in (22, 24, 26): p.set(11, 1, z, "hay")
    p.set(C, 1, C, "fire")
    for x, z, d in ((C - 3, C, "west"), (C + 3, C, "east"), (C, C - 3, "north"), (C, C + 3, "south")): p.set(x, 1, z, "oak_stairs_" + d)
    for x in (C - 6, C + 6):
        for z in (C - 6, C + 6): p.set(x, 1, z, "oak_fence"); p.set(x, 2, z, "lantern")
    p.spot(C, 3, C, "haven"); return done(p)
def runway(p, x0, z0, z1, first=None):
    for z in range(z0, z1 + 1):
        for x in range(x0, x0 + 15):
            k = p.r.choices(["gray_concrete", "cobbled_deepslate", "gravel"], [88, 6, 6])[0]
            if x in (x0, x0 + 14): k = "white_concrete" if p.r.random() < .9 else k
            elif x == x0 + 7 and z % 8 < 5: k = "white_concrete"
            p.set(x, 0, z, k)
        if z % 9 == 4:
            for x in (x0 - 1, x0 + 15): p.set(x, 0, z, "gravel"); p.set(x, 1, z, "redstone_lamp")
        else:
            for x in (x0 - 1, x0 + 15): p.set(x, 0, z, "gravel")
def airfield(seed):
    """The apron: a hangar, a tower, a helipad, and the middle of the runway."""
    p = Piece(seed); W, D = 47, 45
    for x in range(W):
        for z in range(D): p.set(x, 0, z, p.r.choices(["light_gray_concrete", "gravel", "coarse_dirt"], [84, 9, 7])[0])
    runway(p, 30, 0, D - 1)
    a = (2, 2, 22, 18); w = WALLS["metal"]       # hangar, open towards the runway
    p.shell((2, 1, 2), (22, 6, 18), w)
    for i in range(5): p.fill((2, 7 + i, 2 + 2 * i), (22, 7 + i, 3 + 2 * i), w); p.fill((2, 7 + i, 17 - 2 * i), (22, 7 + i, 18 - 2 * i), w); [p.fill((x, 7 + i, 4 + 2 * i), (x, 7 + i, 16 - 2 * i), w) for x in (2,)] if i < 4 else None
    p.fill((22, 1, 4), (22, 6, 16), "air"); decay(p, *a, 11, 6, 2.8); p.spot(12, 1, 10, "cargo" if seed % 2 else "plane")
    for q in ((4, 1, 4), (4, 1, 16), (8, 1, 16), (15, 1, 4), (18, 1, 16)): p.set(*q, "air"); p.loot(*q, "hangar")
    for q in ((6, 1, 3), (7, 1, 3), (3, 1, 13)): p.set(*q, "crafting_table" if q[0] == 7 else "oak_planks")
    b = (4, 34, 11, 41); building(p, *b, 3, "gray", "smooth_stone", "light_gray_stained_glass", ("north",), tall=True, step=1); decay(p, *b, 13, 2, 2.2); furnish(p, *b, 3, ["office", "police", "military"], per=1, n=3)
    for x in range(14, 27):                      # helipad
        for z in range(28, 41):
            d = ((x - 20) ** 2 + (z - 34) ** 2) ** .5
            if d < 6.4: p.set(x, 0, z, "yellow_concrete" if d > 5.3 else "white_concrete" if (x in (18, 22) and 31 <= z <= 37) or (z == 34 and 18 <= x <= 22) else "gray_concrete")
    p.spot(20, 1, 34, "heli" if seed % 2 else "chopper"); p.spot(26, 1, 23, "zombie"); p.spot(12, 1, 24, "zombie"); p.spot(37, 1, 36, "zombie"); p.spot(37, 1, 14, "plane" if seed % 2 else "zombie")
    for x, z in ((3, 23), (7, 26)): p.fill((x, 1, z), (x + 2, 2, z + 1), "red_concrete"); p.loot(x + 1, 1, z + 2, "oil")
    p.link(37, 1, 0, "north", "wl:runway", "wl:runway", "wl:runway"); p.link(37, 1, D - 1, "south", "wl:runway", "wl:runway", "wl:runway"); return done(p)
def runway_end(seed):
    p = Piece(seed); runway(p, 1, 0, 44)
    for z in range(38, 43):
        for x in range(3, 14, 2): p.set(x, 0, z, "white_concrete")
    if seed % 2: wreck(p, 11, 26, loot="garage")
    else: dead_tree(p, 0, 30)
    p.link(8, 1, 0, "north", "wl:runway", "wl:runway", "minecraft:empty"); return done(p)
DEEP = 9                                         # a bunker's floor lies this far under the ground
def bunker(seed):
    p = Piece(seed); w = WALLS["bunker"]; K = DEEP
    p.fill((0, 0, 0), (22, 5, 22), w); p.fill((1, 1, 1), (21, 4, 21), "air"); p.fill((1, 0, 1), (21, 0, 21), "smooth_stone")
    for i in range(1, 22):                       # a cross of corridors with a room in each corner
        for y in range(1, 5):
            if i not in (9, 10, 11, 12, 13):
                for q in ((9, i), (13, i), (i, 9), (i, 13)): p.set(q[0], y, q[1], p.r.choice(w))
    for x, z in ((9, 5), (13, 5), (9, 17), (13, 17), (5, 9), (17, 9)):
        for y in (1, 2): p.set(x, y, z, "air")
    for x, z in ((11, 3), (11, 19), (3, 11), (19, 11)): p.set(x, 5, z, "redstone_lamp")
    top = 22 + K
    for z in range(22, top + 1):
        y = z - 21                               # height of the step at this z
        p.fill((9, max(0, y - 1), z), (13, min(K, y + 4), z), w)
        for x in (10, 11, 12):
            for yy in range(y, y + 4): p.set(x, yy, z, "air") if yy <= K + 3 else None
            if y <= K: p.set(x, y, z, "stone_brick_stairs_south"); p.set(x, y - 1, z, "stone_bricks")
    p.fill((10, 1, 21), (12, 3, 22), "air"); p.fill((10, 1, 22), (12, 1, 22), "stone_brick_stairs_south"); p.fill((10, 0, 22), (12, 0, 22), "stone_bricks")
    # the hut on top
    for x in range(8, 15):
        for z in range(25, 35):
            if not (10 <= x <= 12 and z <= top): p.set(x, K, z, "gray_concrete")
            for y in range(K + 1, K + 5):
                if x in (8, 14) or z == 25: p.set(x, y, z, p.r.choice(w))
                elif y < K + 5: p.set(x, y, z, "air")
            p.set(x, K + 5, z, p.r.choice(w))
    for x in (9, 13): p.fill((x, K + 1, 34), (x, K + 4, 34), "iron_bars")
    rooms = (((1, 1, 9, 9), "military"), ((13, 1, 21, 9), "medical"), ((1, 13, 9, 21), "kitchen"), ((13, 13, 21, 21), "garage"))
    for (x0, z0, x1, z1), kind in rooms:
        s = free(p, x0 - 1, z0 - 1, x1 + 1, z1 + 1, 1); s = [q for q in s if x0 <= q[0] <= x1 and z0 <= q[2] <= z1 and (q[0] % 22 in (1, 21) or q[2] % 22 in (1, 21))]
        for _ in range(3 if kind == "military" else 2):
            if s: p.loot(*s.pop(), kind)
        for _ in range(4):
            if s: p.set(*s.pop(), {"military": "iron_bars", "medical": "white_wool", "kitchen": "furnace", "garage": "crafting_table"}[kind])
        p.spot((x0 + x1) // 2, 1, (z0 + z1) // 2, "zombie")
    p.spot(11, 1, 11, "zombie"); return p
def lone_wreck(seed):
    p = Piece(seed); wreck(p, 1, 1, loot="garage" if seed % 2 else None)
    for _ in range(4): p.b.setdefault((p.r.choice((0, 4)), 1, p.r.randint(0, 6)), p.r.choice(("gravel", "cobble_slab")))
    for x in range(5):
        for z in range(7): p.set(x, 0, z, p.r.choice(("gravel", "coarse_dirt")))
    return p
def lone_wall(seed):
    p = Piece(seed); w = WALLS[p.r.choice(("brick", "stone", "clay"))]
    for x in range(9):
        for z in range(9): p.set(x, 0, z, p.r.choice(("gravel", "coarse_dirt", "cobblestone")))
    for i in range(9):
        for y in range(1, 1 + max(0, round(4.5 - i * .5 + p.r.uniform(-1, 1)))): p.set(i, y, 0, p.r.choice(w)); p.set(0, y, i, p.r.choice(w))
    p.loot(1, 1, 1, p.r.choice(("home", "kitchen", "office")))
    for _ in range(6): p.b.setdefault((p.r.randint(1, 8), 1, p.r.randint(1, 8)), p.r.choice(("cobble_slab", "cobblestone")))
    p.spot(5, 1, 5, "zombie"); return p
def lone_tree(seed): p = Piece(seed); dead_tree(p, 3, 3, 1); p.set(3, 0, 3, "dirt"); return p

# pool -> {piece name: (weight, piece)}. Pieces called street_ and cross_ follow the ground, all others stand level
DOWN = {"highrise_1": (4, lambda: highrise(100, 9)), "highrise_2": (4, lambda: highrise(101, 13)), "highrise_3": (4, lambda: highrise(102, 11, True)), "highrise_4": (4, lambda: highrise(103, 8, True)), "offices_1": (4, lambda: offices(4, 6)), "offices_2": (4, lambda: offices(5, 9)), "slab_1": (3, lambda: slab(104, 7)), "slab_2": (3, lambda: slab(105, 6)),
        "hospital": (3, lambda: hospital(107)), "mall": (3, lambda: mall(108)), "deck_1": (3, lambda: deck(109)), "police": (2, lambda: police(12)), "park_1": (1, lambda: park(18)), "collapsed_1": (2, lambda: collapsed(20))}
MIDDLE = {"apartments_1": (4, lambda: apartments(1, 4)), "apartments_2": (4, lambda: apartments(2, 5)), "apartments_3": (3, lambda: apartments(3, 3)), "slab_3": (2, lambda: slab(106, 4)), "store_1": (4, lambda: store(9)), "store_2": (3, lambda: store(10)), "gas": (2, lambda: gas(11)), "clinic": (3, lambda: clinic(13)), "garage_1": (3, lambda: garage(14)), "church": (2, lambda: church(110)), "deck_2": (2, lambda: deck(112)),
          "parking_1": (2, lambda: parking(16)), "park_2": (2, lambda: park(19)), "collapsed_2": (3, lambda: collapsed(21)), "warehouse_1": (2, lambda: warehouse(22)), "small_house_0": (2, lambda: small_house(120))}
EDGE = {**{f"small_house_{i}": (4, lambda i=i: small_house(120 + i)) for i in range(1, 9)}, "house_1": (4, lambda: house(6)), "house_2": (4, lambda: house(7)), "house_3": (3, lambda: house(8)), "trailers_1": (4, lambda: trailers(130)), "trailers_2": (4, lambda: trailers(131)), "garage_2": (2, lambda: garage(15, "van")), "warehouse_2": (2, lambda: warehouse(23)), "parking_2": (1, lambda: parking(17)), "store_3": (2, lambda: store(24)), "yard": (3, lambda: park(25))}
GAPS = {"alley_1": (1, lambda: alley(140)), "alley_2": (1, lambda: alley(141)), "alley_3": (1, lambda: alley(142, 7)), "alley_4": (1, lambda: alley(143, 3))}
street_ = lambda z, *a: {f"street_{z}{i}": (n, lambda i=i, l=l, q=q: street(200 + 20 * "dms".index(z) + i, z, l, q)) for i, (n, l, q) in enumerate(a)}
cross_ = lambda z, *a: {f"cross_{z}{i}": (n, lambda i=i, q=q: cross(300 + 20 * "dms".index(z) + i, z, q)) for i, (n, q) in enumerate(a)}
POOLS = {"center": {"plaza_1": (1, lambda: plaza(30, "park")), "plaza_2": (1, lambda: plaza(31, "square"))}, "town_center": {"town_plaza": (1, lambda: plaza(32, "town"))},
         "street_d": street_("d", (3, 42, (10, 31)), (3, 38, (18,)), (2, 26, (12,))), "street_m": street_("m", (3, 40, (10, 30)), (3, 28, (14,)), (2, 46, (12, 34))), "street_s": {**street_("s", (3, 38, (9, 28)), (3, 24, (12,)), (2, 50, (9, 26, 42))), "street_s_jog1": (2, lambda: jog(270, "s", 9, 26)), "street_s_jog2": (2, lambda: jog(271, "s", -13, 34))},
         "cross_m": cross_("m", (2, "nesw"), (3, "nes"), (3, "new"), (2, "ne"), (2, "nw")), "cross_s": cross_("s", (1, "nesw"), (3, "nes"), (3, "new"), (3, "ne"), (3, "nw"), (3, "n")), "lots_d": DOWN, "lots_m": MIDDLE, "lots_s": EDGE, "gaps": GAPS,
         "farm": {"farm_1": (1, lambda: farm(40)), "farm_2": (1, lambda: farm(41))}, "gas_station": {"gas_station_1": (1, lambda: gas(42, False)), "gas_station_2": (1, lambda: gas(43, False))}, "bunker": {"bunker_1": (1, lambda: bunker(44)), "bunker_2": (1, lambda: bunker(45))},
         "oil_rig": {"oil_rig": (1, lambda: rig(46))}, "radio_tower": {"radio_tower": (1, lambda: tower(47))}, "camp": {"camp_1": (1, lambda: camp(48)), "camp_2": (1, lambda: camp(49)), "haven": (2, lambda: haven(50))}, "airfield": {"airfield_1": (1, lambda: airfield(150)), "airfield_2": (1, lambda: airfield(151))}, "runway": {"runway_1": (1, lambda: runway_end(152)), "runway_2": (1, lambda: runway_end(153))},
         "scraps": {**{f"wreck_{i}": (3, lambda i=i: lone_wreck(50 + i)) for i in range(4)}, **{f"wall_{i}": (2, lambda i=i: lone_wall(60 + i)) for i in range(3)}}}
FALLBACK = {"lots_d": "gaps", "lots_m": "gaps", "lots_s": "gaps"}
follows = lambda k: k.startswith(("street_", "cross_"))
TREES = {f"tree_{i}": (lambda i=i: lone_tree(70 + i)) for i in range(5)}
# structure -> (start pool, depth, reach, start height, how the land gives way, weight among the sites)
S_ = lambda pool, weight, land="beard_thin", depth=1, reach=40, height=-FOOT: (pool, depth, reach, height, land, weight)
STRUCTURES = {"city": S_("center", 7, depth=10, reach=116), "town": S_("town_center", 5, depth=6, reach=80), "farm": S_("farm", 4), "gas_station": S_("gas_station", 3), "bunker": S_("bunker", 4, "none", reach=60, height=-DEEP), "oil_rig": S_("oil_rig", 4), "radio_tower": S_("radio_tower", 2), "camp": S_("camp", 3), "airfield": S_("airfield", 4, "beard_box", 2, 80), "scraps": S_("scraps", 1, "none", reach=20, height=0)}
# sets: one site per 16 chunks (256 blocks), and small things in between
SETS = {"sites": (16, 7, 82540117, [k for k in STRUCTURES if k != "scraps"]), "scraps": (5, 2, 61309284, ["scraps"])}

# ---------------------------------------------------------------- files
EXTRA = {}                                       # pieces without a pool, for the scripts
import city; city.extend(sys.modules[__name__])
import sites; sites.extend(sys.modules[__name__])
import foes; foes.extend(sys.modules[__name__])
SETS["sites"][3][:] = [k for k in STRUCTURES if k != "scraps"]
def _size(p): lo = [min(q[i] for q in p.b) for i in range(3)]; hi = [max(q[i] for q in p.b) for i in range(3)]; hi[1] = max(hi[1], p.tall - 1); return lo, [hi[i] - lo[i] + 1 for i in range(3)]
FACING = {"north": 2, "south": 3, "west": 4, "east": 5}
def java_nbt(p, version, spots, new=False):
    """spots(mark) -> entity data, or None. new: the format since 26.3, where a block is id and properties."""
    lo, size = _size(p); pal, key, blocks = [], {}, []; link = {q[:3]: q[3:] for q in p.links}; loot = {(x, y, z): k[5:] for x, y, z, k in p.marks if k.startswith("loot:")}
    for (x, y, z), k in sorted(p.b.items(), key=lambda q: (q[0][1], q[0][0], q[0][2])):
        name, props = BLOCKS[k][0]; extra = None; props = dict(props)
        if k in THIN:
            for s, (dx, dz) in SIDES.items(): o = p.get(x + dx, y, z + dz); props[s] = "true" if o == k or full(o) or (k != "oak_fence" and o in THIN and o != "oak_fence") else "false"
            props["waterlogged"] = "false"
        if k == "redstone_lamp": props["lit"] = "false"
        if (x, y, z) in link:
            way, own, target, pool, first = link[x, y, z]; name, props = "jigsaw", {"orientation": way + "_up"}; extra = {"id": "minecraft:jigsaw", "name": own, "target": target, "pool": pool, "final_state": "minecraft:" + BLOCKS[k][0][0], "joint": "aligned", "placement_priority": first, "selection_priority": first}
        if (x, y, z) in p.signs: extra = {"id": "minecraft:sign", "front_text": {"messages": p.signs[x, y, z], "color": "black", "has_glowing_text": False}, "back_text": {"messages": [""] * 4, "color": "black", "has_glowing_text": False}, "is_waxed": True}
        if (x, y, z) in loot: extra = {"id": "minecraft:barrel", "LootTable": "wl:cache/" + loot[x, y, z]}
        i = json.dumps([name, props])
        if i not in key: key[i] = len(pal); pal.append({"id" if new else "Name": "minecraft:" + name, **({"properties" if new else "Properties": props} if props else {})})
        blocks.append({"state": key[i], "pos": [x - lo[0], y - lo[1], z - lo[2]], **({"nbt": extra} if extra else {})})
    ents = []
    for x, y, z, k in p.marks:
        e = spots(k)
        if e: at = [x - lo[0], y - lo[1], z - lo[2]]; ents.append({"pos": [at[0] + .5, float(at[1]) + (.5 if k.startswith("loot") else 0), at[2] + .5], "blockPos": at, "nbt": e})
    return nbt.java({"DataVersion": version, "size": size, "palette": pal, "blocks": blocks, "entities": ents})
def bedrock_nbt(p):
    lo, (X, Y, Z_) = _size(p); pal, key, data = [], {}, {}; idx = [-1] * (X * Y * Z_); link = {q[:3]: q[3:] for q in p.links}; b = {q: ((BLOCKS[k][1][0] if ":" in BLOCKS[k][1][0] else "minecraft:" + BLOCKS[k][1][0], BLOCKS[k][1][1])) for q, k in p.b.items()}
    for x, y, z, k in p.marks:                   # the block under a container knows what belongs in it, and a spot turns into its zombie or car
        if k.startswith("loot:"): n = KINDS.index(k[5:]); b[x, y - 1, z] = ("wl:cache", {"wl:kind": n % 16, "wl:more": n // 16})
        else: b[x, y, z] = ("wl:spot", {"wl:kind": ALL_SPOTS.index(k) % 16, "wl:more": ALL_SPOTS.index(k) // 16})
    for (x, y, z), (name, st) in b.items():
        i = ((x - lo[0]) * Y + y - lo[1]) * Z_ + z - lo[2]
        if (x, y, z) in link:
            way, own, target, pool, first = link[x, y, z]; data[str(i)] = {"block_entity_data": {"id": "JigsawBlock", "isMovable": nbt.Byte(1), "x": x, "y": y, "z": z, "name": own, "target": target, "target_pool": pool, "final_state": name, "joint": "aligned", "selection_priority": first, "placement_priority": first}}
            name, st = "minecraft:jigsaw", {"facing_direction": FACING[way], "rotation": 0}
        if (x, y, z) in p.signs:
            side = lambda t: {"Text": t, "TextOwner": "", "SignTextColor": -16777216, "IgnoreLighting": nbt.Byte(0), "HideGlowOutline": nbt.Byte(0), "PersistFormatting": nbt.Byte(1), "FilteredText": ""}
            data[str(i)] = {"block_entity_data": {"id": "Sign", "isMovable": nbt.Byte(1), "x": x, "y": y, "z": z, "FrontText": side("\n".join(p.signs[x, y, z]).rstrip()), "BackText": side(""), "IsWaxed": nbt.Byte(1), "LockedForEditingBy": nbt.Long(-1)}}
        j = json.dumps([name, st])
        if j not in key: key[j] = len(pal); pal.append({"name": name, "states": st, "version": 18163713})
        idx[i] = key[j]
    return nbt.bedrock({"format_version": 1, "size": [X, Y, Z_], "structure": {"block_indices": [idx, [-1] * len(idx)], "entities": [], "palette": {"default": {"block_palette": pal, "block_position_data": data}}}, "structure_world_origin": [0, 0, 0]})

def every(work=None):
    """All pieces by name, or what work(name, piece) makes of them, on as many cores as there are. Drawing them all takes a while."""
    global _TODO; _TODO = ({k: f for q in (*POOLS.values(), EXTRA) for k, f in ((k, v[1] if isinstance(v, tuple) else v) for k, v in q.items())}, work)
    try: import multiprocessing as mp; ctx = mp.get_context("fork")
    except ValueError: return dict(map(_one, _TODO[0]))
    with ctx.Pool() as pool: return dict(pool.imap_unordered(_one, _TODO[0], 4))
def _one(k): f, work = _TODO; p = f[k](); return k, work(k, p) if work else p

# ---------------------------------------------------------------- picture
COLORS = {"lime_concrete": (94, 168, 24), "uranium_ore": (120, 236, 70), "street_lamp": (100, 160, 120), "lantern_up": (240, 180, 80), "quartz_block": (232, 226, 218), "obsidian": (24, 18, 38), "reinforced_deepslate": (92, 100, 94), "iron_block": (220, 220, 220), "gold_block": (246, 208, 62), "coal_block": (22, 22, 24), "moss_block": (90, 110, 46), "moss_carpet": (90, 110, 46), "gray_carpet": (70, 74, 78), "leaves": (62, 100, 36), "grass_block": (112, 138, 66), "short_grass": (112, 142, 62), "fern": (88, 122, 54), "mossy_stone_bricks": (112, 120, 98), "mossy_cobblestone": (108, 118, 92), "polished_blackstone_bricks": (50, 45, 52),
          "cracked_polished_blackstone_bricks": (46, 40, 48), "blackstone": (44, 38, 44), "basalt": (78, 78, 82), "blue_concrete": (45, 47, 143), "green_concrete": (73, 91, 36), "black_wool": (24, 24, 28), "blue_wool": (54, 58, 158), "red_wool": (160, 40, 34), "green_wool": (84, 108, 28), "gray_wool": (62, 68, 72), "white_wool": (232, 236, 236), "sandstone": (216, 202, 156), "sand_slab": (216, 202, 156), "rail": (126, 110, 84), "stone": (125, 125, 125), "tuff": (108, 109, 102), "orange_terracotta": (162, 84, 38), "gray_stained_glass": (70, 76, 82), "fire": (250, 140, 40), "dark_oak_planks": (66, 43, 21), **{f"vine_{d}": (70, 108, 40) for d in SIDES}, **{f"sign_{d}": (180, 148, 92) for d in SIDES},
          "gray_concrete": (74, 78, 82), "cobbled_deepslate": (84, 84, 88), "gravel": (132, 126, 124), "coarse_dirt": (120, 86, 60), "dirt": (134, 96, 67), "smooth_stone": (158, 158, 158), "andesite": (136, 136, 136), "yellow_concrete": (240, 175, 22), "white_concrete": (207, 213, 214), "light_gray_concrete": (125, 125, 115), "stone_bricks": (122, 121, 122), "cracked_stone_bricks": (110, 109, 108), "bricks": (150, 97, 83), "terracotta": (152, 94, 67),
          "light_gray_stained_glass": (190, 205, 215), "glass_pane": (190, 220, 230), "red_concrete": (142, 32, 32), "oak_planks": (162, 130, 78), "spruce_planks": (114, 84, 48), "barrel": (240, 60, 220), "cobblestone": (127, 127, 127), "iron_bars": (110, 115, 115), "redstone_lamp": (120, 60, 40), "polished_andesite": (150, 155, 155), "black_concrete": (12, 14, 18), "cyan_terracotta": (86, 91, 91), "water": (60, 90, 200), "white_terracotta": (209, 178, 161), "light_gray_terracotta": (135, 106, 97), "brown_terracotta": (77, 51, 35), "green_wool": (84, 109, 27), "gray_wool": (62, 68, 71), "hay": (190, 160, 30), "sand": (219, 207, 163)}
def picture(p, s=4):
    from PIL import Image, ImageDraw
    lo, (X, Y, Z_) = _size(p); im = Image.new("RGB", ((X + Z_) * s + 8, (X + Z_) * s // 2 + Y * s + 12), (205, 190, 160)); d = ImageDraw.Draw(im)
    vis = {q: k for q, k in p.b.items() if k != "air"}
    for (x, y, z), k in sorted(vis.items(), key=lambda q: (q[0][0] + q[0][2], q[0][1])):
        if all(full(vis.get(q)) for q in ((x + 1, y, z), (x, y + 1, z), (x, y, z + 1))): continue
        c = COLORS.get(k) or ((114, 84, 48) if "spruce" in k else (162, 130, 78) if "oak" in k or "log" in k or "plank" in k else (120, 120, 120)); a, b, e = x - lo[0], y - lo[1], z - lo[2]
        u, v = (a - e + Z_) * s + 2, (a + e) * s // 2 + (Y - b) * s; f = lambda m: tuple(int(q * m) for q in c)
        d.polygon([(u, v), (u + s, v + s // 2), (u, v + s), (u - s, v + s // 2)], fill=c); d.polygon([(u - s, v + s // 2), (u, v + s), (u, v + 2 * s), (u - s, v + s // 2 + s)], fill=f(.72)); d.polygon([(u + s, v + s // 2), (u, v + s), (u, v + 2 * s), (u + s, v + s // 2 + s)], fill=f(.56))
    return im
if __name__ == "__main__":
    import sys
    from PIL import Image, ImageDraw
    P = [(n, f()) for pool in POOLS.values() for n, (_, f) in pool.items()] + [(n, f()) for n, f in TREES.items()]; W = 6; ims = [(n, picture(p)) for n, p in P]; cw, ch = max(i.width for _, i in ims), max(i.height for _, i in ims)
    sheet = Image.new("RGB", (W * cw, (len(ims) + W - 1) // W * ch), (205, 190, 160))
    for i, (n, im) in enumerate(ims): sheet.paste(im, (i % W * cw, i // W * ch + ch - im.height)); ImageDraw.Draw(sheet).text((i % W * cw + 4, i // W * ch + 4), n, fill=(0, 0, 0))
    sheet.save(sys.argv[1]); print(sheet.size, sum(len(p.b) for _, p in P), "blocks", {n: (sum(k.startswith("loot") for *_, k in p.marks), sum(not k.startswith("loot") for *_, k in p.marks)) for n, p in P})
