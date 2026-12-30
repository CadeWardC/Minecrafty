"""Builds Wasteland_Datapack and Wasteland_ResourcePack (Java 26.2 to 26.4.1). Run: python tools/wasteland/build_java.py
Needs Minecraft 26.2 and 26.4.1 installed: mob loot tables are copied from the game so vanilla drops stay as they are."""
import copy, json, os, shutil, zipfile
import art, gear, guns
from data import *
from power import AMMO
import java_skills, skills
from gadgets import GADGETS

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
DP, RP = os.path.join(ROOT, "Wasteland_Datapack"), os.path.join(ROOT, "Wasteland_ResourcePack")
from versions import VERSIONS
OV = "since_26_3"                                    # overlay: loot syntax and blast furnace times changed in 26.3
for d in (DP, RP): shutil.rmtree(d, ignore_errors=True)
def w(root, path, data):
    p = os.path.join(root, path); os.makedirs(os.path.dirname(p), exist_ok=True)
    if hasattr(data, "save"): data.save(p); return
    if "/models/" in path and isinstance(data, dict): assert all(-16 <= q <= 32 for e in data.get("elements", ()) for t in ("from", "to") for q in e[t]), path + ": the game doesn't load models this big"
    open(p, "w", encoding="utf8", newline="\n").write(data if isinstance(data, str) else json.dumps(data, indent=2) + "\n")
def fn(path, text): w(DP, f"data/{NS}/function/{path}.mcfunction", "\n".join(l.strip() for l in text.strip().split("\n")) + "\n")
J = json.dumps
def T(text, color="white", **k): return J({"text": text, "color": color, **k})

# ---------------------------------------------------------------- items
def comps(k):
    if k in GUNS: return gun_comps(k, "none")
    if k in DEVICES:                                 # placed the same way as the bench
        return {**BENCH_COMPS, "minecraft:item_name": {"text": DEVICES[k]["name"]}, "minecraft:item_model": f"{NS}:{'turret_item' if k == 'turret' else k}", "minecraft:lore": [{"text": DEVICES[k]["tip"], "color": "gray", "italic": False}], "minecraft:custom_data": {NS: k},
                "minecraft:max_stack_size": 16 if k == "turret" else 64, "minecraft:entity_data": {"id": "minecraft:marker", "Tags": ["wl.put", f"wl.k_{k}"]}}
    if k in CARS: return {**BENCH_COMPS, "minecraft:item_name": {"text": CARS[k]["name"]}, "minecraft:item_model": f"{NS}:{k}_item", "minecraft:lore": [{"text": CARS[k]["tip"], "color": "gray", "italic": False}, {"text": "Place it, park it at a Charging Station, right-click to get in" if CARS[k].get("electric") else "Place it, fill it with a Fuel Can, right-click to get in", "color": "gray", "italic": False}],
                          "minecraft:custom_data": {NS: k}, "minecraft:max_stack_size": 1, "minecraft:entity_data": {"id": "minecraft:marker", "Tags": ["wl.put_car", f"wl.k_{k}"], "data": {"hp": CARS[k]["hp"], "fuel": 0}}}
    n, base, stack, tip = ITEMS[k]
    if k in PIECES:
        a = PIECES[k]; return {"minecraft:item_name": {"text": n}, "minecraft:item_model": f"{NS}:{k}", "minecraft:lore": [{"text": tip, "color": "gray", "italic": False}], "minecraft:custom_data": {NS: k}, "minecraft:max_stack_size": 1, "minecraft:max_damage": a["wear"], "minecraft:damage": 0, "minecraft:rarity": "common", "!minecraft:jukebox_playable": {},
            "minecraft:equippable": {"slot": a["slot"], "asset_id": f"{NS}:{a['set']}_armor", "equip_sound": "minecraft:item.armor.equip_leather"}, "minecraft:attribute_modifiers": [{"type": "minecraft:armor", "id": f"{NS}:armor_{a['slot']}", "amount": a["points"], "operation": "add_value", "slot": a["slot"]}]}
    if k == "gun_wall": return {**BENCH_COMPS, "minecraft:item_name": {"text": n}, "minecraft:item_model": f"{NS}:gun_wall", "minecraft:lore": [{"text": tip, "color": "gray", "italic": False}], "minecraft:custom_data": {NS: k}, "minecraft:entity_data": {"id": "minecraft:marker", "Tags": ["wl.gwput"]}}
    if k in GADGETS: return {**{q: v for q, v in comps_plain(k).items() if q != "minecraft:custom_data"}, "minecraft:custom_data": {NS: k, "gadget": k}, "minecraft:max_damage": GADGETS[k][2], "minecraft:damage": 0, "minecraft:consumable": {"consume_seconds": 100000, "animation": "none", "has_consume_particles": False}}
    if k in gear.THROWN: return {**{q: v for q, v in comps_plain(k).items() if q != "minecraft:custom_data"}, "minecraft:custom_data": {NS: k, "bomb": k}, "minecraft:consumable": {"consume_seconds": 100000, "animation": "none", "has_consume_particles": False}, "minecraft:use_effects": {"can_sprint": True, "speed_multiplier": 1.0}}
    return comps_plain(k)
