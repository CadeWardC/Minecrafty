"""Bedrock survivors, safe zones, traders, air drops and the hunter helicopter. Called by build_bedrock.py, which passes its helpers."""
import json, os
from PIL import Image
import cars as C, people as P, undead as U, world as W

def build(B):
    w, BP, RP = (B[k] for k in ("w", "BP", "RP")); EF = "1.21.0"
    P.check(B["TABS"])
    fam = lambda who, v, **k: {"test": "is_family", "subject": who, "value": v, **k}
    def entity(k, comps, **desc): w(BP, f"entities/{k}.json", {"format_version": EF, "minecraft:entity": {"description": {"identifier": f"wl:{k}", "is_spawnable": False, "is_summonable": True, **desc}, "components": comps}})
    def client(k, tex, geo, anims={}, mat="entity_alphatest"): w(RP, f"entity/{k}.entity.json", {"format_version": "1.10.0", "minecraft:client_entity": {"description": {"identifier": f"wl:{k}", "materials": {"default": mat}, "textures": {"default": f"textures/entity/wl/{tex}"}, "geometry": {"default": f"geometry.{geo}"}, "animations": anims, "scripts": {"animate": list(anims)}, "render_controllers": ["controller.render.wl_simple"]}}})
    unhurt = {"minecraft:damage_sensor": {"triggers": [{"cause": "all", "deals_damage": "no"}]}}
    still = {"minecraft:pushable": {"is_pushable": False, "is_pushable_by_piston": False}, "minecraft:knockback_resistance": {"value": 1.0}}
    body = {"minecraft:collision_box": {"width": .6, "height": 1.8}, "minecraft:physics": {}, "minecraft:nameable": {}, "minecraft:persistent": {}, "minecraft:breathable": {"total_supply": 15, "suffocate_time": 0, "breathes_air": True, "breathes_water": True}, "minecraft:loot": {"table": "loot_tables/wl/empty.json"},
            "minecraft:movement.basic": {}, "minecraft:jump.static": {}, "minecraft:navigation.walk": {"can_pass_doors": True, "can_walk": True, "avoid_water": True}, "minecraft:behavior.float": {"priority": 0}}
    look = {"minecraft:behavior.look_at_player": {"priority": 7, "look_distance": 10.0, "probability": 1.0}, "minecraft:behavior.random_look_around": {"priority": 8}}

    # ---------------------------------------------------------------- people
    for k in [*(f"trader_{t}" for t in P.TRADERS), "guard"]:
        entity(k, {**body, **look, **still, **unhurt, "minecraft:type_family": {"family": ["wl_trader", "inanimate"]}, "minecraft:health": {"value": 20, "max": 20}, "minecraft:movement": {"value": 0.0},
            **({} if k == "guard" else {"minecraft:interact": {"interactions": [{"on_interact": {"filters": fam("other", "player")}, "interact_text": "action.interact.wl_trader", "swing": True}]}})})
    R = P.RAIDER
    entity("raider", {**body, **look, "minecraft:type_family": {"family": ["wl_raider", "monster", "mob"]}, "minecraft:health": {"value": R["hp"], "max": R["hp"]}, "minecraft:movement": {"value": R["speed"]}, "minecraft:attack": {"damage": 3}, "minecraft:pushable": {"is_pushable": True, "is_pushable_by_piston": True}, "minecraft:follow_range": {"value": 32, "max": 32}, "minecraft:experience_reward": {"on_death": "query.last_hit_by_player ? 8 : 0"},
        "minecraft:damage_sensor": {"triggers": [{"on_damage": {"filters": {"any_of": [fam("other", "wl_raider"), fam("other", "wl_hunter")]}}, "deals_damage": "no"}]},       # they don't shoot each other
        "minecraft:shooter": {"def": "wl:bullet"}, "minecraft:behavior.hurt_by_target": {"priority": 1},
        "minecraft:behavior.nearest_attackable_target": {"priority": 2, "must_see": True, "reselect_targets": True, "within_radius": 30.0, "must_see_forget_duration": 10.0, "entity_types": [{"filters": fam("other", "player"), "max_dist": 30}, {"filters": fam("other", "wl_undead"), "max_dist": 12}]},
        "minecraft:behavior.ranged_attack": {"priority": 3, "speed_multiplier": 1.0, "attack_radius": float(R["range"]), "attack_interval_min": R["wait"][0] / 20, "attack_interval_max": R["wait"][1] / 20}, "minecraft:behavior.random_stroll": {"priority": 6, "speed_multiplier": .7}}, is_spawnable=True)
    entity("bullet", {"minecraft:type_family": {"family": ["wl_bullet", "inanimate"]}, "minecraft:collision_box": {"width": .15, "height": .15}, "minecraft:physics": {"has_gravity": False},
        "minecraft:projectile": {"on_hit": {"impact_damage": {"damage": R["damage"], "knockback": False, "semi_random_diff_damage": False, "destroy_on_hit": True}, "remove_on_hit": {}}, "power": 2.6, "gravity": .005, "inertia": 1, "liquid_inertia": .6, "uncertainty_base": 7, "uncertainty_multiplier": 0, "anchor": 1, "offset": [0, -.1, 0]}})
    # ---------------------------------------------------------------- the crate under its parachute, the hunter and its wreck
    prop = lambda lo, hi, d=0: {"type": "int", "range": [lo, hi], "default": d, "client_sync": True}; pose = {"wl:pitch": prop(-90, 90), "wl:roll": prop(-90, 90), "wl:on": prop(0, 1, 1)}
    thing = {"minecraft:type_family": {"family": ["wl_thing", "inanimate"]}, "minecraft:physics": {"has_gravity": False, "has_collision": False}, "minecraft:health": {"value": 1, "max": 1}, **still, **unhurt}
    entity("crate", {**thing, "minecraft:collision_box": {"width": .9, "height": .9}}); entity("wreck", {**thing, "minecraft:collision_box": {"width": 1, "height": 1}}, properties=pose)
    entity("hunter", {"minecraft:type_family": {"family": ["wl_hunter", "monster", "mob"]}, "minecraft:collision_box": {"width": 2.4, "height": 2.4}, "minecraft:health": {"value": P.HUNTER["hp"], "max": P.HUNTER["hp"]}, "minecraft:physics": {"has_gravity": False}, "minecraft:persistent": {}, "minecraft:fire_immune": {}, "minecraft:nameable": {}, **still, "minecraft:loot": {"table": "loot_tables/wl/empty.json"}, "minecraft:breathable": {"breathes_water": True}, "minecraft:movement": {"value": 0.0},
        "minecraft:damage_sensor": {"triggers": [{"on_damage": {"filters": fam("other", "wl_raider")}, "deals_damage": "no"}, *({"cause": c, "deals_damage": "no"} for c in ("fall", "suffocation", "contact"))]}}, properties=pose)

    # ---------------------------------------------------------------- how they look
    sheet = {"dark": (52, 54, 60), "metal": (120, 126, 136), "wood": (118, 76, 46)}
    for k in P.LOOK:
        im = Image.new("RGBA", (64, 64)); im.paste(P.skin(k), (0, 0))
        for i, c in enumerate(sheet.values()):
            for x in range(16):
                for y in range(16): im.putpixel((i * 16 + x, 32 + y), tuple(q + (6 if (x + y) % 3 else -6) for q in c) + (255,))
        w(RP, f"textures/entity/wl/{'trader_' if k in P.TRADERS else ''}{k}.png", im)
    c = lambda o, s, uv, **k: {"origin": o, "size": s, "uv": uv, **k}
    def painted(o, s, col): u = list(sheet).index(col) * 16; f = lambda a, b: {"uv": [u, 32], "uv_size": [max(1, min(16, a)), max(1, min(16, b))]}; return {"origin": o, "size": s, "uv": {"north": f(s[0], s[1]), "south": f(s[0], s[1]), "east": f(s[2], s[1]), "west": f(s[2], s[1]), "up": f(s[0], s[2]), "down": f(s[0], s[2])}}
    # the arm hangs down in the model, so the gun points down too and comes up together with it
    gun = [painted([-6.7, 2, -4], [1.4, 8, 2], "dark"), painted([-6.4, -4, -3.4], [.8, 6, .8], "metal"), painted([-6.6, 10, -4.2], [1.2, 5, 2.4], "wood"), painted([-6.5, 5, -2], [1, 2, 3.4], "metal"), painted([-6.3, 6, -4.8], [.6, 2, .8], "dark")]
    def person(id, armed): return {"description": {"identifier": id, "texture_width": 64, "texture_height": 64, "visible_bounds_width": 4, "visible_bounds_height": 4, "visible_bounds_offset": [0, 1, 0]}, "bones": [
        {"name": "root", "pivot": [0, 0, 0]}, {"name": "body", "parent": "root", "pivot": [0, 24, 0], "cubes": [c([-4, 12, -2], [8, 12, 4], [16, 16])]}, {"name": "head", "parent": "root", "pivot": [0, 24, 0], "cubes": [c([-4, 24, -4], [8, 8, 8], [0, 0])]},
        {"name": "rightArm", "parent": "root", "pivot": [-5, 22, 0], "cubes": [c([-8, 12, -2], [4, 12, 4], [40, 16])] + (gun if armed else [])}, {"name": "leftArm", "parent": "root", "pivot": [5, 22, 0], "cubes": [c([4, 12, -2], [4, 12, 4], [40, 16], mirror=True)]},
        {"name": "rightLeg", "parent": "root", "pivot": [-1.9, 12, 0], "cubes": [c([-3.9, 0, -2], [4, 12, 4], [0, 16])]}, {"name": "leftLeg", "parent": "root", "pivot": [1.9, 12, 0], "cubes": [c([-.1, 0, -2], [4, 12, 4], [0, 16], mirror=True)]}]}
    import random; r = random.Random(9); parts = {"crate": "crate", "red": "red", "white": "white", "steel": "steel"}; tex = Image.new("RGBA", (64, 64)); at = {}
    for i, (n, m) in enumerate(parts.items()): tex.paste(C.panel(m, 16, 16, "north", r), (i * 16, 0)); at[n] = i * 16
    w(RP, "textures/entity/wl/crate.png", tex)
    def box(o, s, m): f = lambda a, b: {"uv": [at[m], 0], "uv_size": [max(1, min(16, a)), max(1, min(16, b))]}; return {"origin": o, "size": s, "uv": {"north": f(s[0], s[1]), "south": f(s[0], s[1]), "east": f(s[2], s[1]), "west": f(s[2], s[1]), "up": f(s[0], s[2]), "down": f(s[0], s[2])}}
    crate = [box([-7, 0, -7], [14, 14, 14], "crate"), box([-7.4, 0, -1.5], [14.8, 14.4, 3], "steel"), box([-1.5, 0, -7.4], [3, 14.4, 14.8], "steel")]
    lines = [box([x, 14, z], [.6, 38, .6], "steel") for x in (-7, 6.4) for z in (-7, 6.4)]
    canopy = [box([-24 + i * 8, 48 + (0, 3, 5, 5, 3, 0)[i], -20], [8, 2, 40], "red" if i % 2 else "white") for i in range(6)]
    w(RP, "models/entity/wl_people.geo.json", {"format_version": "1.12.0", "minecraft:geometry": [person("geometry.wl_person", False), person("geometry.wl_gunman", True),
        {"description": {"identifier": "geometry.wl_crate", "texture_width": 64, "texture_height": 64, "visible_bounds_width": 5, "visible_bounds_height": 6, "visible_bounds_offset": [0, 2, 0]}, "bones": [{"name": "crate", "pivot": [0, 40, 0], "cubes": crate + lines + canopy}]}]})
    swing = lambda a: f"math.cos(query.modified_distance_moved * 38.17) * {a} * math.min(query.modified_move_speed, 1.0)"
    w(RP, "animations/wl_people.animation.json", {"format_version": "1.8.0", "animations": {k: {"loop": True, "bones": {b: {"rotation": q} for b, q in v.items()}} for k, v in {
        "animation.wl_people.look": {"head": ["query.target_x_rotation", "query.target_y_rotation", 0]}, "animation.wl_people.walk": {"rightLeg": [swing(57.3), 0, 0], "leftLeg": [swing(-57.3), 0, 0]},
        "animation.wl_people.idle": {"rightArm": [swing(-40), 0, "2 + math.sin(query.life_time * 90) * 2"], "leftArm": [swing(40), 0, "-2 - math.sin(query.life_time * 90) * 2"]},
        "animation.wl_people.aim": {"rightArm": ["query.target_x_rotation - 88 + math.sin(query.life_time * 90)", "query.target_y_rotation - 5", 0], "leftArm": ["query.target_x_rotation - 84 + math.sin(query.life_time * 90)", "query.target_y_rotation + 32", 0]},
        "animation.wl_people.sway": {"crate": ["math.sin(query.life_time * 100) * 6", 0, "math.cos(query.life_time * 80) * 6"]}}.items()}})
    act = lambda *q: {a: f"animation.wl_people.{a}" for a in q}
    for k in P.TRADERS: client(f"trader_{k}", f"trader_{k}", "wl_person", act("look", "walk", "idle"))
    for k in ("raider", "guard"): client(k, k, "wl_gunman", act("look", "walk", "aim"))
    client("crate", "crate", "wl_crate", act("sway"))
    client("bullet", "crate", "wl_shot"); p = os.path.join(RP, "models/entity/wl_people.geo.json"); j = json.load(open(p)); j["minecraft:geometry"].append({"description": {"identifier": "geometry.wl_shot", "texture_width": 64, "texture_height": 64, "visible_bounds_width": 1, "visible_bounds_height": 1, "visible_bounds_offset": [0, 0, 0]}, "bones": [{"name": "all", "pivot": [0, 0, 0], "cubes": [box([-.5, 0, -.5], [1, 1, 1], "white")]}]}); w(RP, "models/entity/wl_people.geo.json", j)
    im = C.paint("heli")[0].copy(); px = im.load()                              # the scout helicopter in black, with red where it is olive green
    for x in range(im.width):
        for y in range(im.height):
            a, b, d, o = px[x, y]
            if o: g = (a + b + d) / 3; px[x, y] = (int(min(255, g * .95 + 26)), int(g * .24), int(g * .22), o) if b > a > d and b - d > 18 else (int(g * .5), int(g * .5), int(g * .54), o)
    w(RP, "textures/entity/wl/hunter.png", im)
    for k in ("hunter", "wreck"): client(k, "hunter", "wl_heli", {"fly": "animation.wl_car.fly_heli"})

    own = lambda k: k if ":" in k else "wl:" + k; full = lambda k: ("minecraft:" if k in P.OTHER else "wl:") + k
    pic = lambda k: f"textures/{P.OTHER[k][1]}" if k in P.OTHER else f"textures/items/wl/{k}"; offer = lambda q: dict(item=q[0], n=q[1], price=q[2], icon=pic(q[0]))
    lang = [f"entity.wl:trader_{k}.name={t['name']}" for k, t in P.TRADERS.items()] + ["entity.wl:guard.name=Guard", f"entity.wl:raider.name={R['name']}", f"item.spawn_egg.entity.wl:raider.name=Spawn {R['name']}", "entity.wl:bullet.name=Bullet", "entity.wl:crate.name=Air Drop", f"entity.wl:hunter.name={P.HUNTER['name']}", "entity.wl:wreck.name=Wreck", "action.interact.wl_trader=Trade"]
    return dict(lang=lang, names={k: v[0] for k, v in P.OTHER.items()}, ids={k: [full(k)] for k in P.OTHER},
        loot={k: [[own(i), n, lo, hi] for i, n, lo, hi in v] for k, v in P.LOOT.items()},
        cfg=dict(TRADERS={f"wl:trader_{k}": dict(name=t["name"], hello=t["hello"], sells=[offer(q) for q in t["sells"]]) for k, t in P.TRADERS.items()}, BUYS=[offer(q) for q in P.BUYS], RAIDER=dict(loot=[dict(item=full(k), chance=q / 100, min=lo, max=hi) for k, q, lo, hi in R["loot"]]), DROP=P.DROP, HUNTER=P.HUNTER, SAFE=P.SAFE))
