"""Bedrock zombie dogs and birds: two mobs of their own. When they come is in scripts/beasts.js. Called by build_bedrock.py."""
from beasts import *
import beasts

def build(B):
    w, BP, RP = (B[k] for k in ("w", "BP", "RP")); EF = "1.21.0"; player = {"test": "is_family", "subject": "other", "value": "player"}
    hates = lambda far, **k: {"minecraft:behavior.nearest_attackable_target": {"priority": 2, "must_see": False, "reselect_targets": True, "scan_interval": 10, "within_radius": float(far), "entity_types": [{"filters": player, "max_dist": far}], **k}, "minecraft:follow_range": {"value": far, "max": far}}
    both = lambda k: {"minecraft:nameable": {}, "minecraft:physics": {}, "minecraft:pushable": {"is_pushable": True, "is_pushable_by_piston": True}, "minecraft:breathable": {"total_supply": 15, "suffocate_time": 0, "breathes_air": True, "breathes_water": True}, "minecraft:despawn": {"despawn_from_distance": {}}, "minecraft:conditional_bandwidth_optimization": {},
        "minecraft:health": {"value": BEASTS[k]["hp"], "max": BEASTS[k]["hp"]}, "minecraft:attack": {"damage": BEASTS[k]["damage"]}, "minecraft:movement": {"value": BEASTS[k]["speed"]}, "minecraft:experience_reward": {"on_death": "query.last_hit_by_player ? 4 : 0"}, "minecraft:loot": {"table": "loot_tables/wl/empty.json"},
        "minecraft:hurt_on_condition": {"damage_conditions": [{"filters": {"test": "in_lava", "subject": "self", "operator": "==", "value": True}, "cause": "lava", "damage_per_tick": 4}]}, "minecraft:type_family": {"family": ["wl_beast", "undead", "monster", "mob"]}}
    parts = {
        "dog": {**both("dog"), **hates(WILD["sees"]), "minecraft:collision_box": {"width": .6, "height": .8}, "minecraft:movement.basic": {}, "minecraft:jump.static": {}, "minecraft:navigation.walk": {"can_path_over_water": True, "avoid_damage_blocks": True}, "minecraft:behavior.float": {"priority": 0}, "minecraft:behavior.hurt_by_target": {"priority": 1, "alert_same_type": True},
            "minecraft:behavior.leap_at_target": {"priority": 3, "yd": .4, "must_be_on_ground": True}, "minecraft:behavior.melee_box_attack": {"priority": 4, "speed_multiplier": 1.0, "track_target": True}, "minecraft:behavior.random_stroll": {"priority": 6, "speed_multiplier": .6}, "minecraft:behavior.random_look_around": {"priority": 8}},
        # flies like the game's own phantom: circles high up, then dives. It does not mind the sun
        "bird": {**both("bird"), **hates(64, target_search_height=80, scan_interval=20, must_see_forget_duration=.5, priority=1), "minecraft:collision_box": {"width": .9, "height": .6}, "minecraft:physics": {"has_gravity": False}, "minecraft:movement.glide": {"start_speed": .1, "speed_when_turning": .2},
            "minecraft:behavior.swoop_attack": {"priority": 2, "damage_reach": .4, "delay_range": [5.0, 10.0]}, "minecraft:behavior.circle_around_anchor": {"priority": 3, "radius_change": 1.0, "radius_adjustment_chance": .004, "height_adjustment_chance": .002857, "goal_radius": 1.0, "angle_change": 15.0, "radius_range": [5.0, 15.0], "height_offset_range": [-4.0, 5.0], "height_above_target_range": [10.0, 18.0]}}}
    for k, c in parts.items(): w(BP, f"entities/{k}.json", {"format_version": EF, "minecraft:entity": {"description": {"identifier": f"wl:{k}", "is_spawnable": True, "is_summonable": True}, "components": c}})
    # ---- what they look like
    cube = lambda o, s, u: {"origin": o, "size": s, "uv": u}
    dogs = [("head", [0, 10.5, -7], [cube([-3, 7.5, -9], [6, 6, 4], [0, 0]), cube([-3, 13.5, -7], [2, 2, 1], [16, 14]), cube([1, 13.5, -7], [2, 2, 1], [16, 14]), cube([-1.5, 7.52, -12], [3, 3, 4], [0, 10])], None), ("body", [0, 10, 2], [cube([-3, 3, -1], [6, 9, 6], [18, 14])], [90, 0, 0]), ("mane", [0, 10, -3], [cube([-4, 7, -6], [8, 6, 7], [21, 0])], [90, 0, 0]),
            *[(f"leg{i}", [x, 8, z], [cube([x - 1, 0, z - 1], [2, 8, 2], [0, 18])], None) for i, (x, z) in enumerate(((-1.5, 7), (1.5, 7), (-1.5, -4), (1.5, -4)))], ("tail", [0, 12, 8], [cube([-1, 4, 7], [2, 8, 2], [9, 18])], [55, 0, 0])]
    geo = lambda id, tw, th, bones: {"description": {"identifier": id, "texture_width": tw, "texture_height": th, "visible_bounds_width": 4, "visible_bounds_height": 3, "visible_bounds_offset": [0, .5, 0]}, "bones": bones}
    def boxes(bs, mirror=1):
        out = []
        for a, b, c in bs:
            x = sorted((a[0] * mirror, b[0] * mirror)); s = [x[1] - x[0], b[1] - a[1], b[2] - a[2]]; f = lambda n: {"uv": list(swatch(c)), "uv_size": [min(8, max(1, n)), 8]}
            out.append({"origin": [round(x[0], 2), round(a[1] + 5, 2), round(a[2], 2)], "size": [round(q, 2) for q in s], "uv": {q: f(s[2] if q in ("east", "west") else s[0]) for q in ("north", "south", "east", "west", "up", "down")}})
        return out
    hinge = lambda m: [HINGE[0] * m, HINGE[1] + 5, HINGE[2]]
    birds = [{"name": "all", "pivot": [0, 5, 0]}, {"name": "body", "parent": "all", "pivot": [0, 5, 0], "cubes": boxes(BODY)}, *[{"name": n, "parent": "all", "pivot": hinge(m), "cubes": boxes(WING, m)} for n, m in (("right", -1), ("left", 1))]]
    w(RP, "models/entity/wl_beasts.geo.json", {"format_version": "1.12.0", "minecraft:geometry": [geo("geometry.wl_dog", 64, 32, [{"name": n, "pivot": p, "cubes": c, **({"bind_pose_rotation": q} if q else {})} for n, p, c, q in dogs]), geo("geometry.wl_bird", 32, 32, birds)]})
    step = lambda s: f"{s}math.cos(query.modified_distance_moved * 38.17) * 70 * math.min(query.modified_move_speed, 1.0)"
    flap = "math.sin(query.life_time * 620 + 40) * 34"
    w(RP, "animations/wl_beasts.animation.json", {"format_version": "1.8.0", "animations": {
        "animation.wl_dog.walk": {"loop": True, "bones": {"leg0": {"rotation": [step(""), 0, 0]}, "leg1": {"rotation": [step("-"), 0, 0]}, "leg2": {"rotation": [step("-"), 0, 0]}, "leg3": {"rotation": [step(""), 0, 0]}}},
        "animation.wl_dog.look": {"loop": True, "bones": {"head": {"rotation": ["query.target_x_rotation", "query.target_y_rotation", 0]}, "tail": {"rotation": [0, "math.sin(query.life_time * 300) * 12", 0]}}},
        "animation.wl_bird.fly": {"loop": True, "bones": {"all": {"rotation": ["query.target_x_rotation * 0.5", 0, 0], "scale": SIZE}, "right": {"rotation": [0, 0, flap]}, "left": {"rotation": [0, 0, "-" + flap]}}}}})
    looks = {"dog": (beasts.dog(), {"walk": "animation.wl_dog.walk", "look": "animation.wl_dog.look"}, ("#5c604e", "#ec3c28")), "bird": (feathers(), {"fly": "animation.wl_bird.fly"}, ("#4a4e42", "#c4964a"))}
    for k, (im, moves, egg) in looks.items():
        w(RP, f"textures/entity/wl/{k}.png", im)
        w(RP, f"entity/{k}.entity.json", {"format_version": "1.10.0", "minecraft:client_entity": {"description": {"identifier": f"wl:{k}", "materials": {"default": "entity_alphatest"}, "textures": {"default": f"textures/entity/wl/{k}"}, "geometry": {"default": f"geometry.wl_{k}"}, "animations": moves, "scripts": {"animate": list(moves)}, "render_controllers": ["controller.render.wl_simple"], "spawn_egg": {"base_color": egg[0], "overlay_color": egg[1]}}}})
    voice = lambda s, **e: {"volume": 1, "pitch": [.6, .75], "events": {a: s + b for a, b in e.items()}}
    w(RP, "sounds.json", {"entity_sounds": {"entities": {"wl:dog": voice("mob.wolf.", ambient="mad.growl", hurt="mad.hurt", death="mad.death"), "wl:bird": voice("mob.phantom.", ambient="idle", attack="bite", death="death", hurt="hurt", flap="flap")}}})
    own = lambda k: "wl:" + k if k in B["ITEMS"] else "minecraft:" + k
    return dict(lang=[f"entity.wl:{k}.name={m['name']}\nitem.spawn_egg.entity.wl:{k}.name=Spawn {m['name']}" for k, m in BEASTS.items()],
        cfg=dict(BEASTS={f"wl:{k}": {**m, "loot": [dict(item=own(i), chance=c / 100, min=a, max=b) for i, c, a, b in m["loot"]]} for k, m in BEASTS.items()}, WILD=WILD))