def comps_plain(k):
    n, base, stack, tip = ITEMS[k]; tip = guns.SCOPES.get(k, {}).get("java", tip)
    return {**({"minecraft:consumable": {"consume_seconds": 1, "animation": "none", "sound": "minecraft:block.anvil.hit", "has_consume_particles": False}} if k == "repair_kit" else {"minecraft:consumable": {"consume_seconds": MEDS[k]["time"], "animation": "bow", "sound": "minecraft:item.armor.equip_leather", "has_consume_particles": False, "on_consume_effects": [{"type": "minecraft:apply_effects", "effects": [{"id": "minecraft:" + e, "amplifier": a, "duration": t, "show_particles": False} for e, a, t in MEDS[k]["effects"]]}]}} if k in MEDS else {}),
            "minecraft:item_name": {"text": n}, "minecraft:item_model": f"{NS}:{k}", "minecraft:lore": [{"text": tip, "color": "gray", "italic": False}],
            "minecraft:custom_data": {NS: k}, "minecraft:max_stack_size": stack, "minecraft:rarity": "common", "!minecraft:jukebox_playable": {}}
def gun_base(g, s): return "spyglass" if s in guns.GLASS else "music_disc_5"      # the strongest scopes use the spyglass view
def gun_comps(g, s, ammo=0, m="none", u="none", more=(), kind="none"):
    seen = {q: next((k for k in more if guns.PARTS[k]["slot"] == p), "none") for p, q in guns.SLOTS.items() if p in ("mag", "trigger", "charm")}
    c = {"minecraft:item_name": {"text": GUNS[g]["name"]}, "minecraft:item_model": f"{NS}:{guns.vid(g, s, m, u)}", "minecraft:lore": [{"text": x, "color": "gray", "italic": False} for x in guns.tooltip(g, s, m, u, more)],
         "minecraft:custom_data": {NS: g, "gun": {"id": g, "scope": s, "ammo": ammo, "mz": m, "rail": u, **seen, "kind": kind}}, "minecraft:max_stack_size": 1, "minecraft:rarity": "common", "minecraft:use_effects": {"can_sprint": True, "speed_multiplier": 1.0}}
    if m == "bayonet": c["minecraft:attribute_modifiers"] = [{"type": "minecraft:attack_damage", "id": f"{NS}:stab", "amount": guns.PARTS[m]["stab"] - 1, "operation": "add_value", "slot": "mainhand"}, {"type": "minecraft:attack_speed", "id": f"{NS}:stab_speed", "amount": -2, "operation": "add_value", "slot": "mainhand"}]
    c.update(guns.trigger(m))
    if s not in guns.GLASS: c.update({"minecraft:consumable": {"consume_seconds": 100000, "animation": "none", "has_consume_particles": False}, "!minecraft:jukebox_playable": {}})
    return c
