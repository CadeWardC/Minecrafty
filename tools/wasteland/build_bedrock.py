"""Builds Wasteland_Addon (Bedrock 1.26.70+). Run: python tools/wasteland/build_bedrock.py"""
import json, os, shutil, zipfile
import art, gear, guns
import gadgets
from data import *
import skills

HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, "..", "..", "Wasteland_Addon")
BP, RP = os.path.join(OUT, "Wasteland_BP"), os.path.join(OUT, "Wasteland_RP")
for d in (BP, RP): shutil.rmtree(d, ignore_errors=True)
def w(root, path, data):
    p = os.path.join(root, path); os.makedirs(os.path.dirname(p), exist_ok=True)
    if hasattr(data, "save"): data.save(p); return
    open(p, "w", encoding="utf8", newline="\n").write(data if isinstance(data, str) else json.dumps(data, indent=2) + "\n")

F6 = ("north", "south", "east", "west", "up", "down")
def cube(a, b, tex):
    s = [b[i] - a[i] for i in range(3)]; size = {"north": (s[0], s[1]), "south": (s[0], s[1]), "east": (s[2], s[1]), "west": (s[2], s[1]), "up": (s[0], s[2]), "down": (s[0], s[2])}
    return {"origin": [a[0] - 8, a[1], a[2] - 8], "size": s, "uv": {f: {"uv": [0, 0], "uv_size": list(size[f]), "material_instance": tex if isinstance(tex, str) else tex[f]} for f in F6}}
# ---- items ----
FMT = "1.21.100"
for k, (n, _, stack, _) in ITEMS.items():
    w(BP, f"items/{k}.json", {"format_version": FMT, "minecraft:item": {"description": {"identifier": f"wl:{k}", "menu_category": {"category": "items"}},
        "components": {"minecraft:icon": f"wl_{k}", "minecraft:display_name": {"value": f"item.wl:{k}"}, "minecraft:max_stack_size": stack, **({"minecraft:interact_button": "Throw"} if k in gear.THROWN else {"minecraft:interact_button": "Use", "minecraft:durability": {"max_durability": gadgets.GADGETS[k][2]}} if k in gadgets.GADGETS else {})}}})      # phones get a button for it
import bedrock_gear; bedrock_gear.build(globals())
for k, im in art.items().items(): w(RP, f"textures/items/wl/{k}.png", im)

# ---- guns: one item for every gun and everything that shows on it ----
for g, s, m, u in guns.looks():
    v = guns.vid(g, s, m, u)
    w(BP, f"items/{v}.json", {"format_version": "1.26.30", "minecraft:item": {"description": {"identifier": f"wl:{v}", "menu_category": {"category": "equipment" if v == g else "none"}},
        "components": {"minecraft:icon": f"wl_{v}", "minecraft:display_name": {"value": f"item.wl:{v}"}, "minecraft:max_stack_size": 1, "minecraft:hand_equipped": True, "minecraft:interact_button": "Aim", "minecraft:enchantable": {"slot": "elytra", "value": 0},
            # no use_modifiers: with a use duration somebody who holds the Aim button down is busy using the gun, and a phone or a PC sends no hits until they let go
            # a hit is told to the server wherever it goes, also into the air (like a spear), and the wait after it is how the script notices. The arm hardly swings, because the game drops hits while it does
            "minecraft:piercing_weapon": {"reach": {"min": 0.0, "max": 3.0 if m == "bayonet" else 0.0}}, "minecraft:cooldown": {"category": "wl_trigger", "duration": 0.1, "type": "attack"}, "minecraft:swing_duration": {"value": 0.05}}}})
    w(RP, f"textures/items/wl/{v}.png", guns.side(guns.shape(g, s, m, u)))
