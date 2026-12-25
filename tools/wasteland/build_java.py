"""Builds Wasteland_Datapack and Wasteland_ResourcePack (Java 26.2 to 26.4.1). Run: python tools/wasteland/build_java.py
Needs Minecraft 26.2 and 26.4.1 installed: mob loot tables are copied from the game so vanilla drops stay as they are."""
import copy, json, os, shutil, zipfile
import art, gear, guns
from data import *
from power import AMMO
import java_skills, skills

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
DP, RP = os.path.join(ROOT, "Wasteland_Datapack"), os.path.join(ROOT, "Wasteland_ResourcePack")
from versions import VERSIONS
OV = "since_26_3"                                    # overlay: loot syntax and blast furnace times changed in 26.3
for d in (DP, RP): shutil.rmtree(d, ignore_errors=True)
def w(root, path, data):
    p = os.path.join(root, path); os.makedirs(os.path.dirname(p), exist_ok=True)
    if hasattr(data, "save"): data.save(p); return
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
    if k in gear.THROWN: return {**{q: v for q, v in comps_plain(k).items() if q != "minecraft:custom_data"}, "minecraft:custom_data": {NS: k, "bomb": k}, "minecraft:consumable": {"consume_seconds": 100000, "animation": "none", "has_consume_particles": False}, "minecraft:use_effects": {"can_sprint": True, "speed_multiplier": 1.0}}
    return comps_plain(k)
def comps_plain(k):
    n, base, stack, tip = ITEMS[k]
    return {**({"minecraft:consumable": {"consume_seconds": 1, "animation": "none", "sound": "minecraft:block.anvil.hit", "has_consume_particles": False}} if k == "repair_kit" else {"minecraft:consumable": {"consume_seconds": MEDS[k]["time"], "animation": "bow", "sound": "minecraft:item.armor.equip_leather", "has_consume_particles": False, "on_consume_effects": [{"type": "minecraft:apply_effects", "effects": [{"id": "minecraft:" + e, "amplifier": a, "duration": t, "show_particles": False} for e, a, t in MEDS[k]["effects"]]}]}} if k in MEDS else {}),
            "minecraft:item_name": {"text": n}, "minecraft:item_model": f"{NS}:{k}", "minecraft:lore": [{"text": tip, "color": "gray", "italic": False}],
            "minecraft:custom_data": {NS: k}, "minecraft:max_stack_size": stack, "minecraft:rarity": "common", "!minecraft:jukebox_playable": {}}
def gun_base(g, s): return "spyglass" if s == "sniper" else "music_disc_5"      # the sniper scope uses the spyglass view
def gun_comps(g, s, ammo=0, m=0, u="none", big=0, kind="none"):
    c = {"minecraft:item_name": {"text": GUNS[g]["name"]}, "minecraft:item_model": f"{NS}:{guns.vid(g, s, m, u)}", "minecraft:lore": [{"text": x, "color": "gray", "italic": False} for x in guns.tooltip(g, s, m, u, big)],
         "minecraft:custom_data": {NS: g, "gun": {"id": g, "scope": s, "ammo": ammo, "sil": m, "rail": u, "big": big, "kind": kind}}, "minecraft:max_stack_size": 1, "minecraft:rarity": "common", "minecraft:use_effects": {"can_sprint": True, "speed_multiplier": 1.0}}
    if s != "sniper": c.update({"minecraft:consumable": {"consume_seconds": 100000, "animation": "none", "has_consume_particles": False}, "!minecraft:jukebox_playable": {}})
    return c
# the bench item is a spawn egg that "spawns" a marker; the marker then turns into the bench
BENCH_ID = "minecraft:bat_spawn_egg"
BENCH_COMPS = {"minecraft:item_name": {"text": BENCH[0]}, "minecraft:item_model": f"{NS}:gun_bench", "minecraft:lore": [{"text": BENCH[1], "color": "gray", "italic": False}], "minecraft:rarity": "common",
               "minecraft:custom_data": {NS: "gun_bench"}, "minecraft:max_stack_size": 16, "minecraft:entity_data": {"id": "minecraft:marker", "Tags": ["wl.place"]}}