# a bench item is a spawn egg that "spawns" a marker; the marker then turns into the bench. The Gunsmithing Bench has no tag of its own: it came first, and goes on a wall now
BENCH_ID = "minecraft:bat_spawn_egg"
import benches
BENCH_COMPS = {"minecraft:item_name": {"text": BENCHES["gun_bench"]["name"]}, "minecraft:item_model": f"{NS}:gun_bench", "minecraft:lore": [{"text": BENCHES["gun_bench"]["tip"], "color": "gray", "italic": False}, {"text": benches.PICK_UP["java"], "color": "gray", "italic": False}], "minecraft:rarity": "common",
               "minecraft:custom_data": {NS: "gun_bench"}, "minecraft:max_stack_size": 16, "minecraft:entity_data": {"id": "minecraft:marker", "Tags": ["wl.place"]}}
def bench_comps(k):
    if k == "gun_bench": return BENCH_COMPS
    return {**BENCH_COMPS, "minecraft:item_name": {"text": BENCHES[k]["name"]}, "minecraft:item_model": f"{NS}:{k}", "minecraft:lore": [{"text": BENCHES[k]["tip"], "color": "gray", "italic": False}, BENCH_COMPS["minecraft:lore"][1]],
            "minecraft:custom_data": {NS: k}, "minecraft:entity_data": {"id": "minecraft:marker", "Tags": ["wl.place", "wl.b", f"wl.b_{k}"]}}
def stack(k, n=1):
    if k in BENCHES: return {"id": BENCH_ID, "count": n, "components": bench_comps(k)}
    if k in DEVICES or k in CARS: return {"id": BENCH_ID, "count": n, "components": comps(k)}
    if k in GUNS or k in ITEMS: return {"id": "minecraft:" + ("music_disc_5" if k in GUNS else ITEMS[k][1]), "count": n, "components": comps(k)}
    return {"id": VANILLA[k][1], "count": n}
def arg(k):                                          # item as a /give argument
    s = stack(k); return s["id"] + compstr(s.get("components"))
def compstr(c): return ("[" + ",".join(a if a[0] == "!" else f"{a}={J(b)}" for a, b in c.items()) + "]") if c else ""
def pred(k): return VANILLA[k][1] if k in VANILLA else f'*[minecraft:custom_data~{{{NS}:"{k}"}}]'       # any base item: some were another one in older versions

# ---------------------------------------------------------------- recipes
def ing(k):
    if k in ITEMS: return "minecraft:" + ITEMS[k][1]
    return VANILLA[k][1] if k in VANILLA else {"planks": "#minecraft:planks"}.get(k, "minecraft:" + k)
bases = [ITEMS[k][1] for k in {x for _, _, _, i in CRAFT.values() for x in (i.values() if isinstance(i, dict) else i)} | set(SMELT) if k in ITEMS]
assert len(bases) == len(set(bases)) and "music_disc_5" not in bases, "recipe ingredients need a base item of their own"
ALL = []
def recipe(id, r, root=""):
    if not root: ALL.append(f"{NS}:{id}")
    w(DP, f"{root}data/{NS}/recipe/{id}.json", r)
for id, (res, n, shape, i) in CRAFT.items():
    if shape: recipe(id, {"type": "minecraft:crafting_shaped", "category": "misc", "pattern": shape, "key": {a: ing(b) for a, b in i.items()}, "result": stack(res, n)})
    else: recipe(id, {"type": "minecraft:crafting_shapeless", "category": "misc", "ingredients": [ing(x) for x in i], "result": stack(res, n)})
for src, (res, xp) in SMELT.items():
    r = {"category": "misc", "group": f"{NS}_{res}", "ingredient": ing(src), "result": stack(res), "experience": xp}
    recipe(f"{res}_smelting_{src}", {"type": "minecraft:smelting", "cookingtime": 200, **r})
    fast = "smoking" if src in FOOD else "blasting"
    recipe(f"{res}_{fast}_{src}", {"type": f"minecraft:{fast}", "cookingtime": 100, **r})
    recipe(f"{res}_{fast}_{src}", {"type": f"minecraft:{fast}", "cookingtime": 200, **r}, OV + "/")   # 26.3+: time before the 2x speed
w(DP, f"data/{NS}/advancement/joined.json", {"criteria": {"tick": {"trigger": "minecraft:tick"}}, "rewards": {"function": f"{NS}:joined", "recipes": ALL}})

