"""Bedrock side of power.py: the machines as real blocks, and the cable as one long thin entity that hangs through."""
import nuclear as X, power as P, undead as U
FACES = (("north", 0), ("west", 90), ("south", 180), ("east", 270))

def build(B):
    w, BP, RP, FMT, cube = (B[k] for k in ("w", "BP", "RP", "FMT", "cube"))
    flip = []; texd = {}; tex = P.textures(); old = U.textures()
    def add(n, im): w(RP, f"textures/blocks/wl/{n}.png", im); texd[f"wl_{n}"] = {"textures": f"textures/blocks/wl/{n}"}
    for n, im in tex.items():
        add(n, im)
        if n in P.ANIM:                                        # tops lie the other way round here
            for i, c in ((0, 0), (1, 3), (2, 5), (3, 8)):
                im = P.strip(n, n == "belt_run"); nn = f"{n}_{i}" if i else n
                if c: cr = U.crack(c); [im.paste(cr, (0, y), cr) for y in range(0, 64, 16)]
                add(nn, im); flip.append({"flipbook_texture": f"textures/blocks/wl/{nn}", "atlas_tile": f"wl_{nn}", "ticks_per_frame": 1})
            continue
        for i, c in ((1, 3), (2, 5), (3, 8)): im = tex[n].copy(); cr = U.crack(c); im.paste(cr, (0, 0), cr); add(f"{n}_{i}", im)
    blocks, lang = {}, []
    for k, d in P.MACHINES.items():
        q = d["power"]; blocks[f"wl:{k}"] = {"sound": "wood" if k == "pole" else "metal"}; lang.append(f"tile.wl:{k}.name={d['name']}")
        def look(on, stage):
            boxes = P.machine(k, on) + [b for v in range(3) for b in P.port(0, v) if k in P.SORTS]; names = list(dict.fromkeys(b[2] for b in boxes))
            mat = lambda n: {"texture": f"wl_{n}_{stage}" if stage and n in tex else f"wl_{n}", "render_method": "opaque"}
            shape = f"geometry.wl_{k}{'_on' if on else ''}"
            if k in P.SORTS: shape = {"identifier": shape, "bone_visibility": {f"s{s}_{v}": f"q.block_state('wl:s{s}') == {v}" for s in range(4) for v in range(3)}}
            return {"minecraft:geometry": shape, "minecraft:material_instances": {"*": mat(names[0]), **{n: mat(n) for n in names}}}
        for on in (False, True):
            w(RP, f"models/blocks/{k}{'_on' if on else ''}.geo.json", {"format_version": "1.21.0", "minecraft:geometry": [{"description": {"identifier": f"geometry.wl_{k}{'_on' if on else ''}", "texture_width": 16, "texture_height": 16, "visible_bounds_width": 2, "visible_bounds_height": 2.5, "visible_bounds_offset": [0, 0.75, 0]},
                "bones": [{"name": "all", "pivot": [0, 0, 0], "cubes": [cube(*b) for b in P.machine(k, on)]}]
                    # its four sides are bones of their own. East is at low x in these files
                    + [{"name": f"s{s}_{v}", "pivot": [0, 0, 0], "cubes": [cube((16 - b[0], a[1], a[2]), (16 - a[0], b[1], b[2]), t) for a, b, t in P.port(s, v)]} for s in range(4) for v in range(3) if k in P.SORTS]}]})
        body = {"solar": ((-8, 0, -8), (16, 6, 16)), "pole": ((-3, 0, -3), (6, 16, 6)), "treadmill": ((-8, 0, -8), (16, 6, 16)), "lift": ((-8, 0, -8), (16, 6, 16)), "gate": ((-8, 0, -2), (16, 16, 4)), "tripwire": ((-8, 0, -4), (16, 4, 8)), "motion": ((-5, 0, -5), (10, 15, 10)), "conveyor": ((-8, 0, -8), (16, 8, 16))}.get(k, ((-8, 0, -8), (16, 16, 16))); body = {"origin": list(body[0]), "size": list(body[1])}
        desc = {"identifier": f"wl:{k}", "menu_category": {"category": "items"}, "states": {"wl:hurt": {"values": {"min": 0, "max": 9}}, "wl:on": [0, 1], **{f"wl:s{s}": [0, 1, 2] for s in range(4) if k in P.SORTS}}}
        # the front looks at whoever places it, a spotlight shines away from them
        if q["turn"]: desc["traits"] = {"minecraft:placement_direction": {"enabled_states": ["minecraft:cardinal_direction"], "y_rotation_offset": 180 if q["turn"] == 2 else 0}}
        comp = {"minecraft:display_name": f"tile.wl:{k}.name", **look(False, 0), "minecraft:collision_box": body, "minecraft:selection_box": body, "minecraft:light_dampening": 0, "minecraft:destructible_by_mining": {"seconds_to_destroy": .8}, "minecraft:destructible_by_explosion": {"explosion_resistance": 6}, "minecraft:map_color": "#b98a35", "wl:machine": {}}
        per = [{"condition": f"q.block_state('wl:on') == {int(on)} && q.block_state('wl:hurt') >= {lo} && q.block_state('wl:hurt') < {hi}", "components": look(on, i)} for on in (False, True) for i, lo, hi in ((0, 0, 3), (1, 3, 5), (2, 5, 8), (3, 8, 10)) if on or i]
        if k in ("lamp", "spotlight"): per.append({"condition": "q.block_state('wl:on') == 1", "components": {"minecraft:light_emission": 15}})
        if k == "gate": per.append({"condition": "q.block_state('wl:on') == 1", "components": {"minecraft:collision_box": False, "minecraft:selection_box": {"origin": [-8, 0, -2], "size": [16, 2, 4]}}})
        if q["turn"]: per += [{"condition": f"q.block_state('minecraft:cardinal_direction') == '{f}'", "components": {"minecraft:transformation": {"rotation": [0, r, 0]}}} for f, r in FACES]
        if k in ("tripwire", "elevator"): comp["minecraft:collision_box"] = False
        if k in X.SOLID: comp["minecraft:destructible_by_mining"] = False; comp["minecraft:destructible_by_explosion"] = False
        if k == "gas_pump": comp["minecraft:destructible_by_mining"] = {"seconds_to_destroy": 5}; comp["minecraft:loot"] = "loot_tables/wl/gas_pump.json"; w(BP, "loot_tables/wl/gas_pump.json", {"pools": [{"rolls": 1, "entries": [{"type": "item", "name": "wl:steel", "weight": 1, "functions": [{"function": "set_count", "count": 3}]}]}]})      # nobody takes a gas pump home
        w(BP, f"blocks/{k}.json", {"format_version": FMT, "minecraft:block": {"description": desc, "components": comp, "permutations": per}})

    # ---------------------------------------------------------------- the cable. It lies along z with its far end at low z, the way an entity looks, and stands in the middle between both machines
    n = P.PARTS; far, rise, sag = (f"query.property('wl:{x}')" for x in ("far", "rise", "sag"))
    bones, moves = [], {}
    for i in range(n):
        a, b, t = P.CABLE[0]; s = [b[j] - a[j] for j in range(3)]; up = f"({rise} / {n} + {P.SLOPE[i]} * {sag})"; run = f"({far} / {n})"; at = (i + .5) / n - .5
        bones.append({"name": f"part{i}", "pivot": [0, 0, 0], "cubes": [{"origin": [a[0] - 8, a[1] - 8, a[2] - 8], "size": s, "uv": [0, 0]}]})
        moves[f"part{i}"] = {"position": [0, f"16 * ({rise} * {at} - {sag} * {P.DROP[i]})", f"-16 * {far} * {at}"], "rotation": [f"-math.atan2({up}, {run})", 0, 0], "scale": [1, 1, f"math.sqrt({up} * {up} + {run} * {run})"]}
    from PIL import Image
    for id, col, most in (("cable", (30, 30, 34, 255), 20.), ("zip", (176, 184, 192, 255), 50.), ("rope", (206, 172, 112, 255), 34.)):
        w(RP, f"textures/entity/wl/{id}.png", Image.new("RGBA", (64, 32), col))
        if id == "rope":                                       # twisted
            im = Image.new("RGBA", (64, 32)); im.putdata([((150, 118, 70), (206, 172, 112), (190, 156, 98), (222, 192, 134))[(i % 64 + i // 64) % 4] + (255,) for i in range(64 * 32)]); w(RP, "textures/entity/wl/rope.png", im)
        w(RP, "models/entity/wl_cable.geo.json", {"format_version": "1.12.0", "minecraft:geometry": [{"description": {"identifier": "geometry.wl_cable", "texture_width": 64, "texture_height": 32, "visible_bounds_width": 110, "visible_bounds_height": 110, "visible_bounds_offset": [0, 0, 0]}, "bones": bones}]})
        w(RP, "animations/wl_cable.animation.json", {"format_version": "1.8.0", "animations": {"animation.wl_cable.hang": {"loop": True, "bones": moves}}})
        w(RP, f"entity/{id}.entity.json", {"format_version": "1.10.0", "minecraft:client_entity": {"description": {"identifier": f"wl:{id}", "materials": {"default": "entity_alphatest"}, "textures": {"default": f"textures/entity/wl/{id}"}, "geometry": {"default": "geometry.wl_cable"}, "animations": {"hang": "animation.wl_cable.hang"}, "scripts": {"animate": ["hang"]}, "render_controllers": ["controller.render.wl_simple"]}}})
        prop = lambda lo, hi: {"type": "float", "range": [lo, hi], "default": 0.0, "client_sync": True}
        w(BP, f"entities/{id}.json", {"format_version": "1.21.0", "minecraft:entity": {"description": {"identifier": f"wl:{id}", "is_spawnable": False, "is_summonable": True, "properties": {"wl:far": prop(0., most), "wl:rise": prop(-most, most), "wl:sag": prop(0., 4.)}},
            "components": {"minecraft:type_family": {"family": [f"wl_{id}", "inanimate"]}, "minecraft:collision_box": {"width": .1, "height": .1}, "minecraft:health": {"value": 1, "max": 1}, "minecraft:physics": {"has_gravity": False, "has_collision": False}, "minecraft:pushable": {"is_pushable": False, "is_pushable_by_piston": False}, "minecraft:persistent": {},
                "minecraft:damage_sensor": {"triggers": [{"cause": "all", "deals_damage": "no"}]}}}})
    # ---------------------------------------------------------------- the beam of an oil pump. It looks at the well, and rocks while wl:run is 2. Broken (0) it hangs down
    A = P.JACK; names = list(dict.fromkeys(b[2] for l in P.JACKS.values() for b in l)); sheet = Image.new("RGBA", (16 * len(names), 16)); all_tex = {**old, **tex}
    for i, t in enumerate(names): sheet.paste(all_tex[t].convert("RGBA"), (16 * i, 0))
    w(RP, "textures/entity/wl/oil_jack.png", sheet)
    def jack_box(a, b, t):
        s = [b[i] - a[i] for i in range(3)]; u = 16 * names.index(t); f = lambda x, y: {"uv": [u, 0], "uv_size": [min(16, max(1, x)), min(16, max(1, y))]}
        return {"origin": list(a), "size": [round(q, 2) for q in s], "uv": {"north": f(s[0], s[1]), "south": f(s[0], s[1]), "east": f(s[2], s[1]), "west": f(s[2], s[1]), "up": f(s[0], s[2]), "down": f(s[0], s[2])}}
    w(RP, "models/entity/wl_oil_jack.geo.json", {"format_version": "1.12.0", "minecraft:geometry": [{"description": {"identifier": "geometry.wl_oil_jack", "texture_width": 16 * len(names), "texture_height": 16, "visible_bounds_width": 9, "visible_bounds_height": 9, "visible_bounds_offset": [0, 0, 0]}, "bones": [{"name": n, "pivot": [0, 0, 0], "cubes": [jack_box(*b) for b in l]} for n, l in P.JACKS.items()]}]})
    tip = f"(query.property('wl:run') == 0 ? {A['tilt']} : {A['tilt']} * math.sin(variable.rock))"
    w(RP, "animations/wl_oil_jack.animation.json", {"format_version": "1.8.0", "animations": {"animation.wl_oil_jack.rock": {"loop": True, "bones": {"beam": {"rotation": [tip, 0, 0]}, "rod": {"position": [0, f"{A['head']} * math.sin({tip})", 0]}, "arm": {"position": [0, f"{A['tail']} * math.sin({tip})", 0]}}}}})
    w(RP, "entity/oil_jack.entity.json", {"format_version": "1.10.0", "minecraft:client_entity": {"description": {"identifier": "wl:oil_jack", "materials": {"default": "entity_alphatest"}, "textures": {"default": "textures/entity/wl/oil_jack"}, "geometry": {"default": "geometry.wl_oil_jack"}, "animations": {"rock": "animation.wl_oil_jack.rock"},
        "scripts": {"initialize": ["variable.rock = 0.0;"], "pre_animation": [f"variable.rock = variable.rock + (query.property('wl:run') == 2 ? query.delta_time * {360 * 20 / A['time']} : 0.0);"], "animate": ["rock"]}, "render_controllers": ["controller.render.wl_simple"]}}})
    w(BP, "entities/oil_jack.json", {"format_version": "1.21.0", "minecraft:entity": {"description": {"identifier": "wl:oil_jack", "is_spawnable": False, "is_summonable": True, "properties": {"wl:run": {"type": "int", "range": [0, 2], "default": 0, "client_sync": True}}},
        "components": {"minecraft:type_family": {"family": ["wl_oil_jack", "inanimate"]}, "minecraft:collision_box": {"width": .1, "height": .1}, "minecraft:health": {"value": 1, "max": 1}, "minecraft:physics": {"has_gravity": False, "has_collision": False}, "minecraft:pushable": {"is_pushable": False, "is_pushable_by_piston": False}, "minecraft:persistent": {},
            "minecraft:damage_sensor": {"triggers": [{"cause": "all", "deals_damage": "no"}]}}}})
    # ore: a plain block. The script gives out what is in it, so that only a good pickaxe gets something
    for k, im in X.textures().items():
        add(k, im); blocks[f"wl:{k}"] = {"sound": "deepslate" if k == "titanium_ore" else "stone"}; lang.append(f"tile.wl:{k}.name={X.ORE[k]['name']}")
        w(BP, "loot_tables/wl/nothing.json", {"pools": []}); w(BP, f"blocks/{k}.json", {"format_version": FMT, "minecraft:block": {"description": {"identifier": f"wl:{k}", "menu_category": {"category": "nature"}}, "components": {"minecraft:display_name": f"tile.wl:{k}.name", "minecraft:geometry": "minecraft:geometry.full_block", "minecraft:material_instances": {"*": {"texture": f"wl_{k}", "render_method": "opaque"}},
            "minecraft:destructible_by_mining": {"seconds_to_destroy": 15, "item_specific_speeds": [{"item": {"tags": f"q.any_tag('minecraft:{t}_tier') && q.any_tag('minecraft:is_pickaxe')"}, "destroy_speed": s} for t, s in (("stone", 5), ("iron", 1.1), ("diamond", .8), ("netherite", .7))]}, "minecraft:destructible_by_explosion": {"explosion_resistance": 3}, "minecraft:loot": "loot_tables/wl/nothing.json"}}})
    w(BP, "features/titanium.json", {"format_version": "1.17.0", "minecraft:ore_feature": {"description": {"identifier": "wl:titanium"}, "count": X.VEIN["size"], "replace_rules": [{"places_block": "wl:titanium_ore", "may_replace": [{"name": "minecraft:deepslate"}, {"name": "minecraft:tuff"}]}]}})
    w(BP, "feature_rules/titanium_rule.json", {"format_version": "1.21.60", "minecraft:feature_rules": {"description": {"identifier": "wl:titanium_rule", "places_feature": "wl:titanium"}, "conditions": {"placement_pass": "underground_pass", "minecraft:biome_filter": [{"test": "has_biome_tag", "operator": "==", "value": "wl_wasteland"}]},
        "distribution": {"iterations": X.VEIN["count"], "x": {"distribution": "uniform", "extent": [0, 16]}, "y": {"distribution": "uniform", "extent": [X.VEIN["low"], X.VEIN["high"]]}, "z": {"distribution": "uniform", "extent": [0, 16]}}}})
    lang += ["entity.wl:cable.name=Power Cable", "entity.wl:oil_jack.name=Oil Pump", "entity.wl:zip.name=Zip Line", "entity.wl:zip_seat.name=Zip Line", "entity.wl:rc_car.name=RC Car Bomb", "entity.wl:drone.name=Drone"]
    turret = P.TURRET
    cfg = dict(POWER=dict(machines={k: {q: d["power"][q] for q in ("make", "use", "hook", "group")} for k, d in P.MACHINES.items()}, turret=dict(make=0, **turret), belt=dict(P.BELT, push=.09), sorts=P.SORTS, line=P.LINE, sides=P.SIDES, out=P.OUT, reach=P.REACH, chew=P.CHEW, bite=P.BITE, around=P.AROUND, can=P.CAN, tank=P.TANK, bank=P.BANK, back=P.BACK, noise=P.NOISE, charger=P.CHARGER, pump=P.PUMP, tread=P.TREAD, groups=P.GROUPS, orders=P.ORDERS, gate=P.GATE, alarm=P.ALARM, ammo=P.AMMO, sense=P.SENSE, lift=P.LIFT, crush=P.CRUSH, refine=P.REFINE, refineTime=P.REFINE_TIME, plastic=P.PLASTIC, plasticFrom=P.PLASTIC_FROM, canned=P.CANNED, oil=P.OIL, jack=P.JACK, oldRigs=P.old_rigs(), rigLamp=P.RIG["lamp"], medic=P.MEDIC, crushTime=P.CRUSH_TIME, fence=P.FENCE, light=P.LIGHT, sag=P.SAG), KIT_NUKE=P.KIT_NUKE, KIT_POWER=P.KIT, NUKE=dict(rad={**X.RAD, "suit": X.SUIT}, reactor=X.REACTOR, grid=X.GRID, radio=X.RADIO, bunker=X.BUNKER, solid=X.SOLID, ore={k: dict(drop=d["drop"], many=d["many"]) for k, d in X.ORE.items()}))
    return dict(flip=flip, terrain=texd, blocks=blocks, lang=lang, cfg=cfg)
