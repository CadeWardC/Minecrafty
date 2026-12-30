"""Bedrock zombies, barricades, traps and turrets. Called by build_bedrock.py, which passes its helpers."""
import json
from PIL import Image
import undead as U
import guns as G_
import foes as F
import gear as GEAR
from undead import MOBS, DEVICES
ALL = {**MOBS, **{k: dict(name=b["name"], weight=0, loot=[], **{q: b[q] for q in ("hp", "speed", "damage", "scale", "dig")}) for k, b in F.BOSSES.items()}}

def build(B):
    w, BP, RP, FMT, cube, guns, os = (B[k] for k in ("w", "BP", "RP", "FMT", "cube", "guns", "os"))
    EF = "1.21.0"
    player = {"test": "is_family", "subject": "other", "value": "player"}
    # ---------------------------------------------------------------- zombies
    paint = lambda k: F.boss_skin(k, U.faces) if k in F.BOSSES else U.skin(k)
    def asleep(k):
        """A sleepwalker starts without anything that looks for people, and gets it when it wakes."""
        p = os.path.join(BP, f"entities/{k}.json"); e = json.load(open(p, encoding="utf8")); q = e["minecraft:entity"]
        q["component_groups"]["wl:asleep"] = {"minecraft:variant": {"value": 1}}; q["components"].pop("minecraft:behavior.look_at_player")
        q["events"]["minecraft:entity_spawned"] = {"add": {"component_groups": ["wl:asleep"]}}; q["events"]["wl:wake"] = {"remove": {"component_groups": ["wl:asleep"]}, "add": {"component_groups": ["wl:calm"]}}
        w(BP, f"entities/{k}.json", e)
    for k, m in ALL.items():
        s = m["scale"]; boss = k in F.BOSSES; big = boss or k == "tank"; R = F.RANK
        # a quiet player has the tag wl.quiet and one of wl.q1 to wl.q10, each 5% closer
        tagged = lambda t, yes=True: {"test": "has_tag", "subject": "other", "operator": "==" if yes else "!=", "value": t}
        def prey(reach): return [{"filters": {"all_of": [player, tagged("wl.quiet", False)]}, "max_dist": reach}] + [{"filters": {"all_of": [player, tagged(f"wl.q{i}")]}, "max_dist": round(reach * (1 - .05 * i), 1)} for i in range(1, 11)]
        def hunt(sees, reach): return {"minecraft:behavior.nearest_attackable_target": {"priority": 2, "must_see": sees, "reselect_targets": True, "within_radius": float(reach), "must_see_forget_duration": 15.0, "entity_types": (prey(reach) if sees else [{"filters": player, "max_dist": reach}]) + [{"filters": {"test": "is_family", "subject": "other", "value": "wl_survivor"}, "max_dist": min(reach, 14)}] + ([] if sees else [{"filters": {"test": "is_family", "subject": "other", "value": "wl_turret"}, "max_dist": 6}])},
                                       "minecraft:follow_range": {"value": reach, "max": reach}, **({"minecraft:behavior.float": {"priority": 0}} if sees else {})}      # after somebody it swims by itself, see rope.js
        # a beeping pipe bomb is the only thing it wants
        far = float(GEAR.BOMBS["pipe_bomb"]["lure"] + 4); lured = {"minecraft:behavior.float": {"priority": 0}, "minecraft:behavior.nearest_attackable_target": {"priority": 0, "must_see": False, "reselect_targets": True, "within_radius": far, "entity_types": [{"filters": {"test": "is_family", "subject": "other", "value": "wl_lure"}, "max_dist": far}]}, "minecraft:follow_range": {"value": far, "max": far}}
        moods = ["wl:calm", "wl:calm_night", "wl:hunting", "wl:lured"]; mood = lambda g: {"remove": {"component_groups": [x for x in moods if x != g]}, "add": {"component_groups": [g]}}
        w(BP, f"entities/{k}.json", {"format_version": EF, "minecraft:entity": {"description": {"identifier": f"wl:{k}", "is_spawnable": True, "is_summonable": True},
            "component_groups": {"wl:stay": {"minecraft:persistent": {}}, "wl:calm": hunt(True, U.NIGHT["sight"][0]), "wl:calm_night": hunt(True, U.NIGHT["sight"][1]), "wl:hunting": hunt(False, 64), "wl:lured": lured, **({**{f"wl:hp{i}": {"minecraft:health": {"value": round(m["hp"] * (1 + R["hp"] * i / 100)), "max": round(m["hp"] * (1 + R["hp"] * i / 100))}} for i in range(R["most"] + 1)}, **{f"wl:dmg{i}": {"minecraft:attack": {"damage": round(m["damage"] * (1 + R["damage"] * i / 100))}} for i in range(R["top"] + 1)}} if boss else {})},
            "components": {"minecraft:type_family": {"family": [*(["wl_boss"] if boss else []), "wl_undead", "zombie", "undead", "monster", "mob"]}, "minecraft:nameable": {}, "minecraft:collision_box": {"width": .6, "height": 1.9}, "minecraft:scale": {"value": s},
                "minecraft:health": {"value": m["hp"], "max": m["hp"]}, "minecraft:attack": {"damage": m["damage"]}, "minecraft:movement": {"value": m["speed"]}, "minecraft:movement.basic": {}, "minecraft:jump.static": {}, "minecraft:navigation.walk": {"can_pass_doors": True, "can_walk": True, "avoid_water": True},
                "minecraft:physics": {}, "minecraft:pushable": {"is_pushable": True, "is_pushable_by_piston": True}, "minecraft:breathable": {"total_supply": 15, "suffocate_time": 0, "breathes_air": True, "breathes_water": True}, "minecraft:hurt_on_condition": {"damage_conditions": [{"filters": {"test": "in_lava", "subject": "self", "operator": "==", "value": True}, "cause": "lava", "damage_per_tick": 4}]},
                "minecraft:despawn": {"despawn_from_distance": {}}, "minecraft:experience_reward": {"on_death": f"query.last_hit_by_player ? {0 if boss else 25 if k == 'tank' else 5 if k == 'walker' else 8} : 0"}, "minecraft:loot": {"table": "loot_tables/wl/empty.json"},
                **({"minecraft:knockback_resistance": {"value": 1.0}, "minecraft:variable_max_auto_step": {"base_value": 1.1, "jump_prevented_value": .6}} if big else {}), **({"minecraft:boss": {"hud_range": 60, "name": m["name"], "should_darken_sky": False}, "minecraft:fire_immune": {}} if boss else {}),
                "minecraft:behavior.hurt_by_target": {"priority": 1}, "minecraft:behavior.melee_box_attack": {"priority": 3, "speed_multiplier": 1.0, "track_target": True}, "minecraft:behavior.random_stroll": {"priority": 6, "speed_multiplier": .8}, "minecraft:behavior.look_at_player": {"priority": 7, "look_distance": 8.0}, "minecraft:behavior.random_look_around": {"priority": 8}},
            "events": {"wl:stay": {"add": {"component_groups": ["wl:stay"]}}, "wl:leave": {"remove": {"component_groups": ["wl:stay"]}}, "minecraft:entity_spawned": {"add": {"component_groups": ["wl:calm"]}}, "wl:hunt": mood("wl:hunting"), "wl:lure": mood("wl:lured"), "wl:calm_down": mood("wl:calm"), "wl:calm_down_night": mood("wl:calm_night"), **({f"wl:{q}{i}": {"add": {"component_groups": [f"wl:{q}{i}"]}} for q, n in (("hp", R["most"]), ("dmg", R["top"])) for i in range(n + 1)} if boss else {})}}})
        if k == "sleeper": asleep(k)
        if not boss: w(BP, f"spawn_rules/{k}.json", {"format_version": "1.8.0", "minecraft:spawn_rules": {"description": {"identifier": f"wl:{k}", "population_control": "monster"}, "conditions": [{"minecraft:spawns_on_surface": {}, "minecraft:spawns_underground": {}, "minecraft:brightness_filter": {"min": 0, "max": 7, "adjust_for_weather": True}, "minecraft:difficulty_filter": {"min": "easy", "max": "hard"},
            "minecraft:weight": {"default": max(1, round(m["weight"] / 5))}, "minecraft:herd": {"min_size": 2 if k == "walker" else 1, "max_size": 4 if k == "walker" else 1}, "minecraft:density_limit": {"surface": 12 if k == "walker" else 2}, "minecraft:biome_filter": {"test": "has_biome_tag", "operator": "==", "value": "monster"}}]}})
        w(RP, f"entity/{k}.entity.json", {"format_version": "1.10.0", "minecraft:client_entity": {"description": {"identifier": f"wl:{k}", "materials": {"default": "entity_alphatest"}, "textures": {"default": f"textures/entity/wl/{k}"}, "geometry": {"default": f"geometry.wl_{k if k in ('bomber', 'tank', 'riot') else 'tank' if k in ('butcher', 'jugger', 'overlord') else 'bomber' if k == 'brood' else 'zombie'}"},
            "animations": {a: f"animation.wl_zombie.{a}" for a in ("look", "walk", "arms")}, "scripts": {"animate": ["look", "walk", "arms"]}, "render_controllers": ["controller.render.wl_simple"], "spawn_egg": {"base_color": "#%02x%02x%02x" % paint(k).getpixel((9, 9))[:3], "overlay_color": "#%02x%02x%02x" % paint(k).getpixel((22, 30))[:3]}}}})
        skin = paint(k)
        if k == "riot": skin.paste(U.textures()["riot"], (48, 0)); skin.paste(U.textures()["dark"], (32, 0))
        w(RP, f"textures/entity/wl/{k}.png", skin)
    w(BP, "spawn_rules/zombie.json", {"format_version": "1.8.0", "minecraft:spawn_rules": {"description": {"identifier": "minecraft:zombie", "population_control": "monster"}, "conditions": []}})    # ours take their place
    w(BP, "loot_tables/wl/empty.json", {"pools": []})
    w(RP, "render_controllers/wl.render_controllers.json", {"format_version": "1.8.0", "render_controllers": {"controller.render.wl_simple": {"geometry": "Geometry.default", "materials": [{"*": "Material.default"}], "textures": ["Texture.default"]}}})
    swing = "math.cos(query.modified_distance_moved * 38.17) * 57.3 * math.min(query.modified_move_speed, 1.0)"
    # Molang has no leading plus ("+ 3"), so plain numbers stay numbers. Three animations, so a mistake in one can't freeze the others
    arm = lambda s, tilt: [f"-80 {s} math.sin(query.life_time * 80) * 3 - math.sin(variable.attack_time * 180) * 45", 0, tilt]
    moves = {"look": {"head": ["query.target_x_rotation", "query.target_y_rotation", 0]}, "walk": {"rightLeg": [swing, 0, 0], "leftLeg": ["-" + swing, 0, 0]}, "arms": {"rightArm": arm("+", 3), "leftArm": arm("-", -3)}}
    w(RP, "animations/wl_zombie.animation.json", {"format_version": "1.8.0", "animations": {f"animation.wl_zombie.{a}": {"loop": True, "bones": {b: {"rotation": r} for b, r in bones.items()}} for a, bones in moves.items()}})
    def body(id, belly=0, arms=0, shield=0):
        c = lambda o, s, uv, **k: {"origin": o, "size": s, "uv": uv, **k}
        B_ = [{"name": "root", "pivot": [0, 0, 0]}, {"name": "body", "parent": "root", "pivot": [0, 24, 0], "cubes": [c([-4, 12, -2], [8, 12, 4], [16, 16])] + ([c([-4, 12.5, -5], [8, 9, 4], [16, 18], inflate=1)] if belly else [])}, {"name": "head", "parent": "root", "pivot": [0, 24, 0], "cubes": [c([-4, 24, -4], [8, 8, 8], [0, 0])]},
            {"name": "rightArm", "parent": "root", "pivot": [-5, 22, 0], "cubes": [c([-8, 12, -2], [4, 12, 4], [40, 16], inflate=arms)]}, {"name": "leftArm", "parent": "root", "pivot": [5, 22, 0], "cubes": [c([4, 12, -2], [4, 12, 4], [40, 16], inflate=arms, mirror=True)]},
            {"name": "rightLeg", "parent": "root", "pivot": [-1.9, 12, 0], "cubes": [c([-3.9, 0, -2], [4, 12, 4], [0, 16])]}, {"name": "leftLeg", "parent": "root", "pivot": [1.9, 12, 0], "cubes": [c([-.1, 0, -2], [4, 12, 4], [0, 16], mirror=True)]}]
        if shield:
            f = lambda u, w_, h_: {"uv": [u, 0], "uv_size": [w_, h_]}; side = lambda a, b, t: {"origin": [a[0] - 8, a[1] + 15, a[2] - 20.5], "size": [round(b[i] - a[i], 2) for i in range(3)], "uv": {q: f(48 if t == "riot" else 32, 16 if t == "riot" else 4, 16 if t == "riot" else 4) for q in ("north", "south", "east", "west", "up", "down")}}
            B_.append({"name": "shield", "parent": "root", "pivot": [0, 18, 0], "cubes": [side(*b) for b in U.RIOT_SHIELD]})
        return geo(id, 64, 32, B_)
    def geo(id, tw, th, bones): return {"description": {"identifier": id, "texture_width": tw, "texture_height": th, "visible_bounds_width": 4, "visible_bounds_height": 4, "visible_bounds_offset": [0, 1, 0]}, "bones": bones}
    w(RP, "models/entity/wl_zombie.geo.json", {"format_version": "1.12.0", "minecraft:geometry": [body("geometry.wl_zombie"), body("geometry.wl_bomber", belly=1), body("geometry.wl_tank", arms=1), body("geometry.wl_riot", shield=1)]})

    # ---------------------------------------------------------------- turret, flying things and acid: simple models on one texture sheet
    tex = {**U.textures()}; at = {n: (i % 4 * 16, i // 4 * 16) for i, n in enumerate(tex)}; sheet = Image.new("RGBA", (64, 64))
    for n, im in tex.items(): sheet.paste(im, at[n])
    for n, c, x in (("slime", (130, 210, 50), 0), ("rock", (120, 120, 124), 16), ("amber", (214, 140, 40), 32), ("olive", (104, 116, 66), 48)):
        import random; r = random.Random(3); at[n] = (x, 48)
        for i in range(256): v = r.randint(-16, 16); sheet.putpixel((x + i % 16, 48 + i // 16), tuple(max(0, min(255, q + v)) for q in c) + (255,))
    w(RP, "textures/entity/wl/parts.png", sheet)
    def boxes(bs):
        out = []
        for a, b, t in bs:
            s = [b[i] - a[i] for i in range(3)]; u, v = at[t]; f = lambda x, y: {"uv": [u, v], "uv_size": [min(16, max(1, x)), min(16, max(1, y))]}
            out.append({"origin": [a[0] - 8, a[1], a[2] - 8], "size": s, "uv": {"north": f(s[0], s[1]), "south": f(s[0], s[1]), "east": f(s[2], s[1]), "west": f(s[2], s[1]), "up": f(s[0], s[2]), "down": f(s[0], s[2])}})
        return out
    up = [((a[0], a[1] + 14, a[2]), (b[0], b[1] + 14, b[2]), t) for a, b, t in U.TURRET_HEAD]
    # an entity faces low z in its model, like the guns here do
    models = {"turret": [((1, 0, 1), (15, 14, 15), "crate")] + up, "spit": [((5, 0, 5), (11, 6, 11), "slime")], "rock": [((2, 0, 2), (14, 12, 14), "rock")], "pool": [((-24, .3, -24), (40, .8, 40), "slime"), ((-32, .2, -14), (48, .6, 30), "slime"), ((-14, .2, -32), (30, .6, 48), "slime")],
        "pipe_bomb_flying": [((6, 0, 3), (10, 4, 13), "dark"), ((5.5, .5, 3), (10.5, 3.5, 4), "shiny"), ((7.5, 2, 13), (8.5, 3, 15), "red")], "molotov_flying": [((5.5, 0, 5.5), (10.5, 6, 10.5), "amber"), ((7, 6, 7), (9, 10, 9), "amber"), ((7.3, 10, 7.3), (8.7, 12, 8.7), "red")], "missile_flying": [((6.6, 1, 2), (9.4, 3.8, 14), "olive"), ((7.1, 1.5, 0), (8.9, 3.3, 2), "red"), ((5.4, 1.9, 12), (10.6, 2.9, 15), "dark"), ((7.5, -.2, 12), (8.5, 5, 15), "dark")], "grenade_flying": [((6, 0, 5), (10, 4, 11), "olive"), ((6.5, .5, 4), (9.5, 3.5, 5), "shiny")]}
    w(RP, "models/entity/wl_parts.geo.json", {"format_version": "1.12.0", "minecraft:geometry": [geo(f"geometry.wl_{k}", 64, 64, [{"name": "all", "pivot": [0, 0, 0], "cubes": boxes(b)}]) for k, b in models.items()]})
    for k in models:
        w(RP, f"entity/{k}.entity.json", {"format_version": "1.10.0", "minecraft:client_entity": {"description": {"identifier": f"wl:{k}", "materials": {"default": "entity_alphatest"}, "textures": {"default": "textures/entity/wl/parts"}, "geometry": {"default": f"geometry.wl_{k}"}, "render_controllers": ["controller.render.wl_simple"]}}})
        if k == "turret": comp = {"minecraft:type_family": {"family": ["wl_turret", "inanimate"]}, "minecraft:collision_box": {"width": .9, "height": 1.5}, "minecraft:health": {"value": DEVICES[k]["hp"], "max": DEVICES[k]["hp"]}, "minecraft:physics": {}, "minecraft:pushable": {"is_pushable": False, "is_pushable_by_piston": False}, "minecraft:knockback_resistance": {"value": 1.0},
            "minecraft:persistent": {}, "minecraft:inventory": {"inventory_size": 27, "container_type": "minecart_chest", "private": False}, "minecraft:nameable": {}, "minecraft:loot": {"table": "loot_tables/wl/empty.json"}, "minecraft:damage_sensor": {"triggers": [{"on_damage": {"filters": {"test": "is_family", "subject": "other", "value": "player"}}, "deals_damage": "no"}, {"cause": "drowning", "deals_damage": "no"}]}}
        else: comp = {"minecraft:type_family": {"family": ["inanimate"] + (["wl_lure"] if k == "pipe_bomb_flying" else [])}, "minecraft:collision_box": {"width": .1, "height": .1}, "minecraft:health": {"value": 1000 if k == "pipe_bomb_flying" else 1, "max": 1000 if k == "pipe_bomb_flying" else 1}, "minecraft:physics": {"has_gravity": False, "has_collision": False}, "minecraft:pushable": {"is_pushable": False, "is_pushable_by_piston": False}, "minecraft:damage_sensor": {"triggers": [{"cause": "all", "deals_damage": "no"}]}}
        w(BP, f"entities/{k}.json", {"format_version": EF, "minecraft:entity": {"description": {"identifier": f"wl:{k}", "is_spawnable": False, "is_summonable": True}, "components": comp}})

    # ---------------------------------------------------------------- barricades and traps: real blocks
    texd = {}
    for n, im in U.textures().items(): w(RP, f"textures/blocks/wl/{n}.png", im); texd[f"wl_{n}"] = {"textures": f"textures/blocks/wl/{n}"}
    for k in ("barricade_wood", "barricade_steel"):
        for i, c in ((1, 3), (2, 5), (3, 8)): im = U.textures()[k]; cr = U.crack(c); im.paste(cr, (0, 0), cr); w(RP, f"textures/blocks/wl/{k}_{i}.png", im); texd[f"wl_{k}_{i}"] = {"textures": f"textures/blocks/wl/{k}_{i}"}
    blocks = {}
    for k, d in DEVICES.items():
        w(RP, f"textures/items/wl/{k}.png", U.icon(k))
        if k == "turret" or "power" in d: continue                             # machines are in bedrock_power.py
        blocks[f"wl:{k}"] = {"sound": "wood" if k == "barricade_wood" else "metal"}
        desc = {"identifier": f"wl:{k}", "menu_category": {"category": "items"}}; mat = lambda n: {"texture": f"wl_{n}", "render_method": "opaque"}
        c = {"minecraft:display_name": f"tile.wl:{k}.name", "minecraft:destructible_by_mining": {"seconds_to_destroy": .3 if d["floor"] else 1.5}, "minecraft:destructible_by_explosion": False if k == "wire" else {"explosion_resistance": 6}, "minecraft:map_color": "#6e6a62"}
        if d["floor"]:
            mats = list(dict.fromkeys(b[2] for b in U.SHAPES[k])); h = 13 if k == "wire" else 9 if k == "spikes" else 4
            c.update({"minecraft:geometry": f"geometry.wl_{k}", "minecraft:material_instances": {"*": mat(mats[0]), **{t: mat(t) for t in mats}}, "minecraft:collision_box": {"origin": [-8, 0, -8], "size": [16, 1, 16]}, "minecraft:selection_box": {"origin": [-8, 0, -8], "size": [16, h, 16]}, "minecraft:light_dampening": 0, "minecraft:placement_filter": {"conditions": [{"allowed_faces": ["up"]}]}, "minecraft:tick": {"interval_range": [15, 20], "looping": True}, "wl:trap": {}})
            w(RP, f"models/blocks/{k}.geo.json", {"format_version": "1.21.0", "minecraft:geometry": [{"description": {"identifier": f"geometry.wl_{k}", "texture_width": 16, "texture_height": 16, "visible_bounds_width": 2, "visible_bounds_height": 2.5, "visible_bounds_offset": [0, 0.75, 0]}, "bones": [{"name": "all", "pivot": [0, 0, 0], "cubes": [cube(*p) for p in U.SHAPES[k]]}]}]})
            w(BP, f"blocks/{k}.json", {"format_version": FMT, "minecraft:block": {"description": desc, "components": c}})
        else:
            desc["states"] = {"wl:hurt": {"values": {"min": 0, "max": 9}}}
            c.update({"minecraft:geometry": "minecraft:geometry.full_block", "minecraft:material_instances": {"*": mat(k)}, "wl:barricade": {}})
            w(BP, f"blocks/{k}.json", {"format_version": FMT, "minecraft:block": {"description": desc, "components": c, "permutations": [{"condition": f"q.block_state('wl:hurt') >= {lo} && q.block_state('wl:hurt') < {hi}", "components": {"minecraft:material_instances": {"*": mat(f"{k}_{i}")}}} for i, lo, hi in ((1, 3, 5), (2, 5, 8), (3, 8, 10))]}})
    w(BP, "items/turret.json", {"format_version": FMT, "minecraft:item": {"description": {"identifier": "wl:turret", "menu_category": {"category": "items"}}, "components": {"minecraft:icon": "wl_turret", "minecraft:display_name": {"value": "item.wl:turret"}, "minecraft:max_stack_size": 16, "wl:place_turret": {}}}})
    guns.write_sounds(os.path.join(RP, "sounds/wl"), U.sounds())
    lang = [f"entity.wl:{k}.name={m['name']}\nitem.spawn_egg.entity.wl:{k}.name=Spawn {m['name']}" for k, m in ALL.items()] + [f"tile.wl:{k}.name={d['name']}" for k, d in DEVICES.items() if k != "turret" and "power" not in d] + [f"item.wl:turret={DEVICES['turret']['name']}", f"entity.wl:turret.name={DEVICES['turret']['name']}: needs power and Pistol Ammo", "entity.wl:pipe_bomb_flying.name=Pipe Bomb", "entity.wl:molotov_flying.name=Molotov", "entity.wl:grenade_flying.name=Grenade", "entity.wl:missile_flying.name=Rocket", "entity.wl:pool.name=Acid", "entity.wl:spit.name=Acid", "entity.wl:rock.name=Rock"]
    loot = {k: [dict(item=(("wl:" if x in B["ITEMS"] else "minecraft:") + x), chance=c / 100, min=a, max=b) for x, c, a, b in m["loot"]] for k, m in ALL.items()}
    cfg = dict(MOBS={f"wl:{k}": {**{q: m[q] for q in ("weight", "dig", "speed")}, "loot": loot[k]} for k, m in ALL.items()}, DEVICES={f"wl:{k}": dict(name=d["name"], hp=d["hp"], floor=d["floor"]) for k, d in DEVICES.items()}, RULES=dict(night=U.NIGHT, day=U.DAY, spit=U.SPIT, rock=U.ROCK, blast=U.BLAST, scream=U.SCREAM, horde=U.HORDE, limit=U.LIMIT, chase=U.CHASE, tough=U.TOUGH, trap=U.TRAP, turret=U.TURRET, awake=U.AWAKE, rope=U.ROPE, swim=U.SWIM, shield=dict(U.SHIELD, time=G_.SPECIAL["shock"]["stun"])))
    return dict(terrain=texd, blocks=blocks, lang=lang, cfg=cfg, sounds={"scream": 48.0, "roar": 48.0, "horde": 64.0, "turret": 32.0, "alarm": 64.0})