# ---------------------------------------------------------------- mob drops, added to the game's own loot tables
def pool(k, chance, lo, hi, new):
    cond = [("random_chance", {"chance": chance / 100})] + ([("killed_by_player", {})] if k == "scrap" else [])
    mods = ([("set_components", {"components": comps(k)})] if k in ITEMS or k in GUNS or k in DEVICES else []) + [("set_count", {"count": {"type": "minecraft:uniform", "min": lo, "max": hi}})]
    c, m = "type" if new else "condition", "type" if new else "function"
    conds, mods = [{c: "minecraft:" + a, **b} for a, b in cond], [{m: "minecraft:" + a, **b} for a, b in mods]
    e = {"type": "minecraft:item", "name": "minecraft:" + (ITEMS[k][1] if k in ITEMS else "music_disc_5" if k in GUNS else stack(k)["id"].split(":")[1] if k in DEVICES else k), "modifier" if new else "functions": mods}
    return {"rolls": 1, "entries": [e], **({"condition": conds[0] if len(conds) == 1 else {"type": "minecraft:all_of", "terms": conds}} if new else {"conditions": conds})}
for ver, root in (("26.2", ""), ("26.4.1", OV + "/")):
    with zipfile.ZipFile(os.path.join(VERSIONS, ver, ver + ".jar")) as z:
        for mob, d in DROPS.items():
            t = json.loads(z.read(f"data/minecraft/loot_table/entities/{mob}.json")); t["pools"].append(pool(*d, bool(root))); w(DP, f"{root}data/minecraft/loot_table/entities/{mob}.json", t)

# ---------------------------------------------------------------- core
fn("load", """
# a big base takes more commands in a tick than the game allows at first
gamerule max_command_sequence_length 1000000
scoreboard objectives add wl.v dummy
scoreboard objectives add wl.use trigger
scoreboard objectives add wl.made dummy
scoreboard objectives add wl.want dummy
scoreboard players set #90 wl.v 90
scoreboard players set #180 wl.v 180
function wl:gun/load
function wl:undead/load
function wl:power/load
function wl:car/load
function wl:skill/load
function wl:world/load
function wl:raid/load
function wl:nuke/load
function wl:gad/load
function wl:foe/load
function wl:belt/load
function wl:gw/load
function wl:gun/slow_load
function wl:tower/load
""")
fn("tick", """
scoreboard players enable @a wl.use
execute as @a[scores={wl.use=900..949}] at @s run function wl:boss/click
execute as @a[scores={wl.use=200..899}] at @s run function wl:trade/click
execute as @a[scores={wl.use=1..}] at @s run function wl:bench/click
function wl:gun/tick
function wl:gun/slow_tick
function wl:undead/tick
function wl:foe/tick
function wl:power/tick
function wl:belt/tick
function wl:gw/tick
function wl:car/tick
execute as @e[type=marker,tag=wl.place] at @s align xyz positioned ~.5 ~ ~.5 run function wl:bench/place
execute as @e[type=interaction,tag=wl.bench] at @s run function wl:bench/tick
scoreboard players add #bench wl.v 1
execute if score #bench wl.v matches 20.. run function wl:bench/slow
function wl:skill/tick
function wl:world/tick
function wl:raid/tick
function wl:nuke/tick
function wl:gad/tick
""")
fn("joined", f'''
tellraw @s ["",{T("Wasteland","gold",bold=True)},{T(": make ","gray")},{T("steel","white")},{T(" by smelting iron mixed with coal, or bundles of scrap. Then craft a ","gray")},{T(BENCHES["workbench"]["name"],"yellow")},{T(" from scrap: every other bench is made there. Your recipe book has the recipes.","gray")}]
tellraw @s [{T("You get better at what you do. See your ","gray")},{J({"text":"[Skills]","color":"yellow","click_event":{"action":"run_command","command":"trigger wl.skills"}})},{T(" any time with /trigger wl.skills. Dying costs you levels.","gray")}]
tellraw @s [{T("Your view turns too fast while you aim? Try ","gray")},{J({"text":"[Slow aim]","color":"yellow","click_event":{"action":"run_command","command":"trigger wl.slow_aim"}})},{T(", or /trigger wl.slow_aim. The same again turns it off.","gray")}]
''')
fn("kit", "# testing: hands you every bench and enough material to try everything\n" + "\n".join(f"give @s {arg(k)} {n}" for k, n in dict(**{k: 1 for k in BENCHES if k != "gun_bench"}, gun_wall=1, steel=64, scrap=64, fat=16, empty_can=4, crude_oil=4, gunpowder=32).items()))
for t, f in (("load", "load"), ("tick", "tick")): w(DP, f"data/minecraft/tags/function/{t}.json", {"values": [f"{NS}:{f}"]})