def stack(k, n=1):
    if k == "gun_bench": return {"id": BENCH_ID, "count": n, "components": BENCH_COMPS}
    if k in DEVICES or k in CARS: return {"id": BENCH_ID, "count": n, "components": comps(k)}
    if k in GUNS or k in ITEMS: return {"id": "minecraft:" + ("music_disc_5" if k in GUNS else ITEMS[k][1]), "count": n, "components": comps(k)}
    return {"id": VANILLA[k][1], "count": n}
def arg(k):                                          # item as a /give argument
    s = stack(k); return s["id"] + compstr(s.get("components"))
def compstr(c): return ("[" + ",".join(a if a[0] == "!" else f"{a}={J(b)}" for a, b in c.items()) + "]") if c else ""
def pred(k): return f'minecraft:{ITEMS[k][1]}[minecraft:custom_data~{{{NS}:"{k}"}}]' if k in ITEMS else VANILLA[k][1]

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
    recipe(f"{res}_blasting_{src}", {"type": "minecraft:blasting", "cookingtime": 100, **r})
    recipe(f"{res}_blasting_{src}", {"type": "minecraft:blasting", "cookingtime": 200, **r}, OV + "/")   # 26.3+: time before the 2x speed
w(DP, f"data/{NS}/advancement/joined.json", {"criteria": {"tick": {"trigger": "minecraft:tick"}}, "rewards": {"function": f"{NS}:joined", "recipes": ALL}})

# ---------------------------------------------------------------- mob drops, added to the game's own loot tables
def pool(k, chance, lo, hi, new):
    cond = [("random_chance", {"chance": chance / 100})] + ([("killed_by_player", {})] if k == "scrap" else [])
    mods = ([("set_components", {"components": comps(k)})] if k in ITEMS or k in GUNS else []) + [("set_count", {"count": {"type": "minecraft:uniform", "min": lo, "max": hi}})]
    c, m = "type" if new else "condition", "type" if new else "function"
    conds, mods = [{c: "minecraft:" + a, **b} for a, b in cond], [{m: "minecraft:" + a, **b} for a, b in mods]
    e = {"type": "minecraft:item", "name": "minecraft:" + (ITEMS[k][1] if k in ITEMS else "music_disc_5" if k in GUNS else k), "modifier" if new else "functions": mods}
    return {"rolls": 1, "entries": [e], **({"condition": conds[0] if len(conds) == 1 else {"type": "minecraft:all_of", "terms": conds}} if new else {"conditions": conds})}
for ver, root in (("26.2", ""), ("26.4.1", OV + "/")):
    with zipfile.ZipFile(os.path.join(VERSIONS, ver, ver + ".jar")) as z:
        for mob, d in DROPS.items():
            t = json.loads(z.read(f"data/minecraft/loot_table/entities/{mob}.json")); t["pools"].append(pool(*d, bool(root))); w(DP, f"{root}data/minecraft/loot_table/entities/{mob}.json", t)

