"""Bedrock side of gunwall.py: eight thin blocks in front of a wall. What lies in a frame is a picture on its block, scripts/gunwall.js knows the rest."""
import gunwall as G, guns
FACES = (("north", 0), ("west", 90), ("south", 180), ("east", 270))
def build(B):
    w, BP, RP, FMT, cube, art = (B[k] for k in ("w", "BP", "RP", "FMT", "cube", "art")); A = art.items(); board = G.board(A); tex = {}
    for i in range(G.COLS * G.ROWS): w(RP, f"textures/blocks/wl/gun_wall_{i}.png", G.cell(board, i)); tex[f"wl_gun_wall_{i}"] = {"textures": f"textures/blocks/wl/gun_wall_{i}"}
    for k in {k for _, _, a in G.SLOTS.values() for k in a}: tex[f"wl_on_wall_{k}"] = {"textures": f"textures/items/wl/{k}"}
    for g in G.GUNS:
        im = guns.side(guns.shape(g, "none")); tex[f"wl_on_wall_{g}"] = {"textures": f"textures/items/wl/{guns.vid(g, 'none', 'none', 'none')}"}
        w(RP, f"textures/blocks/wl/shadow_{g}.png", G.dim(im)); tex[f"wl_on_wall_{g}_0"] = {"textures": f"textures/blocks/wl/shadow_{g}"}
    flat = lambda a, b, t: (lambda c: {**c, "uv": {"north": {**c["uv"]["north"], "uv_size": [16, 16]}}})(cube(a, b, t))
    for n, more in (("", []), ("_part", [flat((2.5, 2.5, 14.5), (13.5, 13.5, 14.9), "item")]), ("_gun", [flat((.8, .8, 14.5), (15.2, 15.2, 14.9), "item")])):
        w(RP, f"models/blocks/gun_panel{n}.geo.json", {"format_version": "1.21.0", "minecraft:geometry": [{"description": {"identifier": f"geometry.wl_gun_panel{n}", "texture_width": 16, "texture_height": 16, "visible_bounds_width": 2, "visible_bounds_height": 2, "visible_bounds_offset": [0, .5, 0]},
            "bones": [{"name": "panel", "pivot": [0, 0, 0], "cubes": [cube((0, 0, 15), (16, 16, 16), {"north": "board", **{f: "edge" for f in ("south", "east", "west", "up", "down")}}), *more]}]}]})
    def look(i, item=None, big=False):
        edge = {"texture": "wl_gun_bench_metal", "render_method": "opaque"}
        return {"minecraft:geometry": "geometry.wl_gun_panel" + ("" if not item else "_gun" if big else "_part"), "minecraft:material_instances": {"*": edge, "edge": edge, "board": {"texture": f"wl_gun_wall_{i}", "render_method": "opaque"}, **({"item": {"texture": f"wl_on_wall_{item}", "render_method": "alpha_test", "face_dimming": False, "ambient_occlusion": False}} if item else {})}}
    number = lambda s: G.CELLS[s][1] * G.COLS + G.CELLS[s][0]; per = []
    for i in range(1, G.COLS * G.ROWS): per.append({"condition": f"q.block_state('wl:cell') == {i}", "components": look(i)})
    for s, (_, _, a) in G.SLOTS.items():
        for j, k in enumerate(a, 1): per.append({"condition": f"q.block_state('wl:cell') == {number(s)} && q.block_state('wl:shows') == {j}", "components": look(number(s), k)})
    for j, g in enumerate(G.GUNS, 1):
        for on in (0, 1): per.append({"condition": f"q.block_state('wl:cell') == {number('result')} && q.block_state('wl:shows') == {j} && q.block_state('wl:ready') == {on}", "components": look(number("result"), g if on else g + "_0", True)})
    # what flies about while a gun is built: a flat picture, and which one is a number
    bits = [*dict.fromkeys(k for _, _, a in G.SLOTS.values() for k in a), *G.GUNS, "hammer"]; w(RP, "textures/entity/wl/gun_hammer.png", G.hammer())
    pict = {f"t{i}": "textures/entity/wl/gun_hammer" if k == "hammer" else tex[f"wl_on_wall_{k}"]["textures"] for i, k in enumerate(bits)}; gun0 = len(bits) - 1 - len(G.GUNS)
    w(RP, "models/entity/wl_gun_bit.geo.json", {"format_version": "1.12.0", "minecraft:geometry": [{"description": {"identifier": "geometry.wl_gun_bit", "texture_width": 16, "texture_height": 16, "visible_bounds_width": 3, "visible_bounds_height": 3, "visible_bounds_offset": [0, 0, 0]},
        "bones": [{"name": "bit", "pivot": [0, 0, 0], "cubes": [{"origin": [-8, -8, 0], "size": [16, 16, .2], "uv": {"north": {"uv": [0, 0], "uv_size": [16, 16]}, "south": {"uv": [16, 0], "uv_size": [-16, 16]}}}]}]}]})
    up, down = 35, -40; ease = "math.clamp(q.life_time / 0.25, 0.0, 1.0)"; is_ = lambda a, b, c: f"(q.property('wl:bit') == {len(bits) - 1} ? {c} : (q.property('wl:bit') >= {gun0} ? {b} : {a}))"
    size = is_("0.56", f"(0.3 + 1.0 * {ease} * (1.0 - 0.75 * q.property('wl:away')))", "0.7")
    w(RP, "animations/wl_gun_bit.animation.json", {"format_version": "1.8.0", "animations": {"animation.wl_gun_bit.be": {"loop": True, "bones": {"bit": {"scale": size, "rotation": [0,
        is_("0.0", f"(360.0 * math.clamp((q.life_time - 0.3) / {G.TURN / 20}, 0.0, 1.0))", "0.0"), is_("0.0", "0.0", f"({up}.0 + {down - up}.0 * math.pow(math.abs(math.sin(q.life_time * {180 / (G.GAP / 20):.1f})), 3.0))")]}}}}})
    w(RP, "render_controllers/wl_gun_bit.render_controllers.json", {"format_version": "1.8.0", "render_controllers": {"controller.render.wl_gun_bit": {"arrays": {"textures": {"Array.bits": [f"Texture.{q}" for q in pict]}}, "geometry": "Geometry.default", "materials": [{"*": "Material.default"}], "textures": ["Array.bits[q.property('wl:bit')]"]}}})
    w(RP, "entity/gun_bit.entity.json", {"format_version": "1.10.0", "minecraft:client_entity": {"description": {"identifier": "wl:gun_bit", "materials": {"default": "entity_alphatest"}, "textures": {"default": pict["t0"], **pict}, "geometry": {"default": "geometry.wl_gun_bit"}, "animations": {"be": "animation.wl_gun_bit.be"}, "scripts": {"animate": ["be"]}, "render_controllers": ["controller.render.wl_gun_bit"]}}})
    prop = lambda n: {"type": "int", "range": [0, n], "default": 0, "client_sync": True}
    w(BP, "entities/gun_bit.json", {"format_version": "1.21.0", "minecraft:entity": {"description": {"identifier": "wl:gun_bit", "is_spawnable": False, "is_summonable": True, "properties": {"wl:bit": prop(len(bits) - 1), "wl:away": prop(1)}},
        "components": {"minecraft:type_family": {"family": ["wl_gun_bit", "inanimate"]}, "minecraft:collision_box": {"width": .1, "height": .1}, "minecraft:health": {"value": 1, "max": 1}, "minecraft:physics": {"has_gravity": False, "has_collision": False}, "minecraft:pushable": {"is_pushable": False, "is_pushable_by_piston": False}, "minecraft:damage_sensor": {"triggers": [{"cause": "all", "deals_damage": "no"}]}}}})
    beat = f"math.pow(math.abs(math.sin(q.anim_time * {180 / (G.GAP / 20):.1f})), 2.0)"
    w(RP, "animations/wl_build.animation.json", {"format_version": "1.8.0", "animations": {"animation.wl.arms.build": {"loop": True, "bones": {"rightArm": {"rotation": [f"-75.0 + 45.0 * {beat}", -12, 0]}, "leftArm": {"rotation": [-58, 24, 0]}, "head": {"rotation": [10, 0, 0]}}}}})
    w(BP, "loot_tables/wl/old_bench.json", {"pools": [{"rolls": 1, "entries": [{"type": "item", "name": "wl:gun_wall", "weight": 1}]}]})
    per += [{"condition": f"q.block_state('wl:front') == '{f}'", "components": {"minecraft:transformation": {"rotation": [0, r, 0]}}} for f, r in FACES]
    w(BP, "blocks/gun_panel.json", {"format_version": FMT, "minecraft:block": {"description": {"identifier": "wl:gun_panel", "menu_category": {"category": "none"}, "states": {"wl:cell": {"values": {"min": 0, "max": 14}}, "wl:shows": {"values": {"min": 0, "max": len(G.GUNS)}}, "wl:ready": [0, 1], "wl:front": [f for f, _ in FACES]}},
        "components": {"minecraft:display_name": "tile.wl:gun_panel.name", **look(0), "minecraft:collision_box": False, "minecraft:selection_box": {"origin": [-8, 0, 6], "size": [16, 16, 2]}, "minecraft:light_dampening": 0, "minecraft:destructible_by_mining": {"seconds_to_destroy": 1}, "minecraft:destructible_by_explosion": {"explosion_resistance": 6},
            "minecraft:loot": "loot_tables/wl/nothing.json", "minecraft:map_color": "#5a6470", "wl:gun_panel": {}}, "permutations": per}})
    return dict(terrain=tex, blocks={"wl:gun_panel": {"sound": "metal"}}, lang=["tile.wl:gun_panel.name=Gunsmithing Wall", "entity.wl:gun_bit.name=Gun part"], cfg=dict(GUNWALL=dict(cells={k: list(v) for k, v in G.CELLS.items()}, cols=G.COLS, rows=G.ROWS, room=G.ROOM, hint=G.HINT, busy=G.BUSY, old=G.OLD, order=G.ORDER, spot={k: list(v) for k, v in G.SPOT.items()}, sure=G.SURE, bits={k: i for i, k in enumerate(bits)}, fly=G.FLY, gap=G.GAP, hand=G.HAND, turn=G.TURN, out=G.OUT, times={r: G.times([s for s in G.ORDER if s in p]) for _, r, _, p in G.MAKES})))