import bedrock_guns; bedrock_guns.build(globals())
import foes, bedrock_undead; UN3 = bedrock_undead.build(globals())
import bedrock_cars; UN4 = bedrock_cars.build(globals())
import bedrock_world; UN5 = bedrock_world.build(globals())
import bedrock_people; UN6 = bedrock_people.build(globals()); UN5["cfg"]["WORLD"]["loot"].update(UN6.pop("loot")); UN5["cfg"]["WORLD"]["rolls"] = {**UN5["cfg"]["WORLD"]["rolls"], **bedrock_people.P.ROLLS}; NAMES6, IDS6 = UN6.pop("names"), UN6.pop("ids")
import bedrock_gadgets; bedrock_gadgets.build(globals())
import bedrock_beasts; UN8 = bedrock_beasts.build(globals())
import bedrock_power; UN7 = bedrock_power.build(globals())
import bedrock_gunwall; UN9 = bedrock_gunwall.build(globals())
for U_ in (UN4, UN5, UN6, UN7, UN8, UN9): UN3 = {**UN3, **{k: UN3.get(k, []) + U_[k] if isinstance(U_[k], list) else {**UN3[k], **U_[k]} for k in U_}}
ICONS = [*ITEMS, "turret", *CARS, *(guns.vid(*q) for q in guns.looks())]
w(RP, "textures/item_texture.json", {"resource_pack_name": "wasteland", "texture_name": "atlas.items", "texture_data": {f"wl_{k}": {"textures": f"textures/items/wl/{k}"} for k in [*ICONS, "ui_book", "ui_more"]}})
guns.write_sounds(os.path.join(RP, "sounds/wl"))
w(RP, "sounds/sound_definitions.json", {"format_version": "1.20.20", "sound_definitions": {f"wl.{k}": {"category": "player", "max_distance": 64.0 if k in GUNS else 48.0 if k == "launch" else 16.0, "sounds": [f"sounds/wl/{k}"]} for k in [*GUNS, "dry", "reload_start", "reload_end", "shell", "hit", "silenced", "launch", "blocked", "zap", "spin"]} | {f"wl.{k}": {"category": "hostile", "max_distance": d, "sounds": [f"sounds/wl/{k}"]} for k, d in UN3["sounds"].items()}})

# ---- the benches: real custom blocks here ----
import bedrock_bench
for k, im in art.bench().items(): w(RP, f"textures/blocks/wl/{k}.png", im)
w(RP, "textures/flipbook_textures.json", UN3["flip"])
w(RP, "textures/terrain_texture.json", {"resource_pack_name": "wasteland", "texture_name": "atlas.terrain", "padding": 8, "num_mip_levels": 4, "texture_data": {f"wl_{k}": {"textures": f"textures/blocks/wl/{k}"} for k in art.bench()} | UN3["terrain"]})
for k, b in BENCHES.items():
    parts, tex = art.bench_shape(k); mats = {t: {"texture": f"wl_{k}_{t}", "render_method": "opaque"} for t in tex}
    w(RP, f"models/blocks/{k}.geo.json", {"format_version": "1.21.0", "minecraft:geometry": [{"description": {"identifier": f"geometry.wl_{k}", "texture_width": 16, "texture_height": 16, "visible_bounds_width": 2, "visible_bounds_height": 2.5, "visible_bounds_offset": [0, 0.75, 0]},
        "bones": [{"name": "bench", "pivot": [0, 0, 0], "cubes": [cube((0, 0, 0), (16, 16, 16), {"north": "front", "south": "front", "east": "side", "west": "side", "up": "top", "down": "metal"})] + [cube(*p) for p in parts]}]}]})
    w(BP, f"blocks/{k}.json", {"format_version": "1.26.20", "minecraft:block": {
        "description": {"identifier": f"wl:{k}", "menu_category": {"category": "none" if k == "gun_bench" else "items"}, "traits": {"minecraft:placement_direction": {"enabled_states": ["minecraft:cardinal_direction"], "y_rotation_offset": 180}}},
        "components": {**({"minecraft:loot": "loot_tables/wl/old_bench.json"} if k == "gun_bench" else {}), "minecraft:display_name": f"tile.wl:{k}.name", "minecraft:geometry": f"geometry.wl_{k}", "minecraft:material_instances": {"*": mats["side"], **mats}, "minecraft:destructible_by_mining": {"seconds_to_destroy": 2.5},
            "minecraft:destructible_by_explosion": {"explosion_resistance": 6}, "minecraft:map_color": "#5a6470", **bedrock_bench.opens(k)},
        "permutations": [{"condition": f"q.block_state('minecraft:cardinal_direction') == '{d}'", "components": {"minecraft:transformation": {"rotation": [0, r, 0]}}} for d, r in (("north", 0), ("west", 90), ("south", 180), ("east", 270))]}})