# ---------------------------------------------------------------- core
fn("load", """
scoreboard objectives add wl.v dummy
scoreboard objectives add wl.use trigger
scoreboard players set #90 wl.v 90
scoreboard players set #180 wl.v 180
function wl:gun/load
function wl:undead/load
function wl:power/load
function wl:car/load
function wl:skill/load
function wl:world/load
function wl:raid/load
""")
fn("tick", """
scoreboard players enable @a wl.use
execute as @a[scores={wl.use=200..999}] at @s run function wl:trade/click
execute as @a[scores={wl.use=1..}] at @s run function wl:bench/click
function wl:gun/tick
function wl:undead/tick
function wl:power/tick
function wl:car/tick
execute as @e[type=marker,tag=wl.place] at @s align xyz positioned ~.5 ~ ~.5 run function wl:bench/place
execute as @e[type=interaction,tag=wl.bench] at @s run function wl:bench/tick
function wl:skill/tick
function wl:world/tick
function wl:raid/tick
""")
fn("joined", f'''
tellraw @s ["",{T("Wasteland","gold",bold=True)},{T(": make ","gray")},{T("steel","white")},{T(" by smelting iron mixed with coal, or bundles of scrap. Then craft a ","gray")},{T(BENCH[0],"yellow")},{T(". Your recipe book has the recipes.","gray")}]
tellraw @s [{T("You get better at what you do. See your ","gray")},{J({"text":"[Skills]","color":"yellow","click_event":{"action":"run_command","command":"trigger wl.skills"}})},{T(" any time with /trigger wl.skills. Dying costs you levels.","gray")}]
''')
fn("kit", "# testing: hands you a bench and enough material to try everything\n" + "\n".join(f"give @s {arg(k)} {n}" for k, n in dict(gun_bench=1, steel=64, scrap=64, fat=16, empty_can=4, crude_oil=4, gunpowder=32).items()))
for t, f in (("load", "load"), ("tick", "tick")): w(DP, f"data/minecraft/tags/function/{t}.json", {"values": [f"{NS}:{f}"]})

# ---------------------------------------------------------------- the bench in the world: jukebox (solid, pistons can't move it) + model + click box
drop = f"summon minecraft:item ~ ~.4 ~ {{PickupDelay:5,Item:{J(stack('gun_bench'))}}}"
fn("bench/place", f"""
kill @s
execute unless block ~ ~ ~ #minecraft:replaceable run return run {drop}
scoreboard players set #rot wl.v 0
execute store result score #rot wl.v run data get entity @p[distance=..12] Rotation[0]
scoreboard players add #rot wl.v 405
scoreboard players operation #rot wl.v %= #180 wl.v
scoreboard players operation #rot wl.v /= #90 wl.v
setblock ~ ~ ~ minecraft:jukebox
summon minecraft:interaction ~ ~-.01 ~ {{width:1.02f,height:1.02f,response:true,Tags:["wl.bench"]}}
summon minecraft:item_display ~ ~1 ~ {{Tags:["wl.bench_model","wl.new"],item:{{id:"minecraft:music_disc_5",count:1,components:{{"minecraft:item_model":"wl:gun_bench"}}}},item_display:"none",transformation:{{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,-.5f,0f],scale:[1.004f,1.004f,1.004f]}}}}
execute if score #rot wl.v matches 1 run data modify entity @e[type=item_display,tag=wl.new,distance=..2,limit=1] Rotation set value [90f,0f]
tag @e[type=item_display,tag=wl.new,distance=..2] remove wl.new
playsound minecraft:block.anvil.place block @a ~ ~ ~ .5 1.4
""")
fn("bench/tick", """
execute unless block ~ ~.5 ~ minecraft:jukebox run return run function wl:bench/broken
execute if data entity @s interaction on target at @s run function wl:bench/open
data remove entity @s interaction
execute unless data entity @s attack run return 0
scoreboard players set #sneak wl.v 0
execute on attacker if predicate wl:sneaking run scoreboard players set #sneak wl.v 1
execute if score #sneak wl.v matches 0 on attacker run title @s actionbar """ + T("Sneak and punch to pick up the bench", "yellow") + """
data remove entity @s attack
execute if score #sneak wl.v matches 1 run setblock ~ ~.5 ~ minecraft:air
execute if score #sneak wl.v matches 1 run function wl:bench/broken
""")
sneak = {"entity": "this", "predicate": {"minecraft:flags": {"is_sneaking": True}}}
w(DP, f"data/{NS}/predicate/sneaking.json", {"condition": "minecraft:entity_properties", **sneak})
w(DP, f"{OV}/data/{NS}/predicate/sneaking.json", {"type": "minecraft:entity_properties", **sneak})
fn("bench/broken", f"""
kill @e[type=item,distance=..2,limit=1,sort=nearest,nbt={{Item:{{id:"minecraft:jukebox"}}}}]
kill @e[type=item_display,tag=wl.bench_model,distance=..1.5,limit=1,sort=nearest]
{drop}
playsound minecraft:block.anvil.break block @a ~ ~ ~ .5 1.4
kill @s
""")