sneak = {"entity": "this", "predicate": {"minecraft:flags": {"is_sneaking": True}}}
w(DP, f"data/{NS}/predicate/sneaking.json", {"condition": "minecraft:entity_properties", **sneak})
w(DP, f"{OV}/data/{NS}/predicate/sneaking.json", {"type": "minecraft:entity_properties", **sneak})

# ---------------------------------------------------------------- menus. Clicks arrive as /trigger wl.use: CH = the Chemistry Station, CODE + i = recipe i
def btn(label, code, tip, width=190): return f'{{label:{label},tooltip:{tip},width:{width},action:{{type:"minecraft:run_command",command:"trigger wl.use set {code}"}}}}'
def dialog(title, body, actions, cols, exit, after="none"): return (f'dialog show @s {{type:"minecraft:multi_action",title:{title},body:[' + ",".join(f'{{type:"minecraft:plain_message",contents:{b},width:400}}' for b in body) +
    f'],pause:false,after_action:"{after}",columns:{cols},exit_action:{exit},actions:[{",".join(actions)}]}}')
CODE = 1000            # a click on recipe i is CODE + i
cost = lambda c: ", ".join(f"{n} {name(k)}" for k, n in c.items())
can = lambda c: " ".join(f"if score #{k} wl.v matches {n}.." for k, n in c.items())
CH = 2 + [n for n, _, _ in TABS].index(CHEM); tn, col, rs = TABS[CH - 2]
mats = list(dict.fromkeys(k for _, _, c in rs for k in c)); mine = [(i, r) for i, r in enumerate(RECIPES) if r[0] == CH - 2]
fn("bench/chem", f"""
execute unless entity @e[type=item_display,tag=wl.d_chem,tag=wl.on,distance=..8] run title @s actionbar {T("You need to be next to a chemistry station with power", "red")}
execute unless entity @e[type=item_display,tag=wl.d_chem,tag=wl.on,distance=..8] run return run dialog clear @s
data modify storage wl:ui d.msg set value " "
data modify storage wl:ui d.col set value "gray"
execute if score #use wl.v matches {CH} run function wl:bench/tab_chem
""" + "\n".join(f"execute if score #use wl.v matches {CODE + i} run function wl:bench/craft_{i}" for i, _ in mine))
fn("bench/count_chem", "\n".join(f"execute store result storage wl:ui d.{k} int 1 store result score #{k} wl.v run clear @s {pred(k)} 0" for k in mats))
fn("bench/tab_chem", "function wl:bench/count_chem\n" + "\n".join(f'data modify storage wl:ui d.c{i} set value "dark_gray"\nexecute {can(c)} run data modify storage wl:ui d.c{i} set value "white"' for i, (_, _, _, c) in mine) + "\nfunction wl:bench/show_chem with storage wl:ui d")
have = "[" + T("You have:  ", "gray") + "," + ",".join(f'{T(name(k) + " ", "gray")},{{text:"$({k})   ",color:"yellow"}}' for k in mats) + "]"
fn("bench/show_chem", "$" + dialog(T(tn, col, bold=True), [have, '{text:"$(msg)",color:"$(col)"}'], [btn(f'{{text:{J(label(CH - 2, r, n, c))},color:"$(c{i})"}}', CODE + i, T("Needs " + cost(c), "gray")) for i, (_, r, n, c) in mine], 2, f'{{label:{T("Close")}}}'))
for i, (_, r, n, c) in mine:
    made = name(r) + (f" x{n}" if n > 1 else "")
    fn(f"bench/craft_{i}", f"""
    function wl:bench/count_chem
    execute {can(c)} run return run function wl:bench/make_{i}
    data modify storage wl:ui d.msg set value {J("Not enough. " + made + " needs " + cost(c))}
    data modify storage wl:ui d.col set value "red"
    playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
    function wl:bench/tab_chem
    """)
    fn(f"bench/pay_{i}", "\n".join(f"clear @s {pred(k)} {x}" for k, x in c.items()))
    fn(f"bench/make_{i}", f"""
    {java_skills.lucky("save")}
    execute if score #lucky wl.v matches 0 run function wl:bench/pay_{i}
    give @s {arg(r)} {n}
    data modify storage wl:ui d.msg set value {J("Made " + made)}
    execute if score #lucky wl.v matches 1 run data modify storage wl:ui d.msg set value {J("Made " + made + " and kept the materials")}
    scoreboard players set #xp wl.v {skills.craft_xp(c)}
    function wl:skill/gain_mechanics
    data modify storage wl:ui d.col set value "green"
    playsound minecraft:block.smithing_table.use block @a ~ ~ ~ .8 1
    function wl:bench/tab_chem
    """)