w(RP, "blocks.json", {"format_version": "1.21.40", **{f"wl:{k}": {"sound": "wood" if k == "workbench" else "metal"} for k in BENCHES}, **UN3["blocks"]})

# ---- recipes ----
def ing(k):
    if k in ITEMS: return {"item": f"wl:{k}"}
    return {"coal": {"tag": "minecraft:coals"}, "planks": {"tag": "minecraft:planks"}}.get(k, {"item": "minecraft:" + k})
IDS_OF = lambda k: ing({"copper": "copper_ingot"}.get(k, k))["item"] if k in VANILLA else f"wl:{k}"
def recipe(id, kind, tags, body): w(BP, f"recipes/{id}.json", {"format_version": "1.20.10", f"minecraft:recipe_{kind}": {"description": {"identifier": f"wl:{id}"}, "tags": tags, **body}})
UN = {"unlock": {"context": "AlwaysUnlocked"}}
for id, (res, n, shape, i) in CRAFT.items():
    r = {**ing(res), "count": n} if res in VANILLA else {"item": f"wl:{res}", "count": n}
    if shape: recipe(id, "shaped", ["crafting_table"], {"pattern": shape, "key": {a: ing(b) for a, b in i.items()}, "result": r, **UN})
    else: recipe(id, "shapeless", ["crafting_table"], {"ingredients": [{**ing(k), "count": i.count(k)} for k in dict.fromkeys(i)], "result": r, **UN})
UI9 = bedrock_bench.build(globals())
for src, (res, _) in SMELT.items(): recipe(f"{res}_from_{src}", "furnace", ["furnace", "smoker" if src in FOOD else "blast_furnace"], {"input": IDS_OF(src), "output": f"wl:{res}"})

# ---- scripts ----
COL = {"gold": "§6", "red": "§c", "dark_aqua": "§9", "light_purple": "§5", "aqua": "§3", "green": "§2", "blue": "§1", "yellow": "§6"}
icon = lambda k: f"textures/items/wl/{k}" if k in ITEMS or k in GUNS or k in DEVICES or k in CARS else f"textures/items/{k}"
SALVAGE = {"bucket": "textures/items/bucket_empty", "minecart": "textures/items/minecart_normal", "iron_door": "textures/items/door_iron", "rail": "textures/blocks/rail_normal"}
def fitted(g, s, m, u):
    d = {**{k: v for k, v in guns.stats(g, s).items() if k not in ("scopes", "tip")}, "noise": guns.NOISE[g]}; P = guns.PARTS
    for k in (m, u):
        for q, f in (guns.effects(k) if k != "none" else {}).items(): d[q] = round(d[q] * f, 3)
    return dict(d, base=g, scope=s, muz=m, rail=u, tooltip=guns.tooltip(g, s, m, u), **{q: P[m][q] for q in ("slow", "stab") if m != "none" and q in P[m]})
