"""Java world: dry land, winding roads, ruins and containers that fill up again. Called by build_java.py, which passes its helpers.
The game's own files are read from both versions and changed in a few places, because their formats differ."""
import copy, json, os, random, zipfile
import nuclear, people as P, world as W
from skills import XP

BIOMES = {   # name: temperature range, sky, fog, grass, (cow, pig, sheep, chicken), dust
    "wastes": ((-.35, .3), "#c9ad7c", "#bfa273", "#9c8449", (6, 6, 5, 6)),
    "dunes":  ((.3, 1), "#d9b777", "#d1ae70", "#a88d4c", (0, 0, 0, 2)),
    "ash":    ((-1, -.35), "#a39a8d", "#978e82", "#7d7458", (2, 3, 2, 2))}
DRY = {"continents": (.3, .2, .06, .5), "erosion": (.45, .5, .1, .8)}      # times, plus, lowest, highest: always inland and mostly flat
SEA = 30                                                                      # everything above this is dry

def build(B):
    w, fn, T, J, DP, OV, comps, stack = (B[k] for k in ("w", "fn", "T", "J", "DP", "OV", "comps", "stack")); V = "wl.v"
    for ver, root, new in (("26.2", "", False), ("26.4.1", OV + "/", True)):
        z = zipfile.ZipFile(os.path.join(B["VERSIONS"], ver, ver + ".jar")); read = lambda p: json.loads(z.read(f"data/minecraft/worldgen/{p}.json")); data_version = json.loads(z.read("version.json"))["world_version"]
        put = lambda p, d: w(DP, f"{root}data/{p}.json", d)
        st = lambda n, p=None: ({"id": "minecraft:" + n, "properties": p} if p else "minecraft:" + n) if new else {"Name": "minecraft:" + n, **({"Properties": p} if p else {})}
        # ---- the shape of the land
        inner, a, b = ("input", "left", "right") if new else ("argument", "argument1", "argument2")
        for f, (times, plus, low, high) in DRY.items():
            d = read(f"density_function/overworld/{f}"); d[inner] = {"type": "minecraft:clamp", "input": {"type": "minecraft:add", a: plus, b: {"type": "minecraft:mul", a: times, b: d[inner]}}, "min": low, "max": high}; put(f"minecraft/worldgen/density_function/overworld/{f}", d)
        # caves rarely break through to the surface, or cities would stand next to craters
        put("minecraft/worldgen/density_function/overworld/caves/entrances", {"type": "minecraft:add", a: .3, b: read("density_function/overworld/caves/entrances")})
        # ---- what it is made of. The road noise is near zero along endless winding lines
        noise = lambda o: {"base_amplitude": 1.0, "base_octave": o, "octave_count": 1} if new else {"firstOctave": o, "amplitudes": [1.0]}
        put("wl/worldgen/noise/road", noise(-9)); put("wl/worldgen/noise/cracks", noise(-3)); put("wl/worldgen/noise/patches", noise(-6))
        block = lambda n, p=None: {"type": "minecraft:block", "result_state": st(n, p)}
        when = lambda c, r: {"type": "minecraft:condition", "if_true": c, "then_run": r}; seq = lambda *r: {"type": "minecraft:sequence", "sequence": list(r)}
        near = lambda n, lo, hi: {"type": "minecraft:noise_threshold", "noise": n, "min_threshold": lo, "max_threshold": hi}; biome = lambda b: {"type": "minecraft:biome", "biome_is": "wl:" + b}
        floor = lambda deep: {"type": "minecraft:stone_depth", "add_surface_depth": deep, "offset": 0, "secondary_depth_range": 0, "surface_type": "floor"}
        R = .0125
        surface = seq(
            when(floor(False), seq(
                when(near("wl:road", -R, R), seq(when(near("wl:cracks", .42, 9), block("gravel")), when(near("wl:cracks", -9, -.5), block("cobbled_deepslate")), block("gray_concrete"))),
                when(near("wl:road", -R * 1.7, R * 1.7), seq(when(near("wl:cracks", .1, 9), block("coarse_dirt")), block("gravel"))),
                when(biome("dunes"), seq(when(near("wl:patches", .45, 9), block("coarse_dirt")), block("sand"))),
                when(biome("ash"), seq(when(near("wl:patches", .3, 9), block("tuff")), when(near("wl:patches", -9, -.35), block("gravel")), when(near("wl:cracks", .35, 9), block("gravel")), block("coarse_dirt"))),
                when(near("wl:patches", .45, 9), block("grass_block", {"snowy": "false"})), when(near("wl:patches", .12, 9), when(near("wl:cracks", -.05, 9), block("grass_block", {"snowy": "false"}))), when(near("wl:cracks", .45, 9), block("gravel")), block("coarse_dirt"))),
            when(floor(True), seq(when(biome("dunes"), block("sandstone")), block("dirt"))))
        s = read("noise_settings/overworld"); s["sea_level"] = SEA
        if new: put("minecraft/worldgen/material_rule/overworld/surface", surface)
        else:
            hit = [r for r in s["surface_rule"]["sequence"] if r.get("if_true", {}).get("type") == "minecraft:above_preliminary_surface"]; assert len(hit) == 1; hit[0]["then_run"] = surface
        put("minecraft/worldgen/noise_settings/overworld", s)
        # ---- dead trees
        F = "feature" if new else "configured_feature"; conf = lambda d: d if new else d["config"]
        d = read(F + "/oak"); c = conf(d); c["foliage_provider"] = {"id": "minecraft:air"} if new else {"type": "minecraft:simple_state_provider", "state": st("air")}; c["trunk_placer"] = {"type": "minecraft:forking_trunk_placer", "base_height": 4, "height_rand_a": 2, "height_rand_b": 2}; put(f"wl/worldgen/{F}/dead_tree", d)
        d = read(F + "/fallen_oak_tree"); conf(d).update(log_decorators=[], stump_decorators=[]); put(f"wl/worldgen/{F}/fallen_tree", d)
        d = read(F + "/forest_rock"); conf(d)["state"] = st("cobblestone"); put(f"wl/worldgen/{F}/rock", d)
        def placed(name, src, feature, chance):
            d = read("placed_feature/" + src); d["feature"] = feature; d["placement"] = [{"type": "minecraft:rarity_filter", "chance": chance}] + [p for p in d["placement"] if p["type"] not in ("minecraft:rarity_filter",) and not (p["type"] == "minecraft:count" and src != "patch_dry_grass_badlands")]; put(f"wl/worldgen/placed_feature/{name}", d)
        placed("dead_trees", "trees_plains", "wl:dead_tree", 2); placed("few_dead_trees", "trees_plains", "wl:dead_tree", 9); placed("fallen_trees", "trees_plains", "wl:fallen_tree", 9); placed("rocks", "forest_rock", "wl:rock", 14); placed("dry_grass", "patch_dry_grass_badlands", "minecraft:dry_grass", 2)
        # ---- titanium, deep down
        X = nuclear.VEIN; src = read(F + "/ore_iron_small"); c = conf(src); c["size"] = X["size"]; c["targets"] = [{**q, "state": st("deepslate_emerald_ore")} for q in c["targets"] if "deepslate_iron_ore" in json.dumps(q)]; assert c["targets"]; put(f"wl/worldgen/{F}/titanium", src)
        put("wl/worldgen/placed_feature/titanium", {"feature": "wl:titanium", "placement": [{"type": "minecraft:count", "count": X["count"]}, {"type": "minecraft:in_square"}, {"type": "minecraft:height_range", "height": {"type": "minecraft:uniform", "min_inclusive": {"absolute": X["low"]}, "max_inclusive": {"absolute": X["high"]}}}, {"type": "minecraft:biome"}]})
        # ---- biomes
        for name, (_, sky, fog, grass, animals) in BIOMES.items():
            d = read("biome/desert"); d["has_precipitation"] = False; d["temperature"] = 1.2; d["downfall"] = 0.0
            d["effects"] = {"water_color": "#5d6b46", "grass_color": grass, "foliage_color": "#8a7440"}
            d["attributes"].update({"minecraft:visual/sky_color": sky, "minecraft:visual/fog_color": fog, "minecraft:visual/ambient_particles": [{"particle": {"type": "minecraft:ash" if name == "ash" else "minecraft:white_ash"}, "probability": .006 if name == "ash" else .0015}]})
            veg = {"wastes": ["wl:dry_grass", "minecraft:patch_dead_bush_2", "wl:few_dead_trees", "wl:fallen_trees", "wl:rocks"], "dunes": ["wl:dry_grass", "minecraft:patch_dead_bush_2", "wl:rocks"], "ash": ["minecraft:patch_dead_bush_2", "wl:dead_trees", "wl:fallen_trees", "wl:rocks"]}[name]
            order = ["minecraft:patch_dead_bush_2", "wl:dry_grass", "wl:dead_trees", "wl:few_dead_trees", "wl:fallen_trees", "wl:rocks"]
            d["features"] = [[q for q in x if q not in ("minecraft:lake_lava_surface", "minecraft:desert_well")] for x in d["features"]]; d["features"][6] = [*d["features"][6], "wl:titanium"]; d["features"][9] = ["minecraft:glow_lichen"] + [q for q in order if q in veg]
            zombie = [("husk", 100, 2, 4)] if name == "dunes" else [("zombie", 100, 2, 4)]
            mobs = {"monster": zombie + [("spider", 8, 1, 2), ("skeleton", 8, 1, 2), ("creeper", 5, 1, 1)], "creature": [(m, n, 2, 3) for m, n in zip(("cow", "pig", "sheep", "chicken"), animals) if n] + [("rabbit", 3, 1, 2)], "ambient": [("bat", 10, 2, 4)]}
            if new: d["attributes"]["minecraft:gameplay/natural_mob_spawns"] = {"argument": {"spawn_costs": {}, "spawns_by_category": {c: [{"type": "minecraft:" + m, "weight": n, "count": {"type": "minecraft:uniform", "min_inclusive": lo, "max_inclusive": hi}} for m, n, lo, hi in x] for c, x in mobs.items()}}, "modifier": "overlay"}
            else: d["spawners"] = {c: [{"type": "minecraft:" + m, "weight": n, "minCount": lo, "maxCount": hi} for m, n, lo, hi in x] for c, x in mobs.items()}; d["spawn_costs"] = {}
            put(f"wl/worldgen/biome/{name}", d)
        # ---- containers
        def entry(k, weight, lo, hi):
            s = {"id": k} if ":" in k else stack(k); f = "type" if new else "function"; m = ([{f: "minecraft:set_components", "components": s["components"]}] if "components" in s else []) + ([{f: "minecraft:set_count", "count": {"type": "minecraft:uniform", "min": lo, "max": hi}}] if hi > 1 else [])
            return {"type": "minecraft:item", "name": s["id"], "weight": weight, **({"modifier" if new else "functions": m} if m else {})}
        for k, items in {**W.LOOT, **P.LOOT}.items(): put(f"wl/loot_table/cache/{k}", {"type": "minecraft:chest", "pools": [{"rolls": {"type": "minecraft:uniform", "min": {**W.ROLLS, **P.ROLLS}[k][0], "max": {**W.ROLLS, **P.ROLLS}[k][1]}, "entries": [entry(*i) for i in items]}]})
        if not new: first_version = data_version

    # ------------------------------------------------------------ the same for all versions, except the structure files. The game can update older ones by itself, but
    # 26.4.1 does it while it makes the world, sometimes trips over itself there ("Recursive update") and never finishes the world. So each format gets its own files
    any_ = [-1, 1]; at = lambda t=any_, hum=any_, depth=0: {"temperature": list(t), "humidity": hum, "continentalness": any_, "erosion": any_, "weirdness": any_, "depth": depth, "offset": 0}
    w(DP, "data/minecraft/dimension/overworld.json", {"type": "minecraft:overworld", "generator": {"type": "minecraft:noise", "settings": "minecraft:overworld", "biome_source": {"type": "minecraft:multi_noise", "biomes":
        [{"biome": "wl:" + n, "parameters": at(d[0], depth=q)} for n, d in BIOMES.items() for q in (0, 1)] + [{"biome": "minecraft:lush_caves", "parameters": at(hum=[.7, 1], depth=[.2, .9])}, {"biome": "minecraft:dripstone_caves", "parameters": at(hum=[-1, -.7], depth=[.2, .9])}]}}})
    tag = {"values": ["wl:" + n for n in BIOMES]}
    for t in ("wl/tags/worldgen/biome/wasteland", "minecraft/tags/worldgen/biome/is_overworld", "minecraft/tags/worldgen/biome/has_structure/mineshaft"): w(DP, f"data/{t}.json", tag)
    rnd = random.Random(5)
    def spots(k):
        if k.startswith("loot:"): k = k[5:]; return {"id": "minecraft:marker", "Tags": ["wl.cache", "wl.oil" if k == "oil" else "wl.normal"], "data": {"table": "wl:cache/" + k}}
        if k == "haven": return {"id": "minecraft:marker", "Tags": ["wl.haven"]}
        if k in W.POSTS: return {"id": "minecraft:marker", "Tags": ["wl.post", "wl.w_" + k]}
        if k in W.FIXED: return {"id": "minecraft:marker", "Tags": ["wl.put", "wl.k_" + k]}
        if k == "rad": return {"id": "minecraft:marker", "Tags": ["wl.rad"]}
        if k == "sleeper": return {"id": "minecraft:zombie", "Tags": ["wl.nap"], "PersistenceRequired": True}
        if k in W.LUCKY: return {"id": "minecraft:marker", "Tags": ["wl.put_car", "wl.lucky", "wl.k_" + k], "data": {"hp": rnd.randint(*W.WRECK_HP), "fuel": rnd.randint(*W.WRECK_FUEL) * 1000}}
        if k == "zombie": return {"id": "minecraft:zombie", "PersistenceRequired": True}
        return {"id": "minecraft:marker", "Tags": ["wl.put_car", "wl.k_" + k], "data": {"hp": rnd.randint(*W.WRECK_HP), "fuel": rnd.randint(*W.WRECK_FUEL) * 1000}}
    for pool, pieces in W.POOLS.items():
        w(DP, f"data/wl/worldgen/template_pool/{pool}.json", {"fallback": f"wl:{W.FALLBACK[pool]}" if pool in W.FALLBACK else "minecraft:empty", "elements": [{"weight": n, "element": {"element_type": "minecraft:single_pool_element", "location": f"wl:{k}", "processors": {"processors": []}, "projection": "terrain_matching" if W.follows(k) else "rigid"}} for k, (n, _) in pieces.items()]})
    def both(k, piece):
        rnd.seed(k); state = rnd.getstate(); out = []
        for ver, new in ((first_version, False), (data_version, True)): rnd.setstate(state); out.append(W.java_nbt(piece, ver, spots, new))
        return out
    for k, data in sorted(W.every(both).items()):
        for root, d in zip(("", OV + "/"), data): p = os.path.join(DP, f"{root}data/wl/structure/{k}.nbt"); os.makedirs(os.path.dirname(p), exist_ok=True); open(p, "wb").write(d)
    for k, (pool, depth, reach, height, land, _) in W.STRUCTURES.items():
        w(DP, f"data/wl/worldgen/structure/{k}.json", {"type": "minecraft:jigsaw", "biomes": "#wl:wasteland", "step": "raw_generation" if k == "scraps" else "surface_structures", "spawn_overrides": {}, "terrain_adaptation": land, "start_pool": f"wl:{pool}", "size": depth, "start_height": {"absolute": height}, "project_start_to_heightmap": "WORLD_SURFACE_WG", "max_distance_from_center": reach, "use_expansion_hack": False, "liquid_settings": "ignore_waterlogging"})
    for k, (spacing, gap, salt, names) in W.SETS.items(): w(DP, f"data/wl/worldgen/structure_set/{k}.json", {"placement": {"type": "minecraft:random_spread", "spacing": spacing, "separation": gap, "salt": salt}, "structures": [{"structure": f"wl:{n}", "weight": W.STRUCTURES[n][5]} for n in names]})

    # ------------------------------------------------------------ containers fill up again, an hour after they were opened and with nobody around
    fn("world/load", f"scoreboard players add #world {V} 0\nscoreboard players set #14 {V} 14")
    fn("world/tick", f"scoreboard players add #world {V} 1\nexecute if score #world {V} matches 100.. run function wl:world/look")
    fn("world/look", f"scoreboard players set #world {V} 0\nexecute store result score #now {V} run time query gametime\nexecute as @e[type=minecraft:marker,tag=wl.cache] at @s run function wl:world/cache")
    fn("world/cache", f"""
    execute unless block ~ ~ ~ minecraft:barrel run return run kill @s
    # nobody has looked inside yet
    execute if data block ~ ~ ~ LootTable run return 0
    execute unless data entity @s data.at run return run execute store result entity @s data.at int 1 run scoreboard players get #now {V}
    execute store result score #at {V} run data get entity @s data.at
    scoreboard players operation #age {V} = #now {V}
    scoreboard players operation #age {V} -= #at {V}
    execute if entity @s[tag=wl.normal] if score #age {V} matches ..{W.RESTOCK['normal'] - 1} run return 0
    execute if entity @s[tag=wl.oil] if score #age {V} matches ..{W.RESTOCK['oil'] - 1} run return 0
    execute if entity @a[distance=..24] run return 0
    data remove entity @s data.at
    execute store result score #n {V} run data get block ~ ~ ~ Items
    # a loot table in the container would wipe what somebody left inside, so then the new things are added
    execute if score #n {V} matches 0 run return run data modify block ~ ~ ~ LootTable set from entity @s data.table
    execute if score #n {V} < #14 {V} run function wl:world/add with entity @s data
    """)
    fn("world/add", "$loot insert ~ ~ ~ loot $(table)")
    for root, key in (("", "loot_table"), (OV + "/", "loot_tables")): w(DP, root + "data/wl/advancement/looted.json", {"criteria": {k: {"trigger": "minecraft:player_generates_container_loot", "conditions": {key: f"wl:cache/{k}"}} for k in W.LOOT}, "requirements": [list(W.LOOT)], "rewards": {"function": "wl:world/looted"}})
    fn("world/looted", f"advancement revoke @s only wl:looted\nscoreboard players set #xp {V} {XP['loot']}\nfunction wl:skill/gain_scavenging")