# ---------------------------------------------------------------- the bench menu. Clicks arrive as /trigger wl.use: 1 = main, 2+ = tab, 100+ = craft
def btn(label, code, tip, width=190): return f'{{label:{label},tooltip:{tip},width:{width},action:{{type:"minecraft:run_command",command:"trigger wl.use set {code}"}}}}'
def dialog(title, body, actions, cols, exit): return (f'dialog show @s {{type:"minecraft:multi_action",title:{title},body:[' + ",".join(f'{{type:"minecraft:plain_message",contents:{b},width:400}}' for b in body) +
    f'],pause:false,after_action:"none",columns:{cols},exit_action:{exit},actions:[{",".join(actions)}]}}')
fn("bench/open", "playsound minecraft:block.smithing_table.use block @s ~ ~ ~ .6 1.2\nfunction wl:bench/main")
CODE = 1000            # a click on recipe i is CODE + i
TIP = {"Accessories": "Silencer, flashlight, laser and more", "Armor": "Scrap armor and plastic armor", "Ammo": "Bullets, shells and gunpowder", "Gun Parts": "Barrels, receivers and more", "Defenses": "Barricades, traps and turrets", "Power": "Cables, generators, lamps and electric fences", "Machines": "Treadmill, gate, alarm, sensors, garage lift and crusher", "Car Upgrades": "Ram, armor, nitro and a gun for the roof", "Vehicles": "Cars, engines, wheels and repair kits", "Aircraft": "Planes, helicopters and their parts", "Salvage": "Turn old iron things into scrap", "Guns": "Eight guns. They come empty", "Scopes": "Build one here, then fit it to a gun"}
fn("bench/main", dialog(T(BENCH[0], "gold", bold=True), [T("What do you want to work on?", "gray")], [btn(T(n, c), 2 + i, T(TIP[n], "gray")) for i, (n, c, _) in enumerate(TABS) if n != CHEM] + [btn(T("Work on your Gun", "yellow"), 50, T("Fit a scope or an accessory to the gun in your hand", "gray"))], 2, f'{{label:{T("Close")}}}'))
cost = lambda c: ", ".join(f"{n} {name(k)}" for k, n in c.items())
can = lambda c: " ".join(f"if score #{k} wl.v matches {n}.." for k, n in c.items())
CH = [100 + 2 + i for i, (n, _, _) in enumerate(TABS) if n == CHEM][0] - 100; CI = [CODE + i for i, r in enumerate(RECIPES) if TABS[r[0]][0] == CHEM]
click = ["scoreboard players operation #use wl.v = @s wl.use", "scoreboard players set @s wl.use 0",
         "scoreboard players set #chem wl.v 0", f"execute if score #use wl.v matches {CH} run scoreboard players set #chem wl.v 1", f"execute if score #use wl.v matches {CI[0]}..{CI[-1]} run scoreboard players set #chem wl.v 1",
         "execute if score #chem wl.v matches 1 unless entity @e[type=item_display,tag=wl.d_chem,tag=wl.on,distance=..8] run dialog clear @s",
         f'execute if score #chem wl.v matches 1 unless entity @e[type=item_display,tag=wl.d_chem,tag=wl.on,distance=..8] run return run title @s actionbar {T("You need to be next to a chemistry station with power", "red")}',
         "execute if score #chem wl.v matches 0 unless entity @e[type=interaction,tag=wl.bench,distance=..8] unless entity @e[type=item_display,tag=wl.d_power_bench,distance=..8] run dialog clear @s",
         f'execute if score #chem wl.v matches 0 unless entity @e[type=interaction,tag=wl.bench,distance=..8] unless entity @e[type=item_display,tag=wl.d_power_bench,distance=..8] run return run title @s actionbar {T("You need to be next to a gunsmithing bench", "red")}',
         'data modify storage wl:ui d.msg set value " "', 'data modify storage wl:ui d.col set value "gray"', "execute if score #use wl.v matches 1 run function wl:bench/main"]