cfg = dict(UI=bedrock_bench.config(globals()), BENCHES={k: dict(name=b["name"], tip=b["tip"], tabs=b["tabs"]) for k, b in BENCHES.items()}, BENCH_OF=BENCH_OF, NAMES={**NAMES6, **{k: name(k) for k in [*ITEMS, *VANILLA, *GUNS, *DEVICES, *CARS, *BENCHES]}}, IDS={**IDS6, **{k: [f"wl:{k}"] for k in [*ITEMS, *GUNS, *DEVICES, *CARS, *BENCHES]}, **{k: ["minecraft:" + x for x in v[2]] for k, v in VANILLA.items()}},
    TABS=[dict(name=n, color=COL[c], icon="textures/blocks/wl/gun_bench_front" if n == "Benches" else icon(rs[0][0]), recipes=[dict(item=r, n=a, cost=co, label=label(t, r, a, co), ammo=n == "Ammo", icon=f"textures/blocks/wl/{r}_front" if r in BENCHES else SALVAGE.get(next(iter(co)), icon(r)), skill=skills.TAB_SKILL.get(n, "mechanics"), xp=2 * a if n == "Salvage" else skills.craft_xp(co)) for r, a, co in rs]) for t, (n, c, rs) in enumerate(TABS)],
    SCOPES={k: v["name"] for k, v in guns.SCOPES.items()}, HEADS=[f"wl:{k}" for k in [*bedrock_undead.MOBS, "raider", "heavy", *foes.BANDITS, *foes.BOSSES]] + ["minecraft:" + x for x in "zombie husk drowned zombie_villager zombie_villager_v2 skeleton stray bogged wither_skeleton villager villager_v2 wandering_trader pillager vindicator evocation_illager witch piglin piglin_brute zombie_pigman".split()],
    GUNS={f"wl:{guns.vid(g, s, m, u)}": fitted(g, s, m, u) for g, s, m, u in guns.looks()}, CHEM=CHEM, PARTS={k: {**d, "does": guns.effects(k)} for k, d in guns.PARTS.items()}, HEARD=guns.HEARD, SPECIAL=guns.SPECIAL, FOUND=guns.FOUND, OWN=dict(plain=guns.PLAINLY, spin=guns.SPIN, burn=guns.FLAME["burn"], screens=bedrock_guns.SCREENS, ammo=bedrock_guns.AMMO, **{"raise": bedrock_guns.LENS_AT}, modes=bedrock_guns.MODES, burst=guns.BURST, chord=guns.CHORD, early=guns.EARLY), BOMBS=dict(kinds={**gear.BOMBS, "missile": gear.MISSILE}, thrown=gear.THROWN, wait=gear.WAIT, fly=gear.FLY), KIT_OIL=gear.KIT, KIT_GADGETS=gadgets.KIT, GADGETS=dict(range=gadgets.RANGE, near=gadgets.NEAR, charge=gadgets.CHARGE, turn=gadgets.TURN, car=gadgets.CAR, drone=gadgets.DRONE, blast=gadgets.BLAST, watch=gadgets.WATCH, cam=gadgets.CAM, zip=gadgets.ZIP),
    DROPS={f"minecraft:{m}": dict(item=k, chance=c / 100, min=a, max=b, byPlayer=k == "scrap") for m, (k, c, a, b) in DROPS.items()}, **UN3["cfg"],
    SKILLS={k: dict(name=d["name"], color=d["bedrock"], how=d["how"], perks=d["perks"]) for k, d in skills.SKILLS.items()}, SKILL_RULES=dict(max=skills.MAX, need=skills.NEED, xp=skills.XP, ammo=skills.AMMO, death=skills.DEATH, sneak=skills.SNEAK, share=skills.SHARE, step=skills.STEP, ground=["minecraft:" + b for b in skills.GROUND], ores={f"wl:{k}_ore": ["wl:" + skills.ORES[k][0], 1, 2] for k in ("titanium", "uranium")} | {"minecraft:" + b: ["minecraft:" + d, n, t] for k, (d, n, t) in skills.ORES.items() if k not in ("titanium", "uranium") for b in [*skills.ore_blocks(k), *(["lit_" + x for x in skills.ore_blocks(k)] if k == "redstone" else [])]}, picks=[[f"minecraft:{m}_pickaxe" for m in p] for p in skills.PICKS]))
