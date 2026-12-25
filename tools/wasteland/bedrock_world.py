"""Bedrock world: the game's own Overworld biomes turned into wasteland, roads, ruins and containers that fill up again. Called by build_bedrock.py, which passes its helpers.
bedrock_biomes.json holds the parts of the game's biome files that stay as they are."""
import json, os
from PIL import Image
import world as W
from data import ITEMS, GUNS, MEDS

LOOK = {   # sky, fog, grass, top, below, what lies on top in patches: (noise from, to, block)
    "wastes": ("#c9ad7c", "#bfa273", "#9c8449", "coarse_dirt", "dirt", [(.25, 1.0, "grass_block"), (-1.0, -.55, "gravel")]),
    "dunes":  ("#d9b777", "#d1ae70", "#a88d4c", "sand", "sand", [(.6, 1.0, "coarse_dirt")]),
    "ash":    ("#a39a8d", "#978e82", "#7d7458", "coarse_dirt", "dirt", [(.35, 1.0, "tuff"), (-1.0, -.4, "gravel")])}
def kind(n):
    if any(x in n for x in ("desert", "mesa", "savanna", "beach", "warm", "jungle", "mushroom")): return "dunes"
    if any(x in n for x in ("cold", "ice", "frozen", "taiga", "roofed", "extreme", "peaks", "slopes", "grove", "snow", "pale", "stone")): return "ash"
    return "wastes"

# roads: a narrow band of a very wide noise is an endless winding line, a different one for every seed
ROAD_SCALE = .006; ROAD = [(-.016, .016, "gravel"), (-.01, .01, "gray_concrete")]

