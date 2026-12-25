"""Bedrock side of gadgets.py: the car, the drone and the seat of a zip line as entities. scripts/gadgets.js does the rest."""
from PIL import Image
import gadgets as G, power as P, undead as U

def build(B):
    w, BP, RP = (B[k] for k in ("w", "BP", "RP")); t = {**P.textures(), **U.textures()}
    for k, shape in (("rc_car", G.RC_CAR), ("drone", G.DRONE_SHAPE)):
        names = list(dict.fromkeys(b[2] for b in shape)); sheet = Image.new("RGBA", (64, 32)); at = {n: (i * 16, 0) for i, n in enumerate(names)}; cubes = []
        for n in names: sheet.paste(t[n], at[n])
        for a, b, n in shape:
            s = [round(b[i] - a[i], 2) for i in range(3)]; f = lambda x, y: {"uv": list(at[n]), "uv_size": [min(16, max(1, x)), min(16, max(1, y))]}
            cubes.append({"origin": [round(a[0] - 8, 2), a[1], round(a[2] - 8, 2)], "size": s, "uv": {"north": f(s[0], s[1]), "south": f(s[0], s[1]), "east": f(s[2], s[1]), "west": f(s[2], s[1]), "up": f(s[0], s[2]), "down": f(s[0], s[2])}})
        w(RP, f"textures/entity/wl/{k}.png", sheet)
        w(RP, f"models/entity/wl_{k}.geo.json", {"format_version": "1.12.0", "minecraft:geometry": [{"description": {"identifier": f"geometry.wl_{k}", "texture_width": 64, "texture_height": 32, "visible_bounds_width": 2, "visible_bounds_height": 2, "visible_bounds_offset": [0, .5, 0]}, "bones": [{"name": "all", "pivot": [0, 0, 0], "cubes": cubes}]}]})
    w(RP, "textures/entity/wl/zip_seat.png", Image.new("RGBA", (16, 16), (180, 40, 36, 255)))
    w(RP, "models/entity/wl_zip_seat.geo.json", {"format_version": "1.12.0", "minecraft:geometry": [{"description": {"identifier": "geometry.wl_zip_seat", "texture_width": 16, "texture_height": 16, "visible_bounds_width": 2, "visible_bounds_height": 4, "visible_bounds_offset": [0, 1, 0]}, "bones": [{"name": "all", "pivot": [0, 0, 0], "cubes": [{"origin": [-.5, 19, -.5], "size": [1, 6, 1], "uv": [0, 0]}, {"origin": [-5, 18, -.5], "size": [10, 1, 1], "uv": [0, 0]}]}]}]})
    for k in ("rc_car", "drone", "zip_seat"):
        w(RP, f"entity/{k}.entity.json", {"format_version": "1.10.0", "minecraft:client_entity": {"description": {"identifier": f"wl:{k}", "materials": {"default": "entity_alphatest"}, "textures": {"default": f"textures/entity/wl/{k}"}, "geometry": {"default": f"geometry.wl_{k}"}, "scripts": {"scale": ".8" if k != "zip_seat" else "1"}, "render_controllers": ["controller.render.wl_simple"]}}})
        car = k == "rc_car"; comp = {"minecraft:type_family": {"family": ["wl_gadget", "inanimate"]}, "minecraft:collision_box": {"width": .5, "height": .4} if car else {"width": .1, "height": .1}, "minecraft:health": {"value": 1000, "max": 1000}, "minecraft:physics": {} if car else {"has_gravity": False, "has_collision": False}, "minecraft:pushable": {"is_pushable": False, "is_pushable_by_piston": False}, "minecraft:knockback_resistance": {"value": 1.0}, "minecraft:damage_sensor": {"triggers": [{"cause": "all", "deals_damage": "no"}]}}
        if car: comp.update({"minecraft:movement": {"value": 0.0}, "minecraft:movement.basic": {}, "minecraft:variable_max_auto_step": {"base_value": 1.1, "controlled_value": 1.1, "jump_prevented_value": 1.1}})
        if k == "zip_seat": comp["minecraft:rideable"] = {"seat_count": 1, "family_types": ["player"], "crouching_skip_interact": True, "interact_text": "action.interact.ride.horse", "seats": [{"position": [0, .25, 0]}]}
        w(BP, f"entities/{k}.json", {"format_version": "1.21.0", "minecraft:entity": {"description": {"identifier": f"wl:{k}", "is_spawnable": False, "is_summonable": True}, "components": comp}})
