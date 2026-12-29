"""Bedrock survivors, safe zones, traders, air drops and the hunter helicopter. Called by build_bedrock.py, which passes its helpers."""
import json, os
from PIL import Image
import cars as C, foes as F, people as P, undead as U, world as W

def build(B):
    w, BP, RP = (B[k] for k in ("w", "BP", "RP")); EF = "1.21.0"
    P.check(B["TABS"])
    fam = lambda who, v, **k: {"test": "is_family", "subject": who, "value": v, **k}
    def entity(k, comps, events=None, component_groups=None, **desc): w(BP, f"entities/{k}.json", {"format_version": EF, "minecraft:entity": {"description": {"identifier": f"wl:{k}", "is_spawnable": False, "is_summonable": True, **desc}, **({"component_groups": component_groups} if component_groups else {}), "components": comps, **({"events": events} if events else {})}})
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
        ALLOWED = lambda soft: {"minecraft:damage_sensor": {"triggers": [{"on_damage": {"filters": {"any_of": [fam("other", "wl_raider"), fam("other", "wl_hunter"), fam("other", "wl_boss")]}}, "deals_damage": "no"}, *([{"cause": "entity_attack", "damage_multiplier": round(1 - soft, 2)}] if soft else [])]}}       # they don't shoot each other
    FOE = {k: (r, None if "melee" in r else "slug" if k == "warlord" else "bullet") for k, r in F.BANDITS.items()}
    for kind, (R, shot) in {"raider": (P.RAIDER, "bullet"), "heavy": (P.HEAVY, "slug"), **FOE}.items(): entity(kind, {**body, **look, "minecraft:type_family": {"family": ["wl_raider", "monster", "mob"]}, "minecraft:health": {"value": R["hp"], "max": R["hp"]}, "minecraft:movement": {"value": R["speed"]}, "minecraft:attack": {"damage": 3 if shot else R["damage"]}, "minecraft:pushable": {"is_pushable": True, "is_pushable_by_piston": True}, "minecraft:follow_range": {"value": 32, "max": 32}, "minecraft:experience_reward": {"on_death": "query.last_hit_by_player ? 8 : 0"},
        **ALLOWED(R.get("tough", 0)), **({"minecraft:shooter": {"def": f"wl:{shot}"}} if shot else {}), "minecraft:knockback_resistance": {"value": float(R.get("knock", .7 if kind == "heavy" else 0))}, "minecraft:behavior.hurt_by_target": {"priority": 1},
        "minecraft:behavior.nearest_attackable_target": {"priority": 2, "must_see": True, "reselect_targets": True, "within_radius": 30.0, "must_see_forget_duration": 10.0, "entity_types": [{"filters": fam("other", "player"), "max_dist": 30}, {"filters": fam("other", "wl_undead"), "max_dist": 12}, {"filters": fam("other", "wl_survivor"), "max_dist": 16}]},
        **({"minecraft:behavior.melee_box_attack": {"priority": 3, "speed_multiplier": 1.0, "track_target": True}} if not shot else {"minecraft:behavior.ranged_attack": {"priority": 3, "speed_multiplier": 1.0, "attack_radius": float(R["range"]), "attack_interval_min": R["wait"][0] / 20, "attack_interval_max": R["wait"][1] / 20}}), "minecraft:behavior.random_stroll": {"priority": 6, "speed_multiplier": .7}}, is_spawnable=True, **({"component_groups": {"wl:post": {"minecraft:movement": {"value": 0.0}}, "wl:alert": {"minecraft:follow_range": {"value": 64, "max": 64}, "minecraft:behavior.nearest_attackable_target": {"priority": 2, "must_see": False, "reselect_targets": True, "within_radius": 64.0, "entity_types": [{"filters": fam("other", "player"), "max_dist": 64}]}}}, "events": {"wl:post": {"add": {"component_groups": ["wl:post"]}}, "wl:alert": {"add": {"component_groups": ["wl:alert"]}}}} if kind in FOE else {}))
    H = F.GUNPOST; entity("gunpost", {"minecraft:type_family": {"family": ["wl_gunpost", "wl_raider", "monster", "mob"]}, "minecraft:collision_box": {"width": .95, "height": 1.6}, "minecraft:health": {"value": H["hp"], "max": H["hp"]}, "minecraft:physics": {}, "minecraft:persistent": {}, "minecraft:nameable": {}, "minecraft:movement": {"value": 0.0}, "minecraft:breathable": {"breathes_water": True}, **still, **ALLOWED(0), "minecraft:loot": {"table": "loot_tables/wl/empty.json"}})
    N = P.SURVIVOR; there = {"minecraft:home": {"restriction_radius": 10}, "minecraft:behavior.move_towards_home_restriction": {"priority": 4, "speed_multiplier": 1.0}}
    entity("survivor", {**body, **look, **there, "minecraft:type_family": {"family": ["wl_survivor", "mob"]}, "minecraft:nameable": {"always_show": True}, "minecraft:health": {"value": N["hp"], "max": N["hp"]}, "minecraft:movement": {"value": N["speed"]}, "minecraft:attack": {"damage": N["damage"]}, "minecraft:pushable": {"is_pushable": True, "is_pushable_by_piston": True}, "minecraft:follow_range": {"value": 20, "max": 20},
        "minecraft:damage_sensor": {"triggers": [{"on_damage": {"filters": {"any_of": [fam("other", "player"), fam("other", "wl_survivor")]}}, "deals_damage": "no"}, *({"cause": c, "deals_damage": "no"} for c in ("fall", "suffocation", "block_explosion"))]},
        "minecraft:interact": {"interactions": [{"on_interact": {"filters": fam("other", "player"), "event": "wl:talk", "target": "self"}, "interact_text": "action.interact.wl_survivor", "swing": True}]},
        "minecraft:knockback_resistance": {"value": .6}, "minecraft:behavior.random_stroll": {"priority": 6, "speed_multiplier": .6, "xz_dist": 5, "y_dist": 2, "interval": 160}},
        events={"wl:talk": {}}, is_spawnable=True, properties={"wl:look": {"type": "int", "range": [1, N["looks"]], "default": 1, "client_sync": True}})
    shot = {"raider": P.RAIDER["damage"], "heavy": P.HEAVY["damage"] - 1}       # a bullet flies 2.6 blocks a tick, and Bedrock multiplies its damage with that
    for kind, R in (("bullet", "raider"), ("slug", "heavy")): entity(kind, {"minecraft:type_family": {"family": ["wl_bullet", "inanimate"]}, "minecraft:collision_box": {"width": .15, "height": .15}, "minecraft:physics": {"has_gravity": False},
        "minecraft:projectile": {"on_hit": {"impact_damage": {"damage": shot[R], "knockback": False, "semi_random_diff_damage": False, "destroy_on_hit": True}, "remove_on_hit": {}}, "power": 2.6, "gravity": .005, "inertia": 1, "liquid_inertia": .6, "uncertainty_base": 7, "uncertainty_multiplier": 0, "anchor": 1, "offset": [0, -.1, 0]}})
    # ---------------------------------------------------------------- the crate under its parachute, the hunter and its wreck
    prop = lambda lo, hi, d=0: {"type": "int", "range": [lo, hi], "default": d, "client_sync": True}; pose = {"wl:pitch": prop(-90, 90), "wl:roll": prop(-90, 90), "wl:on": prop(0, 1, 1)}
    thing = {"minecraft:type_family": {"family": ["wl_thing", "inanimate"]}, "minecraft:physics": {"has_gravity": False, "has_collision": False}, "minecraft:health": {"value": 1, "max": 1}, **still, **unhurt}
    entity("crate", {**thing, "minecraft:collision_box": {"width": .9, "height": .9}}); entity("wreck", {**thing, "minecraft:collision_box": {"width": 1, "height": 1}}, properties=pose)
    for d in P.DROPS.values():
        if "wreck" in d: entity(d["loot"], {**thing, "minecraft:collision_box": {"width": 1, "height": 1}, "minecraft:persistent": {}}, properties=pose)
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
    sword = [painted([-6.4, 9, -4], [.8, 4, 1], "wood"), painted([-7.4, 9.4, -5], [2.8, 1, 1], "dark"), painted([-6.3, 9.2, -17], [.6, 1.6, 12], "metal"), painted([-6.2, 9.4, -19], [.4, 1.1, 2], "metal")]
    def person(id, armed): return {"description": {"identifier": id, "texture_width": 64, "texture_height": 64, "visible_bounds_width": 4, "visible_bounds_height": 4, "visible_bounds_offset": [0, 1, 0]}, "bones": [
        {"name": "root", "pivot": [0, 0, 0]}, {"name": "body", "parent": "root", "pivot": [0, 24, 0], "cubes": [c([-4, 12, -2], [8, 12, 4], [16, 16])]}, {"name": "head", "parent": "root", "pivot": [0, 24, 0], "cubes": [c([-4, 24, -4], [8, 8, 8], [0, 0])]},
        {"name": "rightArm", "parent": "root", "pivot": [-5, 22, 0], "cubes": [c([-8, 12, -2], [4, 12, 4], [40, 16])] + (sword if armed == "sword" else gun if armed else [])}, {"name": "leftArm", "parent": "root", "pivot": [5, 22, 0], "cubes": [c([4, 12, -2], [4, 12, 4], [40, 16], mirror=True)]},
        {"name": "rightLeg", "parent": "root", "pivot": [-1.9, 12, 0], "cubes": [c([-3.9, 0, -2], [4, 12, 4], [0, 16])]}, {"name": "leftLeg", "parent": "root", "pivot": [1.9, 12, 0], "cubes": [c([-.1, 0, -2], [4, 12, 4], [0, 16], mirror=True)]}]}
    at, tex = P.crate_sheet()
    w(RP, "textures/entity/wl/crate.png", tex)
    def box(o, s, m): f = lambda a, b: {"uv": [at[m], 0], "uv_size": [max(1, min(16, a)), max(1, min(16, b))]}; return {"origin": o, "size": s, "uv": {"north": f(s[0], s[1]), "south": f(s[0], s[1]), "east": f(s[2], s[1]), "west": f(s[2], s[1]), "up": f(s[0], s[2]), "down": f(s[0], s[2])}}
    w(RP, "models/entity/wl_people.geo.json", {"format_version": "1.12.0", "minecraft:geometry": [person("geometry.wl_person", False), person("geometry.wl_gunman", True), person("geometry.wl_swordman", "sword"),
        {"description": {"identifier": "geometry.wl_crate", "texture_width": 64, "texture_height": 64, "visible_bounds_width": 5, "visible_bounds_height": 6, "visible_bounds_offset": [0, 2, 0]}, "bones": [{"name": "crate", "pivot": [0, 40, 0], "cubes": [box(list(o), list(z), m) for o, z, m in P.CRATE]}]}]})
    swing = lambda a: f"math.cos(query.modified_distance_moved * 38.17) * {a} * math.min(query.modified_move_speed, 1.0)"
    w(RP, "animations/wl_people.animation.json", {"format_version": "1.8.0", "animations": {k: {"loop": True, "bones": {b: {"rotation": q} for b, q in v.items()}} for k, v in {
        "animation.wl_people.look": {"head": ["query.target_x_rotation", "query.target_y_rotation", 0]}, "animation.wl_people.walk": {"rightLeg": [swing(57.3), 0, 0], "leftLeg": [swing(-57.3), 0, 0]},
        "animation.wl_people.idle": {"rightArm": [swing(-40), 0, "2 + math.sin(query.life_time * 90) * 2"], "leftArm": [swing(40), 0, "-2 - math.sin(query.life_time * 90) * 2"]},
        "animation.wl_people.aim": {"rightArm": ["query.target_x_rotation - 88 + math.sin(query.life_time * 90)", "query.target_y_rotation - 5", 0], "leftArm": ["query.target_x_rotation - 84 + math.sin(query.life_time * 90)", "query.target_y_rotation + 32", 0]},
        "animation.wl_people.fight": {"rightArm": ["-20 - math.sin(variable.attack_time * 180) * 80 + math.cos(query.modified_distance_moved * 38.17) * -30 * math.min(query.modified_move_speed, 1.0)", 0, 3], "leftArm": [swing(40), 0, "-2 - math.sin(query.life_time * 90) * 2"]}, "animation.wl_people.sway": {"crate": ["math.sin(query.life_time * 100) * 6", 0, "math.cos(query.life_time * 80) * 6"]}}.items()}})
    act = lambda *q: {a: f"animation.wl_people.{a}" for a in q}
    for k in P.TRADERS: client(f"trader_{k}", f"trader_{k}", "wl_person", act("look", "walk", "idle"))
    client("swordsman", "swordsman", "wl_swordman", act("look", "walk", "fight")); client("gunpost", "gunpost", "wl_turret"); im = Image.open(os.path.join(RP, "textures/entity/wl/parts.png")).convert("RGBA"); im.putdata([(min(255, int(r * 1.15) + 26), int(g * .8), int(b * .72), a) for r, g, b, a in im.getdata()]); w(RP, "textures/entity/wl/gunpost.png", im)
    for k in ("raider", "heavy", "guard", "bandit", "warlord"): client(k, k, "wl_gunman", act("look", "walk", "aim"))
    client("survivor", "survivor_1", "wl_gunman", act("look", "walk", "aim")); f = os.path.join(RP, "entity/survivor.entity.json"); j = json.load(open(f)); d = j["minecraft:client_entity"]["description"]; many = range(1, P.SURVIVOR["looks"] + 1)
    d["textures"] = {("default" if i == 1 else f"look{i}"): f"textures/entity/wl/survivor_{i}" for i in many}; d["render_controllers"] = ["controller.render.wl_survivor"]; d["spawn_egg"] = {"base_color": "#605040", "overlay_color": "#c0a080"}; w(RP, "entity/survivor.entity.json", j)
    w(RP, "render_controllers/wl_survivor.render_controllers.json", {"format_version": "1.8.0", "render_controllers": {"controller.render.wl_survivor": {"arrays": {"textures": {"Array.looks": ["Texture.default" if i == 1 else f"Texture.look{i}" for i in many]}}, "geometry": "Geometry.default", "materials": [{"*": "Material.default"}], "textures": ["Array.looks[query.property('wl:look') - 1]"]}}})
    client("crate", "crate", "wl_crate", act("sway"))
    client("bullet", "crate", "wl_shot"); client("slug", "crate", "wl_shot"); p = os.path.join(RP, "models/entity/wl_people.geo.json"); j = json.load(open(p)); j["minecraft:geometry"].append({"description": {"identifier": "geometry.wl_shot", "texture_width": 64, "texture_height": 64, "visible_bounds_width": 1, "visible_bounds_height": 1, "visible_bounds_offset": [0, 0, 0]}, "bones": [{"name": "all", "pivot": [0, 0, 0], "cubes": [box([-.5, 0, -.5], [1, 1, 1], "white")]}]}); w(RP, "models/entity/wl_people.geo.json", j)
    im = P.repaint(C.paint("heli")[0])
    w(RP, "textures/entity/wl/hunter.png", im)
    for k in ("hunter", "wreck"): client(k, "hunter", "wl_heli", {"fly": "animation.wl_car.fly_heli"})

    for d in P.DROPS.values():
        if "wreck" in d: w(RP, f"textures/entity/wl/{d['loot']}.png", P.burnt(C.paint(d["wreck"])[0])); client(d["loot"], d["loot"], f"wl_{d['wreck']}", {"fly": f"animation.wl_car.fly_{d['wreck']}"})

    own = lambda k: k if ":" in k else "wl:" + k; full = lambda k: ("minecraft:" if k in P.OTHER else "wl:") + k
    pic = lambda k: f"textures/{P.OTHER[k][1]}" if k in P.OTHER else f"textures/items/wl/{k}"; offer = lambda q: dict(item=q[0], n=q[1], price=q[2], icon=pic(q[0]))
    lang = [f"entity.wl:trader_{k}.name={t['name']}" for k, t in P.TRADERS.items()] + ["entity.wl:guard.name=Guard", *(q for k, r in (("raider", P.RAIDER), ("heavy", P.HEAVY), *F.BANDITS.items()) for q in (f"entity.wl:{k}.name={r['name']}", f"item.spawn_egg.entity.wl:{k}.name=Spawn {r['name']}")), *(f"entity.wl:{d['loot']}.name={d['name']}" for d in P.DROPS.values() if "wreck" in d), f"entity.wl:gunpost.name={F.GUNPOST['name']}", "entity.wl:slug.name=Bullet", "entity.wl:bullet.name=Bullet", "entity.wl:crate.name=Air Drop", f"entity.wl:hunter.name={P.HUNTER['name']}", "entity.wl:wreck.name=Wreck", "action.interact.wl_trader=Trade", "action.interact.wl_survivor=Talk", "entity.wl:survivor.name=Survivor", "item.spawn_egg.entity.wl:survivor.name=Spawn Survivor"]
    return dict(lang=lang, names={k: v[0] for k, v in P.OTHER.items()}, ids={k: [full(k)] for k in P.OTHER},
        loot={k: [[own(i), n, lo, hi] for i, n, lo, hi in v] for k, v in P.LOOT.items()},
        cfg=dict(TRADERS={f"wl:trader_{k}": dict(name=t["name"], hello=t["hello"], sells=[offer(q) for q in t["sells"]]) for k, t in P.TRADERS.items()}, BUYS=[offer(q) for q in P.BUYS], RAIDERS={f"wl:{n}": dict(hit=round(shot.get(n, r["damage"]) * 2.6, 1), loot=[dict(item=full(k), chance=q / 100, min=lo, max=hi) for k, q, lo, hi in r["loot"]]) for n, r in (("raider", P.RAIDER), ("heavy", P.HEAVY), *F.BANDITS.items(), ("gunpost", F.GUNPOST))}, DROP=P.DROP, SUPPLY=P.DROPS, HUNTER=P.HUNTER, SURVIVOR={k: P.SURVIVOR[k] for k in ("looks", "first", "lines", "range", "wait", "near", "damage")}, SAFE=P.SAFE))