for t, (tn, col, rs) in enumerate(TABS):
    mats = list(dict.fromkeys(k for _, _, c in rs for k in c)); mine = [(i, r) for i, r in enumerate(RECIPES) if r[0] == t]
    click.append(f"execute if score #use wl.v matches {2 + t} run function wl:bench/tab_{t}")
    fn(f"bench/count_{t}", "\n".join(f"execute store result storage wl:ui d.{k} int 1 store result score #{k} wl.v run clear @s {pred(k)} 0" for k in mats))
    fn(f"bench/tab_{t}", f"function wl:bench/count_{t}\n" + "\n".join(f'data modify storage wl:ui d.c{i} set value "dark_gray"\nexecute {can(c)} run data modify storage wl:ui d.c{i} set value "white"' for i, (_, _, _, c) in mine) + f"\nfunction wl:bench/show_{t} with storage wl:ui d")
    have = "[" + T("You have:  ", "gray") + "," + ",".join(f'{T(name(k) + " ", "gray")},{{text:"$({k})   ",color:"yellow"}}' for k in mats) + "]"
    fn(f"bench/show_{t}", "$" + dialog(T(tn, col, bold=True), [have, '{text:"$(msg)",color:"$(col)"}'], [btn(f'{{text:{J(label(t, r, n, c))},color:"$(c{i})"}}', CODE + i, T("Needs " + cost(c), "gray")) for i, (_, r, n, c) in mine], 2,
        f'{{label:{T("Close")}}}' if tn == CHEM else f'{{label:{T("Back")},action:{{type:"minecraft:run_command",command:"trigger wl.use set 1"}}}}'))
    for i, (_, r, n, c) in mine:
        made = name(r) + (f" x{n}" if n > 1 else "")
        click.append(f"execute if score #use wl.v matches {CODE + i} run function wl:bench/craft_{i}")
        fn(f"bench/craft_{i}", f"""
        function wl:bench/count_{t}
        execute {can(c)} run return run function wl:bench/make_{i}
        data modify storage wl:ui d.msg set value {J("Not enough. " + made + " needs " + cost(c))}
        data modify storage wl:ui d.col set value "red"
        playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
        function wl:bench/tab_{t}
        """)
        sk = skills.TAB_SKILL.get(tn, "mechanics"); saves = sk == "mechanics"; twice = name(r) + f" x{n * 2}"
        fn(f"bench/pay_{i}", "\n".join(f"clear @s {pred(k)} {x}" for k, x in c.items()))
        if tn == "Ammo": fn(f"bench/more_{i}", f"""
        # a powered bench
        give @s {arg(r)} {n * (AMMO["times"] - 1)}
        data modify storage wl:ui d.msg set value {J("Made " + name(r) + f" x{n * AMMO['times']}")}
        execute if score #lucky wl.v matches 1 run data modify storage wl:ui d.msg set value {J("Made " + name(r) + f" x{n * AMMO['times']} and kept the materials")}
        """)
        fn(f"bench/make_{i}", f"""
        {java_skills.lucky({"building": "double", "scavenging": "salvage", "mechanics": "save"}[sk])}
        {f"execute if score #lucky wl.v matches 0 run " if saves else ""}function wl:bench/pay_{i}
        give @s {arg(r)} {n}
        {"" if saves else f"execute if score #lucky wl.v matches 1 run give @s {arg(r)} {n}"}
        data modify storage wl:ui d.msg set value {J("Made " + made)}
        execute if score #lucky wl.v matches 1 run data modify storage wl:ui d.msg set value {J("Made " + made + " and kept the materials" if saves else "Made " + twice + ", twice as much")}
        {f"execute if entity @e[type=item_display,tag=wl.d_power_bench,tag=wl.on,distance=..8] run function wl:bench/more_{i}" if tn == "Ammo" else ""}
        scoreboard players set #xp wl.v {skills.craft_xp(c) if sk != "scavenging" else 2 * n}
        function wl:skill/gain_{sk}
        data modify storage wl:ui d.col set value "green"
        playsound minecraft:block.smithing_table.use block @a ~ ~ ~ .8 1
        function wl:bench/tab_{t}
        """)