def build(B):
    w, BP, RP, FMT = (B[k] for k in ("w", "BP", "RP", "FMT")); m = lambda k: "minecraft:" + k
    # ---------------------------------------------------------------- biomes
    for n, keep in json.load(open(os.path.join(B["HERE"], "bedrock_biomes.json"))).items():
        k = kind(n); sky, fog, grass, top, mid, patches = LOOK[k]
        w(BP, f"biomes/{n}.biome.json", {"format_version": "1.26.30", "minecraft:biome": {"description": {"identifier": m(n)}, "components": {**keep, "minecraft:climate": {"downfall": 0.0, "snow_accumulation": [0.0, 0.0], "temperature": 2.0},
            "minecraft:surface_builder": {"builder": {"type": "minecraft:overworld", "sea_floor_depth": 3, "sea_floor_material": m("gravel"), "foundation_material": m("stone"), "mid_material": m(mid), "top_material": m(top), "sea_material": m("sand")}},     # the seas dried up: sand up to the old shore
            "minecraft:surface_material_adjustments": {"adjustments": [{"materials": {"top_material": m(b)}, "noise_frequency_scale": .0625, "noise_range": [lo, hi]} for lo, hi, b in patches] + [{"materials": {"top_material": m(b)}, "noise_frequency_scale": ROAD_SCALE, "noise_range": [lo, hi]} for lo, hi, b in ROAD]},      # the last one that fits wins
            "minecraft:tags": {"tags": ["overworld", "monster", "animal", "wl_wasteland", "wl_" + k]}}}})       # without their old tags no trees, flowers or villages belong here
        w(RP, f"biomes/{n}.client_biome.json", {"format_version": "1.21.40", "minecraft:client_biome": {"description": {"identifier": m(n)}, "components": {"minecraft:sky_color": {"sky_color": sky}, "minecraft:fog_appearance": {"fog_identifier": f"wl:{k}"}, "minecraft:water_appearance": {"surface_color": "#5d6b46"},
            "minecraft:grass_appearance": {"color": grass}, "minecraft:foliage_appearance": {"color": "#8a7440"}}}})
    for k, (_, fog, *_) in LOOK.items(): w(RP, f"fogs/{k}.json", {"format_version": "1.16.100", "minecraft:fog_settings": {"description": {"identifier": f"wl:{k}"}, "distance": {"air": {"fog_start": .72, "fog_end": 1.0, "fog_color": fog, "render_distance_type": "render"}, "weather": {"fog_start": .4, "fog_end": .9, "fog_color": fog, "render_distance_type": "render"}}}})
    # ---------------------------------------------------------------- roads and what grows
    H = "query.heightmap(variable.worldx, variable.worldz)"
    tag = lambda t: [{"test": "has_biome_tag", "operator": "==", "value": t}]
    def block_feature(k, blocks, replace, on=None): w(BP, f"features/{k}.json", {"format_version": "1.21.40", "minecraft:single_block_feature": {"description": {"identifier": f"wl:{k}"}, "places_block": [{"block": m(b), "weight": n} for b, n in blocks], "enforce_placement_rules": False, "enforce_survivability_rules": False, "may_replace": [m(x) for x in replace], **({"may_attach_to": {"bottom": [m(x) for x in on], "min_sides_must_attach": 1, "auto_rotate": False}} if on else {})}})
    def rule(k, feature, where, spread, stage="after_surface_pass"): w(BP, f"feature_rules/{k}.json", {"format_version": "1.21.60", "minecraft:feature_rules": {"description": {"identifier": f"wl:{k}", "places_feature": f"wl:{feature}"}, "conditions": {"placement_pass": stage, "minecraft:biome_filter": tag(where)}, "distribution": spread}})
    anywhere = {"distribution": "uniform", "extent": [0, 15]}
    block_feature("crack", [("gravel", 3), ("cobbled_deepslate", 2), ("coarse_dirt", 1)], ["gray_concrete"]); rule("crack_rule", "crack", "wl_wasteland", {"iterations": 14, "x": anywhere, "z": anywhere, "y": H + " - 1"}, "surface_pass")
    dry = ["coarse_dirt", "sand", "dirt", "grass_block"]
    block_feature("dead_bush", [("deadbush", 1)], ["air"], dry); block_feature("dry_grass", [("short_dry_grass", 1), ("tall_dry_grass", 1)], ["air"], dry)
    for k, n in (("dead_bush", 5), ("dry_grass", 9)): rule(k + "_rule", k, "wl_wasteland", {"iterations": n, "x": anywhere, "z": anywhere, "y": H})
    trees = {k: f() for k, f in W.TREES.items()}
    for k in trees: w(BP, f"features/{k}.json", {"format_version": "1.21.40", "minecraft:structure_template_feature": {"description": {"identifier": f"wl:{k}"}, "structure_name": f"wl:{k}", "adjustment_radius": 2, "facing_direction": "random", "constraints": {"grounded": {}, "unburied": {}, "block_intersection": {"block_allowlist": [m(x) for x in ("air", "deadbush", "short_dry_grass", "tall_dry_grass", *dry)]}}}})
    w(BP, "features/dead_tree.json", {"format_version": "1.21.40", "minecraft:weighted_random_feature": {"description": {"identifier": "wl:dead_tree"}, "features": [[f"wl:{k}", 1] for k in trees]}})
    for k, n in (("ash", 2), ("wastes", 9)): rule(f"dead_trees_{k}", "dead_tree", "wl_" + k, {"iterations": 1, "scatter_chance": {"numerator": 1, "denominator": n}, "x": anywhere, "z": anywhere, "y": H})
    # ---------------------------------------------------------------- ruins
    def put(k, data): p = os.path.join(BP, f"structures/wl/{k}.mcstructure"); os.makedirs(os.path.dirname(p), exist_ok=True); open(p, "wb").write(data)
    for k, p in trees.items(): put(k, W.bedrock_nbt(p))
    V = "1.21.20"
    for pool, pieces in W.POOLS.items():
        w(BP, f"worldgen/template_pools/{pool}.json", {"format_version": V, "minecraft:template_pool": {"description": {"identifier": f"wl:{pool}"}, "elements": [{"element": {"element_type": "minecraft:single_pool_element", "location": f"wl/{k}", "projection": "terrain_matching" if W.follows(k) else "rigid"}, "weight": n} for k, (n, _) in pieces.items()], **({"fallback": f"wl:{W.FALLBACK[pool]}"} if pool in W.FALLBACK else {})}})
    for k, data in W.every(lambda k, p: W.bedrock_nbt(p)).items(): put(k, data)
    for k, (pool, depth, reach, height, land, _) in W.STRUCTURES.items():
        w(BP, f"worldgen/structures/{k}.json", {"format_version": V, "minecraft:jigsaw": {"description": {"identifier": f"wl:{k}"}, "biome_filters": tag("wl_wasteland"), "step": "raw_generation" if k == "scraps" else "surface_structures", "terrain_adaptation": land, "start_pool": f"wl:{pool}", "max_depth": depth, "max_distance_from_center": {"horizontal": reach, "vertical": 80}, "start_height": {"type": "constant", "value": {"absolute": height}}, "heightmap_projection": "world_surface", "liquid_settings": "ignore_waterlogging"}})
    for k, (spacing, gap, salt, names) in W.SETS.items(): w(BP, f"worldgen/structure_sets/{k}.json", {"format_version": V, "minecraft:structure_set": {"description": {"identifier": f"wl:{k}"}, "placement": {"type": "minecraft:random_spread", "salt": salt, "separation": gap, "spacing": spacing, "spread_type": "linear"}, "structures": [{"structure": f"wl:{n}", "weight": W.STRUCTURES[n][5]} for n in names]}})
    # ---------------------------------------------------------------- two helper blocks: the floor under a container knows what belongs in it, and a spot turns into a zombie or a car when somebody comes near
    states = lambda n: {"wl:kind": {"values": {"min": 0, "max": n - 1}}}
    w(BP, "blocks/cache.json", {"format_version": FMT, "minecraft:block": {"description": {"identifier": "wl:cache", "menu_category": {"category": "none"}, "states": states(len(W.KINDS))}, "components": {"minecraft:display_name": "tile.wl:cache.name", "minecraft:geometry": "minecraft:geometry.full_block", "minecraft:material_instances": {"*": {"texture": "wl_floor", "render_method": "opaque"}}, "minecraft:destructible_by_mining": {"seconds_to_destroy": 2}, "minecraft:destructible_by_explosion": {"explosion_resistance": 6}, "minecraft:movable": {"movement_type": "immovable"}, "minecraft:loot": "loot_tables/wl/empty.json", "minecraft:map_color": "#8a8a8a"}}})
    w(BP, "blocks/spot.json", {"format_version": FMT, "minecraft:block": {"description": {"identifier": "wl:spot", "menu_category": {"category": "none"}, "states": {**states(16), "wl:more": {"values": {"min": 0, "max": 3}}}}, "components": {"minecraft:geometry": "minecraft:geometry.full_block", "minecraft:material_instances": {"*": {"texture": "wl_blank", "render_method": "alpha_test", "ambient_occlusion": False, "face_dimming": False}}, "minecraft:collision_box": False, "minecraft:selection_box": False, "minecraft:light_dampening": 0, "minecraft:loot": "loot_tables/wl/empty.json", "minecraft:movable": {"movement_type": "immovable"}, "minecraft:tick": {"interval_range": [20, 30], "looping": True}, "wl:spot": {}}}})
    floor = Image.new("RGBA", (16, 16)); px = floor.load()
    import random; r = random.Random(3)
    for x in range(16):
        for y in range(16): v = 158 + r.randint(-7, 7) - (14 if y == 15 or x == 15 else 0); px[x, y] = (v, v, v, 255)
    w(RP, "textures/blocks/wl/floor.png", floor); w(RP, "textures/blocks/wl/blank.png", Image.new("RGBA", (16, 16), (0, 0, 0, 0)))
    # ---------------------------------------------------------------- medicine
    for k, d in MEDS.items():
        p = os.path.join(BP, f"items/{k}.json"); j = json.load(open(p)); j["minecraft:item"]["components"].update({"minecraft:food": {"nutrition": 0, "saturation_modifier": 0.0, "can_always_eat": True}, "minecraft:use_animation": "bow", "minecraft:use_modifiers": {"use_duration": d["time"], "movement_modifier": .5}}); w(BP, f"items/{k}.json", j)
    own = lambda k: k if ":" in k else "wl:" + k
    return dict(terrain={"wl_floor": {"textures": "textures/blocks/wl/floor"}, "wl_blank": {"textures": "textures/blocks/wl/blank"}}, lang=["tile.wl:cache.name=Floor"], blocks={"wl:cache": {"sound": "stone"}, "wl:spot": {"sound": "stone"}},
        cfg=dict(WORLD=dict(kinds=W.KINDS, spots=W.ALL_SPOTS, posts=W.POSTS, back=W.nuclear.BACK, lucky=W.LUCKY, rolls=W.ROLLS, restock=W.RESTOCK, hp=W.WRECK_HP, fuel=W.WRECK_FUEL, loot={k: [[own(i), n, lo, hi] for i, n, lo, hi in v] for k, v in W.LOOT.items()}), MEDS={f"wl:{k}": d["effects"] for k, d in MEDS.items()}))