import java_bench; java_bench.build(globals())
import java_gunwall; java_gunwall.build(globals())
import java_slow; java_slow.build(globals())
import java_guns; java_guns.build(globals())
import java_undead; java_undead.build(globals())
import java_beasts; java_beasts.build(globals())
import java_gear; java_gear.build(globals())
import java_power; java_power.build(globals())
import java_belts; java_belts.build(globals())
import java_cars; java_cars.build(globals())
java_skills.build(globals())
import java_people; java_people.build(globals())
import java_foes; java_foes.build(globals())
import java_world; java_world.build(globals())
import java_nuclear; java_nuclear.build(globals())
import java_gadgets; java_gadgets.build(globals())

# ---------------------------------------------------------------- resource pack
for k, im in art.items().items():
    w(RP, f"assets/{NS}/textures/item/{k}.png", im)
    w(RP, f"assets/{NS}/models/item/{k}.json", {"parent": "minecraft:item/generated", "textures": {"layer0": f"{NS}:item/{k}"}})
    w(RP, f"assets/{NS}/items/{k}.json", {"model": {"type": "minecraft:model", "model": f"{NS}:item/{k}"}})
for k, im in art.bench().items(): w(RP, f"assets/{NS}/textures/block/{k}.png", im)
face = lambda t: {"texture": "#" + t, "uv": [0, 0, 16, 16]}
def part(a, b, t): return {"from": a, "to": b, "faces": {f: {"texture": "#" + t, "uv": [0, 0, u, v]} for f, u, v in (("north", b[0]-a[0], b[1]-a[1]), ("south", b[0]-a[0], b[1]-a[1]), ("east", b[2]-a[2], b[1]-a[1]), ("west", b[2]-a[2], b[1]-a[1]), ("up", b[0]-a[0], b[2]-a[2]))}}
for k in BENCHES:
    parts, tex = art.bench_shape(k)
    w(RP, f"assets/{NS}/models/block/{k}.json", {"parent": "minecraft:block/block", "textures": {"particle": "#side", **{t: f"{NS}:block/{k}_{t}" for t in tex}},
        "elements": [{"from": [0, 0, 0], "to": [16, 16, 16], "faces": {"up": face("top"), "down": face("metal"), "north": face("front"), "south": face("front"), "east": face("side"), "west": face("side")}}] + [part(*p) for p in parts]})
    w(RP, f"assets/{NS}/items/{k}.json", {"model": {"type": "minecraft:model", "model": f"{NS}:block/{k}"}})

w(DP, "pack.mcmeta", {"pack": {"description": "Wasteland: co-op survival (26.2 to 26.4.1)", "min_format": [107, 1], "max_format": 129}, "overlays": {"entries": [{"directory": OV, "min_format": 121, "max_format": 129}]}})
w(RP, "pack.mcmeta", {"pack": {"description": "Wasteland models and textures (26.2 to 26.4.1)", "min_format": 88, "max_format": 104}})
for r in (DP, RP): art.icon().save(os.path.join(r, "pack.png"))
print("java built:", sum(len(f) for _, _, f in os.walk(DP)), "datapack files,", sum(len(f) for _, _, f in os.walk(RP)), "resource files")