click += ["execute if score #use wl.v matches 50 run function wl:bench/fit"] + [f"execute if score #use wl.v matches {51 + i} run function wl:bench/fit_{s}" for i, s in enumerate([*guns.SCOPES, *guns.PARTS])] + ["execute if score #use wl.v matches 60 run function wl:bench/fit_none"]
fn("bench/click", "\n".join(click))
import java_guns; java_guns.build(globals())
import java_undead; java_undead.build(globals())
import java_gear; java_gear.build(globals())
import java_power; java_power.build(globals())
import java_cars; java_cars.build(globals())
java_skills.build(globals())
import java_people; java_people.build(globals())
import java_world; java_world.build(globals())

# ---------------------------------------------------------------- resource pack
for k, im in art.items().items():
    w(RP, f"assets/{NS}/textures/item/{k}.png", im)
    w(RP, f"assets/{NS}/models/item/{k}.json", {"parent": "minecraft:item/generated", "textures": {"layer0": f"{NS}:item/{k}"}})
    w(RP, f"assets/{NS}/items/{k}.json", {"model": {"type": "minecraft:model", "model": f"{NS}:item/{k}"}})
for k, im in art.bench().items(): w(RP, f"assets/{NS}/textures/block/{k}.png", im)
face = lambda t: {"texture": "#" + t, "uv": [0, 0, 16, 16]}
def part(a, b, t): return {"from": a, "to": b, "faces": {f: {"texture": "#" + t, "uv": [0, 0, u, v]} for f, u, v in (("north", b[0]-a[0], b[1]-a[1]), ("south", b[0]-a[0], b[1]-a[1]), ("east", b[2]-a[2], b[1]-a[1]), ("west", b[2]-a[2], b[1]-a[1]), ("up", b[0]-a[0], b[2]-a[2]))}}
w(RP, f"assets/{NS}/models/block/gun_bench.json", {"parent": "minecraft:block/block", "textures": {"particle": "#side", **{t: f"{NS}:block/gun_bench_{t}" for t in ("top", "side", "front", "metal", "brass")}},
    "elements": [{"from": [0, 0, 0], "to": [16, 16, 16], "faces": {"up": face("top"), "down": face("metal"), "north": face("front"), "south": face("front"), "east": face("side"), "west": face("side")}}] + [part(*p) for p in art.BENCH_PARTS]})
w(RP, f"assets/{NS}/items/gun_bench.json", {"model": {"type": "minecraft:model", "model": f"{NS}:block/gun_bench"}})

w(DP, "pack.mcmeta", {"pack": {"description": "Wasteland: co-op survival (26.2 to 26.4.1)", "min_format": [107, 1], "max_format": 129}, "overlays": {"entries": [{"directory": OV, "min_format": 121, "max_format": 129}]}})
w(RP, "pack.mcmeta", {"pack": {"description": "Wasteland models and textures (26.2 to 26.4.1)", "min_format": 88, "max_format": 104}})
for r in (DP, RP): art.icon().save(os.path.join(r, "pack.png"))
print("java built:", sum(len(f) for _, _, f in os.walk(DP)), "datapack files,", sum(len(f) for _, _, f in os.walk(RP)), "resource files")