cfg["FOES"] = dict(CAMP=foes.CAMP, TOWER=foes.TOWER, S=foes.S, KIND=foes.KIND, GUNPOST=foes.GUNPOST, BANDITS={k: dict(tough=b.get("tough", 0)) for k, b in foes.BANDITS.items()}, BOSSES=foes.BOSSES, RANK=foes.RANK, TRAITS={k: {"red": "§c", "green": "§a", "gray": "§7", "yellow": "§e", "dark_green": "§2", "gold": "§6"}[c] + n for k, (n, c) in foes.TRAITS.items()}, AURA=foes.AURA, MOVES=foes.MOVES, HEART=foes.HEART, BOSS_XP=foes.BOSS_XP, posts=foes.POSTS, holders=foes.HOLDERS)
cfg["SLOW"] = [dict(every=0, less=0), dict(every=3, less=33), dict(every=2, less=50)]      # slow aim: the view stands still for one tick out of so many
cfg["GRID"] = [r for t in cfg["TABS"] if t["name"] in GRIDS for r in t["recipes"]]
w(BP, "scripts/config.js", "// Generated from tools/wasteland/data.py\n" + "\n".join(f"export const {k} = {json.dumps(v, ensure_ascii=False)};" for k, v in cfg.items()) + "\n")
for f in ("main.js", "bench.js", "drops.js", "guns.js", "gear.js", "undead.js", "beasts.js", "defense.js", "power.js", "sort.js", "nuclear.js", "cars.js", "fly.js", "skills.js", "world.js", "roster.js", "havens.js", "trade.js", "survivors.js", "raid.js", "gadgets.js", "util.js", "rope.js", "belts.js", "gunwall.js", "boss.js", "places.js", "slow.js"): w(BP, f"scripts/{f}", open(os.path.join(HERE, "scripts", f), encoding="utf8").read())

# ---- texts and manifests ----
w(RP, "texts/en_US.lang", "\n".join([f"item.wl:{k}={v[0]}" for k, v in ITEMS.items()] + [f"item.wl:{guns.vid(*q)}={GUNS[q[0]]['name']}" for q in guns.looks()] + [f"tile.wl:{k}.name={b['name']}" for k, b in BENCHES.items()] + UN3["lang"] + UI9) + "\n")
for r in (BP, RP): w(r, "texts/languages.json", ["en_US"]); w(r, "pack_icon.png", art.icon())
w(BP, "texts/en_US.lang", "pack.name=Wasteland\n")
U = "c41b7e60-3f0a-4d92-9b1{}-6a7d20e5f1a{}"; EV = [1, 26, 70]; V = [0, 15, 1]    # raise V for every release, or Minecraft refuses the import as a duplicate
w(BP, "manifest.json", {"format_version": 2, "header": {"name": "Wasteland (Behavior)", "description": "Co-op wasteland survival", "uuid": U.format(1, 1), "version": V, "min_engine_version": EV},
    "modules": [{"type": "data", "uuid": U.format(1, 2), "version": V}, {"type": "script", "language": "javascript", "entry": "scripts/main.js", "uuid": U.format(1, 3), "version": V}],
    "dependencies": [{"module_name": "@minecraft/server", "version": "2.12.0"}, {"module_name": "@minecraft/server-ui", "version": "2.4.0"}, {"uuid": U.format(2, 1), "version": V}]})
w(RP, "manifest.json", {"format_version": 2, "header": {"name": "Wasteland (Resources)", "description": "Wasteland models and textures", "uuid": U.format(2, 1), "version": V, "min_engine_version": EV}, "modules": [{"type": "resources", "uuid": U.format(2, 2), "version": V}]})
with zipfile.ZipFile(os.path.join(OUT, "Wasteland.mcaddon"), "w", zipfile.ZIP_DEFLATED) as z:
    for r in (BP, RP):
        for d, _, fs in os.walk(r):
            for f in fs: z.write(os.path.join(d, f), os.path.relpath(os.path.join(d, f), OUT))
print("bedrock built:", sum(len(f) for _, _, f in os.walk(OUT)), "files")
