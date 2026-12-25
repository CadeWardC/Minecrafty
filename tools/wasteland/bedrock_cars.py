"""Bedrock cars. Called by build_bedrock.py, which passes its helpers. scripts/cars.js moves them, every tick.
Aircraft are moved entirely by scripts/fly.js."""
import os
import cars as C
from cars import AIR, CARS, LAND, UPGRADES

def build(B):
    w, BP, RP, FMT, guns = (B[k] for k in ("w", "BP", "RP", "FMT", "guns")); geos = []; no = {"cause": "all", "deals_damage": "no"}
    for k, d in CARS.items():
        # riders end up 0.4 below their seat position, and sit 0.55 above their own feet
        seats = [{"position": [x, round(y - .15, 3), z]} for x, y, z in d["seats"]]
        # vertical_movement_action: tells the game that jump means up in here, like on a happy ghast. fly.js does the moving
        air = k in AIR; prop = lambda lo, hi: {"type": "int", "range": [lo, hi], "default": 0, "client_sync": True}
        w(BP, f"entities/{k}.json", {"format_version": "1.21.0", "minecraft:entity": {"description": {"identifier": f"wl:{k}", "is_spawnable": False, "is_summonable": True, "properties": {"wl:pitch": prop(-90, 90), "wl:roll": prop(-90, 90), "wl:on": prop(0, 1)} if air else {"wl:aim": prop(-180, 180), **{f"wl:{u}": {"type": "bool", "default": False, "client_sync": True} for u in UPGRADES}}}, "components": {
            "minecraft:type_family": {"family": ["wl_car", *(["wl_air"] if air else []), "inanimate"]}, "minecraft:collision_box": {"width": d["hull"] * .9, "height": 1.8}, "minecraft:health": {"value": 100, "max": 100}, "minecraft:damage_sensor": {"triggers": [no]},
            "minecraft:physics": {"has_gravity": not air}, "minecraft:pushable": {"is_pushable": False, "is_pushable_by_piston": True}, "minecraft:knockback_resistance": {"value": 1.0}, "minecraft:persistent": {}, "minecraft:nameable": {}, "minecraft:breathable": {"breathes_water": True},
            "minecraft:movement": {"value": 0.0, "max": 1.0}, "minecraft:movement.basic": {}, **({"minecraft:vertical_movement_action": {"vertical_velocity": 0.0}} if air else {}), "minecraft:variable_max_auto_step": {"base_value": 1.1, "controlled_value": 1.1, "jump_prevented_value": 1.1},
            **({"minecraft:inventory": {"inventory_size": min(54, 27 * len(d["trunks"])), "container_type": "chest_boat", "private": False}} if d["trunks"] else {}), "minecraft:loot": {"table": "loot_tables/wl/empty.json"},
            "minecraft:rideable": {"seat_count": len(seats), "controlling_seat": 0, "family_types": ["player"], "crouching_skip_interact": True, "interact_text": "action.interact.wl_car", "seats": seats}}}})
        im, at = C.paint(k); w(RP, f"textures/entity/wl/{k}.png", im); w(RP, f"textures/items/wl/{k}.png", C.icon(k)); bones = [{"name": "body", "pivot": [0, 16 if air else 0, 0], "cubes": []}]; at = iter(at)
        for part, pivot, boxes in C.shapes(k):
            if part: bones.append({"name": part, "parent": "body", "pivot": [round(-pivot[0], 2), pivot[1], pivot[2]], "cubes": []})
            for a, b, _ in boxes:                                                     # Bedrock models are mirrored left to right
                bones[-1]["cubes"].append({"origin": [-b[0], a[1], a[2]], "size": [round(b[j] - a[j], 3) for j in range(3)], "uv": {f: {"uv": [u, v], "uv_size": [ww, h]} for f, (u, v, ww, h) in ((dict(east="west", west="east").get(f, f), r) for f, r in next(at).items())}})
        if not air:                                                               # upgrades: a second model on top, whose parts only show once they are fitted
            im, at = C.paint(k, C.MORE[k]); w(RP, f"textures/entity/wl/{k}_more.png", im); at = iter(at); more = []
            for part, pivot, boxes in C.extras(k): more.append({"name": part, "pivot": [round(-pivot[0], 2), pivot[1], pivot[2]], "cubes": [{"origin": [round(-b[0], 3), round(a[1], 3), round(a[2], 3)], "size": [round(b[j] - a[j], 3) for j in range(3)], "uv": {f: {"uv": [u, v], "uv_size": [ww, h]} for f, (u, v, ww, h) in ((dict(east="west", west="east").get(f, f), r) for f, r in next(at).items())}} for a, b, _ in boxes]})
            geos.append({"description": {"identifier": f"geometry.wl_{k}_more", "texture_width": C.SHEET[k], "texture_height": C.SHEET[k], "visible_bounds_width": 10, "visible_bounds_height": 7, "visible_bounds_offset": [0, 2, 0]}, "bones": more})
        span = max(max(abs(q) for q in (*a, *b)) for a, b, _ in C.ALL[k]) / 8
        geos.append({"description": {"identifier": f"geometry.wl_{k}", "texture_width": C.SHEET[k], "texture_height": C.SHEET[k], "visible_bounds_width": round(span + 2), "visible_bounds_height": 7, "visible_bounds_offset": [0, 2, 0]}, "bones": bones})
        w(RP, f"entity/{k}.entity.json", {"format_version": "1.10.0", "minecraft:client_entity": {"description": {"identifier": f"wl:{k}", "materials": {"default": "entity_alphatest"}, "textures": {"default": f"textures/entity/wl/{k}", **({} if air else {"more": f"textures/entity/wl/{k}_more"})}, "geometry": {"default": f"geometry.wl_{k}", **({} if air else {"more": f"geometry.wl_{k}_more"})}, "animations": {"roll": "animation.wl_car.roll", **({"fly": f"animation.wl_car.fly_{k}"} if air else {"aim": "animation.wl_car.aim"})}, "scripts": {"animate": ["roll", "fly" if air else "aim"]}, "render_controllers": ["controller.render.wl_simple", *([] if air else ["controller.render.wl_more"])]}}})
        w(BP, f"items/{k}.json", {"format_version": FMT, "minecraft:item": {"description": {"identifier": f"wl:{k}", "menu_category": {"category": "items"}}, "components": {"minecraft:icon": f"wl_{k}", "minecraft:display_name": {"value": f"item.wl:{k}"}, "minecraft:max_stack_size": 1, "wl:place_car": {}}}})
    w(RP, "models/entity/wl_cars.geo.json", {"format_version": "1.12.0", "minecraft:geometry": geos})
    shown = {"ram": "spiked_ram", "plates": "armor_plates", "nitro": "nitro", "mount": "roof_gun", "gun": "roof_gun"}
    w(RP, "render_controllers/wl_cars.render_controllers.json", {"format_version": "1.8.0", "render_controllers": {"controller.render.wl_more": {"geometry": "Geometry.more", "materials": [{"*": "Material.default"}], "textures": ["Texture.more"], "part_visibility": [{b: f"query.property('wl:{u}')"} for b, u in shown.items()]}}})
    w(RP, "animations/wl_car.animation.json", {"format_version": "1.8.0", "animations": {"animation.wl_car.aim": {"loop": True, "bones": {"gun": {"rotation": [0, "query.property('wl:aim')", 0]}}}, "animation.wl_car.roll": {"loop": True, "bones": {f"wheel{i}": {"rotation": ["query.modified_distance_moved * 160", 0, 0]} for i in range(6)}}, **{f"animation.wl_car.fly_{k}": {"loop": True, "bones": {"body": {"rotation": ["query.property('wl:pitch')", 0, "-query.property('wl:roll')"]},
        **{f"blade{i}": {"rotation": [f"query.property('wl:on') * math.mod(query.life_time * {1300 if a == 'y' else 1700}, 360)" if a == x else 0 for x in "xyz"]} for i, (a, *_) in enumerate(C.BLADES[k])}}} for k in AIR}}})
    guns.write_sounds(os.path.join(RP, "sounds/wl"), C.sounds())
    lang = [x for k, d in CARS.items() for x in (f"item.wl:{k}={d['name']}", f"entity.wl:{k}.name={d['name']}")] + ["action.interact.wl_car=Get in"]
    cfg = dict(CARS={f"wl:{k}": {q: d[q] for q in ("kind", "name", "tip", "hp", "max", "accel", "brake", "turn", "ram", "can", "cans", "climb", "stall", "nose", "jerk", "lift", "pull") if q in d} for k, d in CARS.items()}, CAR_RULES=dict(reverse=C.REVERSE, ram=C.RAM_FROM, wear=C.WEAR, fix={f"wl:{k}": v for k, v in C.FIX.items()}, hits=C.HITS, drag=C.DRAG, roll=C.ROLL, near=C.NEAR, grip=C.GRIP, corner=C.CORNER, soften=C.SOFTEN, bump=C.BUMP), FLY=C.FLY, KIT_UP=C.KIT_UP, UP=dict(names={f"wl:{k}": dict(name=u["name"], fits=[f"wl:{c}" for c in u["fits"]]) for k, u in UPGRADES.items()}, ram=C.RAMMER, plates=C.PLATES, nitro=C.NITRO, gun=dict(**C.ROOF, at={f"wl:{c}": [round((s[3][0] + 7) / 16, 2), round(-s[3][1] / 16, 2)] for c, s in C.SPOTS.items()})), KIT_CARS={**{k: 1 for k in LAND}, **C.KIT}, KIT_AIR={**{k: 1 for k in AIR}, **C.KIT})
    return dict(lang=lang, cfg=cfg, sounds={"heli": 64.0, "prop": 64.0, "boom": 96.0, "engine": 32.0, "crash": 32.0, "ram": 24.0})
