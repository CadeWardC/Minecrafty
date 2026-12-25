"""Builds BedWars_Datapack (Java Edition 26.2+). Run: python tools/build_datapack.py"""
import gzip, json, os, shutil, struct
from bwmap import *

OUT = os.path.join(os.path.dirname(__file__), "..", "BedWars_Datapack"); NS = "bw"
F = {}                                   # function path -> lines
def fn(path, text): F[path] = "\n".join(l.strip() for l in text.strip("\n").split("\n")) + "\n"
def add(path, text): F[path] = F.get(path, "") + "\n".join(l.strip() for l in text.strip("\n").split("\n")) + "\n"
def J(o): return json.dumps(o, ensure_ascii=False)
def js(path, obj):
    p = os.path.join(OUT, "data", path); os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", encoding="utf8", newline="\n").write(json.dumps(obj, indent=1))

shutil.rmtree(os.path.join(OUT, "data"), ignore_errors=True)
V = "bw.v"; CUR = {I: "iron_ingot", G: "gold_ingot", D: "diamond", E: "emerald"}
CCOL = {I: "white", G: "gold", D: "aqua", E: "green"}
IN = "@a[tag=bw.in]"; PLAY = "@a[tag=bw.in,scores={bw.state=1}]"; ARENA = "execute in bw:arena run "
MYB = "@e[type=marker,tag=bw.my,tag=bw.base,limit=1]"; MYG = "@e[type=marker,tag=bw.my,tag=bw.gen,limit=1]"; MYS = "@e[type=marker,tag=bw.my,tag=bw.spawn,limit=1]"

# ---------------------------------------------------------------- structures
def nbt(v):
    if isinstance(v, bool): return 1, struct.pack(">b", v)
    if isinstance(v, int): return 3, struct.pack(">i", v)
    if isinstance(v, str): b = v.encode(); return 8, struct.pack(">H", len(b)) + b
    if isinstance(v, list):
        if not v: return 9, b"\0" + struct.pack(">i", 0)
        e = [nbt(x) for x in v]; return 9, bytes([e[0][0]]) + struct.pack(">i", len(v)) + b"".join(x[1] for x in e)
    out = b""
    for k, x in v.items():
        t, d = nbt(x); kb = k.encode(); out += bytes([t]) + struct.pack(">H", len(kb)) + kb + d
    return 10, out + b"\0"

USED = set()
def save(name, v):
    """Writes a template; returns the min corner so it can be placed by its centre."""
    lo = [min(k[i] for k in v.b) for i in range(3)]; hi = [max(k[i] for k in v.b) for i in range(3)]
    pal, idx, blocks = [], {}, []
    for (x, y, z), (n, p) in sorted(v.b.items(), key=lambda e: (e[0][1], e[0][0], e[0][2])):
        USED.add(n); key = (n, tuple(sorted(p.items())))
        if key not in idx:
            idx[key] = len(pal); e = {"Name": "minecraft:" + n}
            if p: e["Properties"] = p
            pal.append(e)
        blocks.append({"state": idx[key], "pos": [x - lo[0], y - lo[1], z - lo[2]]})
    p = os.path.join(OUT, "data/bw/structure", name + ".nbt"); os.makedirs(os.path.dirname(p), exist_ok=True)
    root = nbt({"DataVersion": 4903, "size": [hi[i] - lo[i] + 1 for i in range(3)], "palette": pal, "blocks": blocks, "entities": []})[1]
    with open(p, "wb") as f: f.write(gzip.compress(b"\x0a\0\0" + root, mtime=0))
    return lo
ROTN = ["none", "clockwise_90", "180", "counterclockwise_90"]
def place(name, lo, x, y, z, q=0):
    ox, oz = rot(lo[0], lo[2], q)
    return f"place template bw:{name} {x+ox} {y+lo[1]} {z+oz} {ROTN[q]}"

LO = {}
for th in THEMES:
    for t in TEAMS: LO["island"] = save(f"{th}/island_{t[1]}", island(th, t[1]))
    LO["dia"] = save(f"{th}/diamond", diamond(th))
    for b in (False, True): LO["mid", b] = save(f"{th}/middle_{'big' if b else 'small'}", middle(th, b))
LO["lobby"] = save("lobby", lobby())

# ---------------------------------------------------------------- tags & data
COLS = [t[1] for t in TEAMS]; BEDS = [c + "_bed" for c in COLS]
PLACEABLE = [c + "_wool" for c in COLS] + [c + "_terracotta" for c in COLS] + ["glass", "end_stone", "ladder", "oak_planks", "obsidian", "sponge", "wet_sponge"]
MAPB = sorted(USED - set(BEDS) - {"barrier"})
bt = lambda n, v: js(f"bw/tags/block/{n}.json", {"values": v})
bt("placeable", PLACEABLE); bt("breakable", PLACEABLE + BEDS + ["tnt"]); bt("solid", PLACEABLE + BEDS + MAPB + ["tnt"])
bt("fist", [b for b in PLACEABLE if b.endswith("_wool")] + ["oak_planks"] + BEDS)      # what a bare hand can break
bt("see_through", ["air", "cave_air", "void_air", "water", "lava", "fire", "soul_fire"] + BEDS)
bt("immune", MAPB + BEDS + ["glass", "barrier"])
js("bw/tags/item/placeable.json", {"values": PLACEABLE})
js("bw/tags/item/perma.json", {"values": [p[1] for p in PICKS + AXES] + ["shears", "wooden_sword"]})
js("bw/tags/item/junk.json", {"values": ["glass_bottle", "bucket"] + BEDS})
js("minecraft/tags/function/load.json", {"values": ["bw:load"]}); js("minecraft/tags/function/tick.json", {"values": ["bw:tick"]})
js("bw/dimension/arena.json", {"type": "minecraft:overworld", "generator": {"type": "minecraft:flat", "settings": {
    "biome": "minecraft:the_void", "features": False, "lakes": False, "layers": [], "structure_overrides": []}}})
js("bw/advancement/hurt.json", {"criteria": {"hurt": {"trigger": "minecraft:entity_hurt_player"}}, "rewards": {"function": "bw:player/hurt"}})
# explosion that spares the map: level 1 = fireball, level 2 = TNT
js("bw/enchantment/boom.json", {"description": "Bed Wars explosion", "supported_items": "minecraft:stone", "weight": 1, "max_level": 2,
    "min_cost": {"base": 1, "per_level_above_first": 0}, "max_cost": {"base": 1, "per_level_above_first": 0}, "anvil_cost": 1, "slots": ["mainhand"],
    "effects": {"minecraft:tick": [{"effect": {"type": "minecraft:explode", "radius": {"type": "minecraft:linear", "base": 3.0, "per_level_above_first": 1.0},
        "block_interaction": "tnt", "immune_blocks": "#bw:immune", "knockback_multiplier": 1.6, "small_particle": {"type": "minecraft:explosion"},
        "large_particle": {"type": "minecraft:explosion_emitter"}, "sound": "minecraft:entity.generic.explode"}}]}})

HIDE = 'tooltip_display={hidden_components:["minecraft:can_break","minecraft:can_place_on","minecraft:unbreakable","minecraft:dyed_color"]}'
PUT = 'can_place_on={blocks:"#bw:solid"},' + HIDE; BRK = 'can_break={blocks:"#bw:breakable"}'
BLK = f"[{BRK},{PUT}]"
def tool(ench=None, extra=""):
    e = "enchantments={%s}," % ",".join(f'"minecraft:{k}":{v}' for k, v in ench.items()) if ench else ""
    return f"[{e}unbreakable={{}},{BRK},{HIDE}{extra}]"
js("bw/item_modifier/placeable.json", {"type": "minecraft:set_components", "function": "minecraft:set_components", "components": {
    "minecraft:can_break": {"blocks": "#bw:breakable"}, "minecraft:can_place_on": {"blocks": "#bw:solid"},
    "minecraft:tooltip_display": {"hidden_components": ["minecraft:can_break", "minecraft:can_place_on", "minecraft:unbreakable", "minecraft:dyed_color"]}}})
js("bw/item_modifier/sharp.json", {"type": "minecraft:set_enchantments", "function": "minecraft:set_enchantments", "enchantments": {"minecraft:sharpness": 1}, "add": True})
def use_item(base, model, name, color):
    return (f'{base}[consumable={{consume_seconds:0,animation:"none",has_consume_particles:false,sound:"minecraft:ui.button.click"}},'
            f'use_cooldown={{seconds:0.5,cooldown_group:"bw:use"}},item_model="minecraft:{model}",item_name={{text:"{name}",color:"{color}"}}]')

# ---------------------------------------------------------------- load / utils
OBJ = ["v", "team", "state", "id", "gid", "rt", "lhit", "lht", "kills", "finals", "bedsb", "pref", "armor", "pick", "axe", "shears", "milk", "page",
       "bed", "sharp", "prot", "haste", "forge", "pool", "dragon", "tr1", "tr2", "tr3", "trcd", "alive", "dead", "rate", "erate", "capi", "capg",
       "ia", "ga", "ea", "fuse", "life", "exp"]
CRIT = {"deaths": "deathCount", "food": "food", "leave": "minecraft.custom:minecraft.leave_game", "utnt": "minecraft.used:minecraft.tnt", "ufb": "minecraft.used:minecraft.fire_charge",
        "ugo": "minecraft.used:minecraft.clay_ball", "uto": "minecraft.used:minecraft.brick", "umi": "minecraft.used:minecraft.milk_bucket", "menu": "trigger", "lobby": "trigger"}
fn("load", "\n".join([f"scoreboard objectives add bw.{o} dummy" for o in OBJ] + [f"scoreboard objectives add bw.{k} {c}" for k, c in CRIT.items()]
   + [f"scoreboard objectives add bw.m{i+1} minecraft.mined:minecraft.{b}" for i, b in enumerate(BEDS)])
   + '''
scoreboard objectives add bw.side dummy {text:"BED WARS",color:"yellow",bold:true}
scoreboard objectives modify bw.side numberformat blank
''' + "\n".join(f'''team add bw{i+1} "{t[0]}"
team modify bw{i+1} color {t[2]}
team modify bw{i+1} friendlyFire false
team modify bw{i+1} prefix {{text:"[{t[4]}] ",color:"{t[2]}"}}''' for i, t in enumerate(TEAMS)) + '''
execute unless score #state bw.v matches 0.. run scoreboard players set #state bw.v 0
execute unless score #size bw.v matches 1.. run scoreboard players set #size bw.v 1
execute unless data storage bw:cfg theme run data merge storage bw:cfg {theme:"sakura",pick:"random"}
execute unless data storage bw:cfg lpick run data merge storage bw:cfg {lay:"classic",lpick:"classic"}
scoreboard players set #20 bw.v 20
scoreboard players set #60 bw.v 60
team add bwcart
team modify bwcart collisionRule never
scoreboard players set #t bw.v 0
tellraw @a ["",{text:"[Bed Wars] ",color:"red",bold:true},{text:"Loaded. ",color:"gray"},{text:"[Open menu]",color:"green",click_event:{action:"run_command",command:"trigger bw.menu set 1"}},{text:"  First time? An operator runs /function bw:lobby",color:"gray"}]''')

fn("tick", '''
execute as @a unless score @s bw.id matches 1.. run function bw:player/init
execute as @a[scores={bw.leave=1..}] run function bw:player/rejoin
scoreboard players enable @a bw.menu
scoreboard players enable @a bw.lobby
# /trigger bw.lobby does the same as the menu's Join lobby button
scoreboard players set @a[scores={bw.lobby=1..}] bw.menu 2
scoreboard players set @a[scores={bw.lobby=1..}] bw.lobby 0
execute as @a unless score @s bw.menu matches 0 run function bw:menu/handle
execute as @e[type=interaction,tag=bw.npc] if data entity @s interaction run function bw:npc/click
execute if score #state bw.v matches 3..4 run function bw:tick_game
execute as @a[tag=bw.in,scores={bw.state=0}] at @s if entity @s[y=-64,dy=144] run function bw:player/to_lobby
scoreboard players add #t bw.v 1
execute if score #t bw.v matches 20.. run function bw:second
''')
fn("second", '''
scoreboard players set #t bw.v 0
effect give @a[tag=bw.in,scores={bw.state=0}] resistance 3 4 true
effect give @a[tag=bw.in,scores={bw.state=0}] saturation 3 0 true
execute if score #state bw.v matches 2 run function bw:start/countdown
execute if score #state bw.v matches 3 run function bw:second_game
execute if score #state bw.v matches 4 run function bw:game/ending
''')
fn("util/mine", '''
# Tags the markers that belong to @s's team with bw.my, and copies the team info to storage
tag @e[type=marker,tag=bw.my] remove bw.my
scoreboard players operation #mt bw.v = @s bw.team
execute as @e[type=marker,tag=bw.home] if score @s bw.team = #mt bw.v run tag @s add bw.my
data modify storage bw:tmp tm set from entity ''' + MYB + ''' data
''')
fn("util/join", "\n".join(f"execute if score @s bw.team matches {i+1} run team join bw{i+1} @s" for i in range(16)))

# ---------------------------------------------------------------- players
fn("player/init", '''
scoreboard players add #ids bw.v 1
scoreboard players operation @s bw.id = #ids bw.v
''' + "\n".join(f"scoreboard players set @s bw.{o} 0" for o in ["menu", "state", "team", "gid", "pref", "leave", "deaths", "kills", "finals", "bedsb", "lht", "milk", "page"]))
fn("player/rejoin", f'''
scoreboard players set @s bw.leave 0
scoreboard players set @s bw.menu 0
execute unless entity @s[tag=bw.in] run return 0
execute if score @s bw.state matches 0 run return run function bw:player/to_lobby
# Still the same match: come back through the respawn timer. Otherwise go to the lobby.
execute if score #state bw.v matches 3 if score @s bw.gid = #gid bw.v if score @s bw.state matches 1..2 run return run function bw:player/start_respawn
execute if score #state bw.v matches 3 if score @s bw.gid = #gid bw.v if score @s bw.state matches 3 run return 0
clear @s
function bw:player/to_lobby
''')
fn("player/to_lobby", f'''
tag @s add bw.in
scoreboard players set @s bw.state 0
scoreboard players set @s bw.team 0
scoreboard players set @s bw.deaths 0
team leave @s
gamemode adventure @s
effect clear @s
effect give @s instant_health 1 5 true
title @s times 5 40 10
execute in bw:arena run spawnpoint @s {LOBBY[0]} {LOBBY[1]+1} {LOBBY[2]+4}
execute in bw:arena run tp @s {LOBBY[0]+.5} {LOBBY[1]+1} {LOBBY[2]+4+.5} 180 0
''')
fn("leave", f'''
# Takes everybody out of Bed Wars. A running match is stopped and wiped first.
execute if score #state bw.v matches 1..4 run function bw:reset
tag @a remove bw.join
# Handled next tick by menu/handle, so everyone lands at the world spawn and not where this was run
scoreboard players set {IN} bw.menu 5
''')
fn("player/leave", '''
execute unless entity @s[tag=bw.in] run return 0
execute if score @s bw.state matches 1..3 run clear @s
tag @s remove bw.in
scoreboard players set @s bw.state 0
scoreboard players set @s bw.team 0
team leave @s
effect clear @s
gamemode survival @s
execute in minecraft:overworld run spawnpoint @s ~ ~ ~
execute in minecraft:overworld run tp @s ~ ~ ~
tellraw @s {text:"You left Bed Wars.",color:"gray"}
''')
fn("player/hurt", '''
advancement revoke @s only bw:hurt
execute unless score @s bw.state matches 1 run return 0
scoreboard players set #a bw.v 0
execute on attacker if entity @s[type=player] run scoreboard players operation #a bw.v = @s bw.id
execute if score #a bw.v matches 0 run return 0
execute if score #a bw.v = @s bw.id run return 0
scoreboard players operation @s bw.lhit = #a bw.v
scoreboard players set @s bw.lht 200
effect clear @s invisibility
''')
NAME = '{selector:"@s"}'
fn("player/died", f'''
scoreboard players set @s bw.deaths 0
function bw:util/mine
tag @a remove bw.killer
scoreboard players operation #lh bw.v = @s bw.lhit
execute if score @s bw.lht matches 1.. as {IN} if score @s bw.id = #lh bw.v run tag @s add bw.killer
scoreboard players set @s bw.lht 0
execute if entity @a[tag=bw.killer,scores={{bw.state=1}}] run function bw:player/loot
clear @s
effect clear @s
execute if score @s bw.pick matches 2.. run scoreboard players remove @s bw.pick 1
execute if score @s bw.axe matches 2.. run scoreboard players remove @s bw.axe 1
scoreboard players set #fin bw.v 1
execute if score {MYB} bw.bed matches 1 run scoreboard players set #fin bw.v 0
data modify storage bw:tmp fin set value '""'
execute if score #fin bw.v matches 1 run data modify storage bw:tmp fin set value '{{text:" FINAL KILL!",color:"aqua",bold:true}}'
function bw:player/death_msg with storage bw:tmp
execute if score #fin bw.v matches 0 run scoreboard players add @a[tag=bw.killer] bw.kills 1
execute if score #fin bw.v matches 1 run scoreboard players add @a[tag=bw.killer] bw.finals 1
execute as @a[tag=bw.killer] at @s run playsound entity.experience_orb.pickup player @s ~ ~ ~ 1 0.8
execute if score #fin bw.v matches 0 run return run function bw:player/start_respawn
scoreboard players set @s bw.state 3
gamemode spectator @s
execute in bw:arena run tp @s 0 95 0
title @s times 5 60 20
title @s subtitle {{text:"You are now a spectator",color:"gray"}}
title @s title {{text:"ELIMINATED!",color:"red",bold:true}}
''')
fn("player/death_msg", f'''
$execute if entity @a[tag=bw.killer] run tellraw {IN} ["",{NAME},{{text:" was killed by ",color:"gray"}},{{selector:"@a[tag=bw.killer]"}},{{text:".",color:"gray"}},$(fin)]
$execute unless entity @a[tag=bw.killer] run tellraw {IN} ["",{NAME},{{text:" fell or died.",color:"gray"}},$(fin)]
''')
fn("player/loot", "\n".join(f'''execute store result storage bw:tmp l.n int 1 store result score #n bw.v run clear @s {it} 0
execute if score #n bw.v matches 1.. run data merge storage bw:tmp {{l:{{i:"{it}",w:"{n.title()}",c:"{CCOL[n]}"}}}}
execute if score #n bw.v matches 1.. run function bw:player/loot_give with storage bw:tmp l''' for n, it in CUR.items()))
fn("player/loot_give", '''
$give @a[tag=bw.killer,limit=1] $(i) $(n)
$tellraw @a[tag=bw.killer,limit=1] {text:"+$(n) $(w)",color:"$(c)"}
''')
fn("player/start_respawn", '''
scoreboard players set @s bw.state 2
scoreboard players set @s bw.rt 6
scoreboard players set @s bw.deaths 0
gamemode spectator @s
execute in bw:arena run tp @s 0 95 0
title @s times 0 25 5
''')
fn("player/respawn_tick", f'''
scoreboard players remove @s bw.rt 1
title @s subtitle ["",{{text:"You will respawn in ",color:"yellow"}},{{score:{{name:"@s",objective:"bw.rt"}},color:"red"}},{{text:" seconds!",color:"yellow"}}]
title @s title {{text:"YOU DIED!",color:"red"}}
execute if score @s bw.rt matches ..0 run function bw:player/spawn
''')
fn("player/spawn", f'''
function bw:util/mine
title @s clear
execute if score {MYB} bw.dead matches 1 run return run function bw:player/spectate
scoreboard players set @s bw.state 1
scoreboard players set @s bw.lht 0
scoreboard players set @s bw.deaths 0
''' + "\n".join(f"scoreboard players set @s bw.{o} 0" for o in ("utnt", "ufb", "ugo", "uto", "umi")) + f'''
function bw:util/join
tp @s {MYS}
gamemode adventure @s
clear @s
effect clear @s
effect give @s instant_health 1 5 true
effect give @s resistance 3 4 true
function bw:gear/armor
function bw:gear/sync
title @s times 5 20 10
''')
fn("player/spectate", '''
tag @s add bw.in
scoreboard players set @s bw.state 3
scoreboard players operation @s bw.gid = #gid bw.v
gamemode spectator @s
execute in bw:arena run tp @s 0 95 0
''')

# ---------------------------------------------------------------- gear
def give_tiers(what, tiers):
    out = [f"clear @s #minecraft:{what}s"]
    for i, (n, item, c, p, eff) in enumerate(tiers): 
        en = {"efficiency": eff}
        if item == "golden_pickaxe": en["sharpness"] = 2
        out.append(f"execute if score @s bw.{'pick' if what=='pickaxe' else 'axe'} matches {i+1} run give @s {item}{tool(en)}")
    return "\n".join(out)
fn("gear/pick", give_tiers("pickaxe", PICKS)); fn("gear/axe", give_tiers("axe", AXES))
HAS = lambda tag: f"unless items entity @s container.* {tag} unless items entity @s weapon.offhand {tag} unless items entity @s player.cursor {tag}"
SLOTS = [f"hotbar.{i}" for i in range(9)] + [f"inventory.{i}" for i in range(27)]
ICON = "*[custom_data~{bws:1b}]"      # an item that belongs to a shop chest
fn("gear/sync", f'''
# Once a second per living player: put back anything permanent that is missing
clear @s {ICON}
clear @s #bw:junk
execute {HAS("#minecraft:swords")} run give @s wooden_sword{tool()}
''' + "\n".join(f"execute if items entity @s container.* {m}_sword run clear @s wooden_sword" for m in ("stone", "iron", "diamond")) + f'''
execute if score @s bw.pick matches 1.. {HAS("#minecraft:pickaxes")} run function bw:gear/pick
execute if score @s bw.axe matches 1.. {HAS("#minecraft:axes")} run function bw:gear/axe
execute if score @s bw.shears matches 1.. {HAS("shears")} run give @s shears{tool()}
execute if score {MYB} bw.sharp matches 1.. run function bw:gear/sharp
execute if score {MYB} bw.haste matches 1 run effect give @s haste 4 0 true
execute if score {MYB} bw.haste matches 2 run effect give @s haste 4 1 true
execute unless items entity @s armor.head * run function bw:gear/armor
execute if items entity @s armor.head * if predicate {{type:"minecraft:entity_properties",condition:"minecraft:entity_properties",entity:"this",predicate:{{"minecraft:effects":{{"minecraft:invisibility":{{}}}}}}}} run function bw:gear/strip
''')
fn("gear/sharp", "\n".join(f"execute if items entity @s {s} #minecraft:swords[!enchantments~[{{enchantments:\"minecraft:sharpness\"}}]] run item modify entity @s {s} bw:sharp" for s in SLOTS))
fn("gear/strip", "\n".join(f"item replace entity @s armor.{s} with air" for s in ("head", "chest", "legs", "feet")))
fn("gear/armor", '''
execute if predicate {type:"minecraft:entity_properties",condition:"minecraft:entity_properties",entity:"this",predicate:{"minecraft:effects":{"minecraft:invisibility":{}}}} run return run function bw:gear/strip
''' + "\n".join(f"execute if score @s bw.armor matches {i} run data modify storage bw:tmp tm.m set value \"{m}\"" for i, m in enumerate(["leather", "chainmail", "iron", "diamond"])) + '''
data modify storage bw:tmp tm.e set value '"minecraft:binding_curse":1'
''' + "\n".join(f"execute if score {MYB} bw.prot matches {i} run data modify storage bw:tmp tm.e set value '\"minecraft:binding_curse\":1,\"minecraft:protection\":{i}'" for i in range(1, 5)) + '''
function bw:gear/armor_set with storage bw:tmp tm
''')
fn("gear/armor_set", "\n".join(f"$item replace entity @s armor.{s} with {m}_{p}[dyed_color=$(rgb),enchantments={{$(e)}},enchantment_glint_override=false,unbreakable={{}},{HIDE}]"
   for s, m, p in (("head", "leather", "helmet"), ("chest", "leather", "chestplate"), ("legs", "$(m)", "leggings"), ("feet", "$(m)", "boots"))))

# ---------------------------------------------------------------- menu
def btn(label, code, tip="", trig="menu", w=150):
    a = f'{{label:{label},width:{w},action:{{type:"minecraft:run_command",command:"trigger bw.{trig} set {code}"}}'
    return a + (f',tooltip:{tip}' if tip else "") + "}"
def T(text, color="white", **k): return "{" + ",".join([f'text:{J(text)}', f'color:"{color}"'] + [f"{a}:{'true' if b is True else J(b)}" for a, b in k.items()]) + "}"
def dialog(title, body, actions, cols, after="close"):
    b = ",".join(f'{{type:"minecraft:plain_message",contents:{x},width:400}}' for x in body)
    return (f'dialog show @s {{type:"minecraft:multi_action",title:{title},body:[{b}],pause:false,after_action:"{after}",columns:{cols},'
            f'exit_action:{{label:{T("Close")}}},actions:[{",".join(actions)}]}}')
MENU = {}
MENU[1] = "function bw:menu/show with storage bw:tmp m"
fn("menu/open", '''
execute if score #size bw.v matches 1 run data modify storage bw:tmp m.mode set value "Free for All (every player gets an island)"
''' + "\n".join(f'execute if score #size bw.v matches {k} run data modify storage bw:tmp m.mode set value "Teams of {k}"' for k in (2, 3, 4)) + f'''
function bw:menu/names
execute store result score #n bw.v if entity {IN}
execute store result storage bw:tmp m.n int 1 run scoreboard players get #n bw.v
data modify storage bw:tmp m.st set value "Waiting for players"
execute if score #state bw.v matches 1.. run data modify storage bw:tmp m.st set value "Match in progress"
function bw:menu/show with storage bw:tmp m
''')
body = ['["",{text:"$(st)",color:"yellow"},{text:"   Players in lobby: $(n)",color:"gray"}]', '["",{text:"Mode: ",color:"gray"},{text:"$(mode)",color:"aqua"},{text:"   Map: ",color:"gray"},{text:"$(map)",color:"light_purple"},{text:"   Layout: ",color:"gray"},{text:"$(lay)",color:"gold"}]']
fn("menu/show", "$" + dialog(T("BED WARS", "red", bold=True), body, [
    btn(T("Join lobby", "green"), 2), btn(T("Spectate", "gray"), 70), btn(T("Leave", "gray"), 3),
    btn(T("START GAME", "green", bold=True), 30, T("Host only. Islands are built to match the player count.")), btn(T("Reset / stop game", "red"), 31, T("Host only. Ends the match and clears the map.")), btn(T("How to play", "yellow"), 40),
    btn(T("Free for All", "aqua"), 10, T("One island per player")), btn(T("Teams of 2", "aqua"), 11), btn(T("Teams of 3", "aqua"), 12),
    btn(T("Teams of 4", "aqua"), 13), btn(T("Pick my team", "gold"), 50, T("Team modes only")), btn(T("Maps and layouts", "light_purple", bold=True), 41)], 3))
PICKN = {t: t.title() for t in THEMES}; PICKN["random"] = "Random"
LAYN = {**{k: v for k, v in LAYOUTS.items()}, "random": ("Random", "A different layout every match.")}
fn("menu/names", "\n".join(f'execute if data storage bw:cfg {{pick:"{k}"}} run data modify storage bw:tmp m.map set value "{v}"' for k, v in PICKN.items()) + "\n"
   + "\n".join(f'execute if data storage bw:cfg {{lpick:"{k}"}} run data modify storage bw:tmp m.lay set value "{v[0]}"' for k, v in LAYN.items()))
fn("menu/maps", "function bw:menu/names\nfunction bw:menu/maps_show with storage bw:tmp m")
fn("menu/maps_show", "$" + dialog(T("Maps and layouts", "light_purple", bold=True), ['["",{text:"Map: ",color:"gray"},{text:"$(map)",color:"light_purple"},{text:"   Layout: ",color:"gray"},{text:"$(lay)",color:"gold"}]',
    T("The map is how the islands look. The layout is where they are.", "gray")],
    [btn(T("Map: " + v, "light_purple"), 20 + i, w=130) for i, v in enumerate(PICKN.values())] + [btn(T(v[0], "gold"), 32 + i, T(v[1]), w=130) for i, v in enumerate(LAYN.values())] + [btn(T("Back"), 1, w=130)], 3))
fn("menu/team", dialog(T("Pick your team", "gold"), [T("Teams beyond the number of islands, or already full, are balanced for you.", "gray")],
    [btn(T(t[0], t[2]), 101 + i, w=100) for i, t in enumerate(TEAMS)] + [btn(T("No preference", "gray"), 100, w=100)], 4))
fn("menu/help", dialog(T("How to play", "yellow"), [T(x) for x in (
    "Protect your bed. While it stands, you respawn 5 seconds after dying.", "Break enemy beds, then knock those players out for good. Last team standing wins.",
    "Your forge makes iron and gold. Diamonds are on the small islands, emeralds in the middle.", "Left villager: items. Right villager: team upgrades and traps, paid with diamonds. Right-click a villager, then click an item to buy it.",
    "Diamond II 6:00, Emerald II 12:00, Diamond III 18:00, Emerald III 24:00, all beds break 30:00, dragons 40:00, draw 50:00.")], [btn(T("Back"), 1)], 1))
fn("menu/handle", f'''
scoreboard players operation #c bw.v = @s bw.menu
scoreboard players set @s bw.menu 0
execute if score #c bw.v matches 10..39 if entity @a[tag=bw.host] unless entity @s[tag=bw.host] run return run tellraw @s {T("Only the host can do that.", "red")}
execute if score #c bw.v matches 10..29 unless score #state bw.v matches 0 run return run tellraw @s {T("You can't change settings during a match.", "red")}
execute if score #c bw.v matches 32..39 unless score #state bw.v matches 0 run return run tellraw @s {T("You can't change settings during a match.", "red")}
execute if score #c bw.v matches 1 run return run function bw:menu/open
execute if score #c bw.v matches 41 run return run function bw:menu/maps
# The host (or anyone, while no host is online) brings every player along. Players inside a match only get the usual message
execute if score #c bw.v matches 2 if entity @s[tag=bw.in] unless score @s bw.state matches 0 run return run function bw:menu/join
execute if score #c bw.v matches 2 if entity @s[tag=bw.host] run return run function bw:lobby
execute if score #c bw.v matches 2 unless entity @a[tag=bw.host] run return run function bw:lobby
execute if score #c bw.v matches 2 run return run function bw:menu/join
execute if score #c bw.v matches 3 if entity @s[tag=bw.host] run return run function bw:leave
execute if score #c bw.v matches 3 run return run function bw:player/leave
execute if score #c bw.v matches 5 run return run function bw:player/leave
execute if score #c bw.v matches 4 run return run function bw:menu/join_now
execute if score #c bw.v matches 30 run return run function bw:start/begin
execute if score #c bw.v matches 31 run return run function bw:reset
execute if score #c bw.v matches 40 run return run function bw:menu/help
execute if score #c bw.v matches 50 run return run function bw:menu/team
execute if score #c bw.v matches 70 if score #state bw.v matches 3 unless score @s bw.state matches 1..2 run return run function bw:menu/spectate
execute if score #c bw.v matches 70 run return run tellraw @s {T("There is no match to watch right now.", "red")}
execute if score #c bw.v matches 100..116 run return run function bw:menu/pref
''' + "\n".join(f"execute if score #c bw.v matches {9+k} run scoreboard players set #size bw.v {k}" for k in (1, 2, 3, 4)) + "\n"
  + "\n".join(f'execute if score #c bw.v matches {20+i} run data modify storage bw:cfg pick set value "{t}"' for i, t in enumerate(PICKN)) + "\n"
  + "\n".join(f'execute if score #c bw.v matches {32+i} run data modify storage bw:cfg lpick set value "{k}"' for i, k in enumerate(LAYN)) + '''
execute if score #c bw.v matches 10..19 run function bw:menu/open
execute if score #c bw.v matches 20..39 run function bw:menu/maps
''')
fn("menu/pref", f'''
scoreboard players operation @s bw.pref = #c bw.v
scoreboard players remove @s bw.pref 100
tellraw @s {T("Team preference saved.", "green")}
''')
fn("menu/join", f'''
execute if entity @s[tag=bw.in] unless score @s bw.state matches 0 run return run tellraw @s {T("You are already in the match.", "red")}
execute store result score #n bw.v run clear @s * 0
execute if score #n bw.v matches 1.. run return run tellraw @s ["",{T("Careful: Bed Wars deletes everything you carry when a match starts. ", "red")},{{text:"[Join anyway]",color:"yellow",bold:true,click_event:{{action:"run_command",command:"trigger bw.menu set 4"}}}}]
function bw:menu/join_now
''')
fn("menu/join_now", f'''
execute if entity @s[tag=bw.in] unless score @s bw.state matches 0 run return 0
tag @s add bw.join
function bw:lobby_build
''')
fn("menu/spectate", f'''
execute store result score #n bw.v run clear @s * 0
execute if score #n bw.v matches 1.. run return run tellraw @s {T("Empty your inventory before spectating.", "red")}
function bw:player/spectate
''')
fn("lobby", f'''
# Entry point for the operator: opens the lobby, brings every player on the server in and makes you the host
execute unless entity @s[type=player] run tag @a remove bw.host
tag @s add bw.host
execute as @a[tag=!bw.in] store result score @s bw.page run clear @s * 0
tellraw @a[tag=!bw.in,scores={{bw.page=1..}}] ["",{T("Careful: Bed Wars deletes everything you carry when a match starts. ", "red")},{{text:"[Leave and keep my items]",color:"yellow",bold:true,click_event:{{action:"run_command",command:"trigger bw.menu set 5"}}}}]
tag @a[tag=!bw.in] add bw.join
tag @a[tag=bw.in,scores={{bw.state=0}}] add bw.join
function bw:lobby_build
tellraw @s ["",{T("Everyone is being brought to the lobby. You are the Bed Wars host. ", "green")},{{text:"[Open menu]",color:"yellow",click_event:{{action:"run_command",command:"trigger bw.menu set 1"}}}}]
''')
lx, ly, lz = LOBBY
fn("lobby_build", f'''
scoreboard players set #dim bw.v 0
execute in bw:arena run scoreboard players set #dim bw.v 1
execute if score #dim bw.v matches 0 run tag @a remove bw.join
execute if score #dim bw.v matches 0 run return run tellraw @a {T("[Bed Wars] The void arena is not loaded yet. Save and quit, then open this world again (one time only).", "red")}
execute in bw:arena run forceload add {lx-24} {lz-24} {lx+23} {lz+23}
function bw:lobby_wait
''')
fn("lobby_wait", "\n".join(f"execute in bw:arena unless loaded {x} {ly} {z} run return run schedule function bw:lobby_wait 5t" for x in (lx-20, lx, lx+20) for z in (lz-20, lz, lz+20)) + f'''
execute unless score #lobby bw.v matches 1 in bw:arena run function bw:lobby_place
execute as @a[tag=bw.join] run function bw:player/to_lobby
tag @a remove bw.join
''')
def npc(x, y, z, yaw, tags, name, color, prof, sub, wide=1.3, tall=2.2):
    P = f"{x+.5} {y} {z+.5}" if isinstance(x, int) else f"{x} {y} {z}"
    return f'''summon villager {P} {{NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,Rotation:[{yaw}f,0f],Tags:[{tags}],VillagerData:{{profession:"minecraft:{prof}",level:5,type:"minecraft:plains"}},Offers:{{Recipes:[]}}}}
summon interaction {P} {{width:{wide}f,height:{tall}f,response:1b,Tags:["bw.npc",{tags}]}}
summon text_display {x+.5} {y+2.3} {z+.5} {{billboard:"center",Tags:[{tags}],text:["",{{text:"{name}",color:"{color}",bold:true}},{{text:"\\n{sub}",color:"gray"}}]}}'''
fn("lobby_place", f'''
kill @e[tag=bw.lobby]
{place("lobby", LO["lobby"], lx, ly, lz)}
{npc(lx, ly+1, lz-7, 0, '"bw.lobby","bw.nmenu"', "BED WARS", "red", "librarian", "Right-click to play")}
scoreboard players set #lobby bw.v 1
''')
fn("npc/click", '''
tag @a remove bw.clk
execute on target run tag @s add bw.clk
data remove entity @s interaction
execute if entity @s[tag=bw.nmenu] as @a[tag=bw.clk,limit=1] run function bw:menu/open
execute if entity @s[tag=bw.nshop] as @a[tag=bw.clk,limit=1,scores={bw.state=1}] at @s run title @s actionbar {text:"Click again to open the shop",color:"yellow"}
execute if entity @s[tag=bw.nupg] as @a[tag=bw.clk,limit=1,scores={bw.state=1}] at @s run title @s actionbar {text:"Click again to open the shop",color:"aqua"}
''')

# ---------------------------------------------------------------- start
RULES = dict(keep_inventory=1, immediate_respawn=1, show_death_messages=0, mob_griefing=0, natural_health_regeneration=0, advance_time=0, block_drops=1,
             fall_damage=1, spawn_phantoms=0, spawn_wandering_traders=0, locator_bar=0, pvp=1, tnt_explodes=1)
B = {0: "false", 1: "true"}
# Some servers (Paper) keep game rules per world, so they are set in the arena as well as in the normal world
fn("rules/set", "execute if data storage bw:cfg rules run function bw:rules/restore\n" + "\n".join(f"execute in minecraft:overworld store result storage bw:cfg rules.{r} int 1 run gamerule {r}" for r in RULES) + "\n" + "\n".join(f"execute in {d} run gamerule {r} {B[v]}" for d in ("minecraft:overworld", "bw:arena") for r, v in RULES.items()))
fn("rules/restore", "\n".join(f"execute in minecraft:overworld if data storage bw:cfg rules{{{r}:{v}}} run gamerule {r} {B[v]}" for r in RULES for v in (0, 1)) + "\ndata remove storage bw:cfg rules")
fn("start/begin", f'''
execute unless score #state bw.v matches 0 run return run tellraw @s {T("A match is already running. Reset it first.", "red")}
execute store result score #p bw.v if entity {IN}
execute if score #p bw.v matches 0 run return run tellraw @s {T("Nobody is in the lobby. Join first.", "red")}
scoreboard players set #state bw.v 1
scoreboard players add #gid bw.v 1
# Islands = players / team size, rounded up, between 2 and 16
scoreboard players operation #ts bw.v = #size bw.v
execute if score #p bw.v matches 17.. if score #ts bw.v matches 1 run scoreboard players set #ts bw.v 2
execute if score #p bw.v matches 33.. if score #ts bw.v matches ..2 run scoreboard players set #ts bw.v 3
execute if score #p bw.v matches 49.. if score #ts bw.v matches ..3 run scoreboard players set #ts bw.v 4
execute if score #p bw.v matches 65.. run scoreboard players set #ts bw.v 100
scoreboard players operation #n bw.v = #p bw.v
scoreboard players operation #n bw.v += #ts bw.v
scoreboard players remove #n bw.v 1
scoreboard players operation #n bw.v /= #ts bw.v
execute if score #n bw.v matches ..1 run scoreboard players set #n bw.v 2
execute if score #n bw.v matches 17.. run scoreboard players set #n bw.v 16
execute if score #p bw.v matches 65.. run scoreboard players set #n bw.v 16
scoreboard players set #solo bw.v 0
execute if score #p bw.v matches 1 run scoreboard players set #solo bw.v 1
scoreboard players set #big bw.v 0
execute if score #ts bw.v matches 3.. run scoreboard players set #big bw.v 1
data modify storage bw:cfg theme set from storage bw:cfg pick
execute store result score #r bw.v run random value 0..{len(THEMES)-1}
''' + "\n".join(f'execute if data storage bw:cfg {{pick:"random"}} if score #r bw.v matches {i} run data modify storage bw:cfg theme set value "{t}"' for i, t in enumerate(THEMES)) + f'''
data modify storage bw:cfg lay set from storage bw:cfg lpick
execute store result score #r bw.v run random value 0..{len(LAYOUTS)-1}
''' + "\n".join(f'execute if data storage bw:cfg {{lpick:"random"}} if score #r bw.v matches {i} run data modify storage bw:cfg lay set value "{k}"' for i, k in enumerate(LAYOUTS)) + "\n"
  + "\n".join(f'execute if data storage bw:cfg {{lay:"{k}"}} run data modify storage bw:tmp an.l set value "{v[0]}"' for k, v in LAYOUTS.items()) + "\n"
  + "\n".join(f'execute if data storage bw:cfg {{theme:"{t}"}} run data modify storage bw:tmp an.m set value "{t.title()}"' for t in THEMES) + f'''
execute store result storage bw:cfg n int 1 run scoreboard players get #n bw.v
function bw:start/announce with storage bw:tmp an
tellraw {IN} ["",{T("Building ", "gray")},{{score:{{name:"#n",objective:"bw.v"}},color:"yellow"}},{T(" islands for ", "gray")},{{score:{{name:"#p",objective:"bw.v"}},color:"yellow"}},{T(" player(s)...", "gray")}]
execute if score #solo bw.v matches 1 run tellraw {IN} {T("Solo practice: the match will not end by itself.", "yellow")}
execute in bw:arena run forceload add -128 -128 127 127
schedule function bw:start/wait 10t
''')
fn("start/announce", f'$tellraw {IN} ["",{T("Map: ", "gray")},{T("$(m)", "light_purple")},{T("   Layout: ", "gray")},{T("$(l)", "gold")}]')
fn("start/wait", "execute unless score #state bw.v matches 1 run return 0\n" + "\n".join(f"execute in bw:arena unless loaded {x*16} 64 {z*16} run return run schedule function bw:start/wait 5t" for x in range(-8, 8) for z in range(-8, 8)) + '''
execute in bw:arena run function bw:start/build with storage bw:cfg
scoreboard players set #cd bw.v 11
scoreboard players set #state bw.v 2
''')
fn("start/build", '''
kill @e[tag=bw.ent]
$function bw:ring/$(lay)_$(n) with storage bw:cfg
''')
for lay in LAYOUTS:
  for n in range(2, 17):
    r = layout(lay, n); L = ["$" + place("$(theme)/middle_" + ("big" if r["big"] else "small"), LO["mid", r["big"]], 0, SURFACE, 0)]
    Y = SURFACE
    for i, (cx, cz, q) in enumerate(r["teams"]):
        t = TEAMS[i]; k = i + 1
        L.append("$" + place(f"$(theme)/island_{t[1]}", LO["island"], cx, Y, cz, q))
        def at(p): a, b = rot(p[0], p[2], q); return cx + a, Y + p[1], cz + b
        yaw = [0, 90, 180, 270][q]; face = ["south", "west", "north", "east"][q]
        gx, gy, gz = at(ISLAND["gen"]); sx, sy, sz = at(ISLAND["spawn"]); fx, fy, fz = at(ISLAND["foot"]); hx, _, hz = at(ISLAND["head"])
        dat = f'{{t:{k},n:"{t[0]}",c:"{t[2]}",w:"{t[1]}",rgb:{t[3]},f:"{face}",hx:{hx-fx},hz:{hz-fz}}}'
        L.append(f'summon marker {gx+.5} {gy} {gz+.5} {{Tags:["bw.ent","bw.home","bw.gen","bw.t{k}"]}}')
        qx, qy, qz = at((-3, 1, -8)); L.append(f'summon marker {qx+.5} {qy} {qz+.5} {{Tags:["bw.ent","bw.chest"]}}')
        L.append(f'summon marker {sx+.5} {sy} {sz+.5} {{Tags:["bw.ent","bw.home","bw.spawn","bw.t{k}"],Rotation:[{yaw}f,0f]}}')
        L.append(f'summon marker {fx+.5} {fy} {fz+.5} {{Tags:["bw.ent","bw.home","bw.base","bw.t{k}"],data:{dat}}}')
        L.append(npc(*at(ISLAND["shop"]), (yaw - 90) % 360, '"bw.ent","bw.nshop"', "ITEM SHOP", "yellow", "armorer", "Right-click", .7, 2.0))
        L.append(npc(*at(ISLAND["upg"]), (yaw + 90) % 360, '"bw.ent","bw.nupg"', "TEAM UPGRADES", "aqua", "cleric", "Right-click", .7, 2.0))
        L.append(f"scoreboard players set @e[type=marker,tag=bw.home,tag=bw.t{k}] bw.team {k}")
    for x, z in r["dia"]: L.append("$" + place("$(theme)/diamond", LO["dia"], x, Y, z))
    for kind, pts, blk, nm, col in (("d", r["dia"], "diamond_block", "Diamond", "aqua"), ("e", r["eme"], "emerald_block", "Emerald", "green")):
        for x, z in pts:
            L.append(f'summon marker {x+.5} {Y+1} {z+.5} {{Tags:["bw.ent","bw.{kind}gen","bw.rgen"]}}')
            L.append(f'summon item_display {x+.5} {Y+4} {z+.5} {{Tags:["bw.ent","bw.spin"],item:{{id:"minecraft:{blk}",count:1}},teleport_duration:2}}')
            L.append(f'summon text_display {x+.5} {Y+4.9} {z+.5} {{Tags:["bw.ent","bw.{kind}txt"],billboard:"center",text:{{text:"{nm}",color:"{col}"}}}}')
    fn(f"ring/{lay}_{n}", "\n".join(L))
fn("start/countdown", f'''
scoreboard players remove #cd bw.v 1
execute if score #cd bw.v matches ..0 run return run function bw:start/go
title {IN} times 0 25 5
title {IN} subtitle {T("Get ready!", "yellow")}
title {IN} title {{score:{{name:"#cd",objective:"bw.v"}},color:"red",bold:true}}
execute as {IN} at @s run playsound block.note_block.hat master @s
''')
fn("start/go", f'''
scoreboard players set #state bw.v 3
scoreboard players set #time bw.v 0
scoreboard players set #ev bw.v 0
scoreboard players set #dtier bw.v 0
scoreboard players set #etier bw.v 0
scoreboard players set #dt bw.v {DIAMOND[0][0]}
scoreboard players set #et bw.v {EMERALD[0][0]}
function bw:rules/set
execute in bw:arena store result score #nr bw.v run gamerule natural_health_regeneration
execute if score #nr bw.v matches 1 run tellraw @a[tag=bw.host] {T("Warning: natural healing is still on in the arena, so players will heal very fast.", "red")}
time set noon
weather clear
execute if predicate {{condition:"minecraft:value_check",value:0,range:0}} run difficulty normal
''' + "\n".join(f"scoreboard players set @e[type=marker,tag=bw.base] bw.{o} {1 if o=='bed' else 0}" for o in "bed sharp prot haste forge pool dragon tr1 tr2 tr3 trcd alive dead".split()) + "\n"
  + "\n".join(f"scoreboard players set @e[type=marker,tag=bw.gen] bw.{o} {v}" for o, v in dict(ia=0, ga=0, ea=0, rate=FORGE[0][0], erate=0, capi=FORGE[0][1], capg=FORGE[0][2]).items()) + "\n"
  + "\n".join(f"scoreboard players set {IN} bw.{o} 0" for o in ["team", "kills", "finals", "bedsb", "armor", "pick", "axe", "shears", "milk", "lht", "deaths"] + [f"m{i}" for i in range(1, 17)]) + f'''
scoreboard players operation {IN} bw.gid = #gid bw.v
''' + "\n".join(f"scoreboard players set #c{i} bw.v 0" for i in range(1, 17)) + f'''
# somebody may have joined or left since START
execute store result score #here bw.v if entity @a[tag=bw.in]
scoreboard players set #solo bw.v 0
execute if score #here bw.v matches ..1 run scoreboard players set #solo bw.v 1
execute if score #ts bw.v matches 2.. as @a[tag=bw.in,scores={{bw.pref=1..}},sort=random] run function bw:start/want
execute as @a[tag=bw.in,scores={{bw.team=0}},sort=random] run function bw:start/assign
# everybody on one team would be over at once: somebody goes to another one
scoreboard players set #full bw.v 0
''' + "\n".join(f"execute if score #c{i} bw.v matches 1.. run scoreboard players add #full bw.v 1" for i in range(1, 17)) + f'''
execute if score #here bw.v matches 2.. if score #full bw.v matches 1 as @a[tag=bw.in,limit=1,sort=random] run function bw:start/assign
execute as {IN} run function bw:gear/ender
execute as {IN} in bw:arena run spawnpoint @s 0 95 0
execute as {IN} run function bw:player/spawn
scoreboard objectives setdisplay sidebar bw.side
function bw:side/setup
title {IN} times 5 50 10
title {IN} subtitle {T("Protect your bed. Destroy the others.", "yellow")}
title {IN} title {T("FIGHT!", "green", bold=True)}
execute as {IN} at @s run playsound entity.player.levelup master @s
''')
F["start/go"] = F["start/go"].replace('execute if predicate {condition:"minecraft:value_check",value:0,range:0} run difficulty normal', "difficulty normal\nexecute in bw:arena run difficulty normal")
# what everybody gets for free can't be stored: a new one would come every second
fn("gear/no_ender", "\n".join(f"execute if items entity @s enderchest.{i} #bw:perma run item replace entity @s enderchest.{i} with air" for i in range(27)))
fn("gear/no_chest", "\n".join(f"execute if items block ~ ~ ~ container.{i} #bw:perma run item replace block ~ ~ ~ container.{i} with air" for i in range(27)))
fn("gear/ender", "\n".join(f"item replace entity @s enderchest.{i} with air" for i in range(27)))
fn("start/want", "\n".join(f"execute if score @s bw.pref matches {i} if score #n bw.v matches {i}.. if score #c{i} bw.v < #ts bw.v run return run function bw:start/set {{t:{i}}}" for i in range(1, 17)))
fn("start/assign", "scoreboard players operation #lo bw.v = #c1 bw.v\n" + "\n".join(f"execute if score #n bw.v matches {i}.. run scoreboard players operation #lo bw.v < #c{i} bw.v" for i in range(2, 17)) + "\n"
   + "\n".join(f"execute if score #n bw.v matches {i}.. if score #c{i} bw.v = #lo bw.v run return run function bw:start/set {{t:{i}}}" for i in range(1, 17)))
fn("start/set", "$scoreboard players set @s bw.team $(t)\n$scoreboard players add #c$(t) bw.v 1")

# ---------------------------------------------------------------- running game
VOL = "x=-127,y=31,z=-127,dx=254,dy=120,dz=254"   # stays inside what clear/ wipes (y 30-157)
# Adventure mode never lets a bare hand break blocks, so an empty-handed player is in survival only while aiming at #bw:fist
fn("fist/check", '''
tag @s remove bw.fist
scoreboard players set #ray bw.v 36
execute anchored eyes positioned ^ ^ ^ run function bw:fist/ray
execute if entity @s[tag=bw.fist,gamemode=adventure] run gamemode survival @s
execute if entity @s[tag=!bw.fist,gamemode=survival] run gamemode adventure @s
''')
fn("fist/ray", '''
execute if block ~ ~ ~ #bw:fist unless block ~ ~ ~ #minecraft:beds run return run tag @s add bw.fist
# Beds are 9/16 high: looking over one must not count
execute if block ~ ~ ~ #minecraft:beds if block ~ ~0.4375 ~ #minecraft:beds run return run tag @s add bw.fist
execute unless block ~ ~ ~ #bw:see_through run return 0
scoreboard players remove #ray bw.v 1
execute if score #ray bw.v matches 1.. positioned ^ ^ ^0.125 run function bw:fist/ray
''')
fn("tick_game", f'''
execute as {PLAY} at @s if entity @e[type=interaction,tag=bw.npc,tag=bw.ent,distance=..14] run function bw:shop/player
execute as {PLAY} at @s if entity @e[type=interaction,tag=bw.npc,tag=bw.ent,distance=..6] run function bw:shop/look
execute as @e[type=chest_minecart,tag=bw.cart] at @s run function bw:shop/cart_tick
execute as @a[tag=bw.in,scores={{bw.state=1}}] at @s unless items entity @s weapon.mainhand * run function bw:fist/check
execute as @a[tag=bw.in,scores={{bw.state=1}},gamemode=survival] if items entity @s weapon.mainhand * run gamemode adventure @s
# Keep the food bar full: a one-tick top-up when food drops. It heals nobody because natural healing is off (rules/set)
effect give @a[tag=bw.in,scores={{bw.state=1,bw.food=..19}}] saturation 1 0 true
effect clear @a[tag=bw.in,scores={{bw.state=1,bw.food=20..}}] saturation
kill @e[type=armor_stand,tag=bw.boomer]
execute as @a[tag=bw.in,scores={{bw.lht=1..}}] run scoreboard players remove @s bw.lht 1
execute as @e[type=player,tag=bw.in,scores={{bw.deaths=1..,bw.state=1}}] run function bw:player/died
execute as @e[type=player,tag=bw.in,scores={{bw.state=1}}] at @s unless entity @s[{VOL}] run kill @s
execute as @a[tag=bw.in,scores={{bw.state=2..3}}] at @s unless entity @s[{VOL}] in bw:arena run tp @s 0 95 0
execute as @e[type=marker,tag=bw.base,scores={{bw.bed=1}}] at @s unless block ~ ~ ~ #minecraft:beds run function bw:bed/missing
execute if score #state bw.v matches 3 as @e[type=marker,tag=bw.gen,scores={{bw.rate=1..}}] at @s run function bw:gen/tick
execute as @e[type=item_display,tag=bw.spin] at @s run tp @s ~ ~ ~ ~8 ~
execute in bw:arena as @e[type=item,distance=0..,tag=!bw.seen] run function bw:item/new
''' + "\n".join(f"execute as @a[tag=bw.in,scores={{bw.{o}=1..,bw.state=1}}] at @s run function bw:use/{f}" for o, f in (("utnt", "tnt"), ("ufb", "fireball"), ("ugo", "golem"), ("uto", "tower"), ("umi", "milk"))) + '''
execute as @e[type=marker,tag=bw.fbm] at @s run function bw:fx/fb_tick
execute as @e[type=tnt,tag=bw.tnt] at @s run function bw:fx/tnt_tick
execute in bw:arena as @e[type=egg,distance=0..] at @s run function bw:fx/egg_tick
execute in bw:arena as @e[type=snowball,distance=0..,tag=!bw.bb] at @s run function bw:fx/bug_new
execute as @e[type=marker,tag=bw.bbm] at @s run function bw:fx/bug_tick
execute in bw:arena run kill @e[type=chicken,distance=0..]
''')
fn("item/new", '''
tag @s add bw.seen
execute if items entity @s contents *[custom_data~{bws:1b}] run return run kill @s
execute if items entity @s contents #bw:perma run return run kill @s
execute if items entity @s contents #bw:junk run return run kill @s
execute if items entity @s contents #bw:placeable run item modify entity @s contents bw:placeable
''')
fn("second_game", f'''
scoreboard players add #time bw.v 1
function bw:time/check
execute unless score #state bw.v matches 3 run return 0
execute as @a[tag=bw.in,scores={{bw.state=2}}] run function bw:player/respawn_tick
execute as {PLAY} run function bw:second_player
scoreboard players add #pool bw.v 1
execute if score #pool bw.v matches 6.. run scoreboard players set #pool bw.v 1
execute as @a[tag=bw.in,scores={{bw.milk=1..}}] run scoreboard players remove @s bw.milk 1
# diamond and emerald islands
scoreboard players remove #dt bw.v 1
execute if score #dt bw.v matches ..0 run function bw:gen/diamond
scoreboard players remove #et bw.v 1
execute if score #et bw.v matches ..0 run function bw:gen/emerald
function bw:gen/labels
execute as @e[type=chest_minecart,tag=bw.cart] at @s run function bw:shop/cart_fill
execute as {PLAY} if items entity @s enderchest.* #bw:perma run function bw:gear/no_ender
execute at @e[type=marker,tag=bw.chest] if items block ~ ~ ~ container.* #bw:perma run function bw:gear/no_chest
# keep forges and generators free of player blocks
execute as @e[type=marker,tag=bw.gen] at @s run fill ~-1 ~ ~-1 ~1 ~2 ~1 air replace #bw:placeable
execute as @e[type=marker,tag=bw.rgen] at @s run fill ~-1 ~ ~-1 ~1 ~2 ~1 air replace #bw:placeable
execute as @e[type=marker,tag=bw.spawn] at @s run fill ~ ~ ~ ~ ~1 ~ air replace #bw:placeable
# teams
scoreboard players set @e[type=marker,tag=bw.base] bw.alive 0
execute as @a[tag=bw.in,scores={{bw.state=1..2}}] run function bw:base/count
execute as @e[type=marker,tag=bw.base,scores={{bw.dead=0}}] at @s run function bw:base/second
execute as @e[tag=bw.pet] at @s run function bw:fx/pet_second
function bw:side/update
function bw:game/check
''')
fn("second_player", '''
function bw:util/mine
function bw:gear/sync
''')
fn("base/count", '''
scoreboard players operation #mt bw.v = @s bw.team
execute as @e[type=marker,tag=bw.base] if score @s bw.team = #mt bw.v run scoreboard players add @s bw.alive 1
''')
fn("base/second", f'''
# A team with nobody left (or nobody online for 30s) is out
execute if score @s bw.alive matches 1.. run scoreboard players set @s bw.life 0
execute if score @s bw.alive matches 0 run scoreboard players add @s bw.life 1
execute if score #solo bw.v matches 0 if score @s bw.alive matches 0 if score @s bw.bed matches 0 run return run function bw:base/out with entity @s data
execute if score #solo bw.v matches 0 if score @s bw.life matches 30.. run return run function bw:base/out with entity @s data
scoreboard players operation #mt bw.v = @s bw.team
execute if score @s bw.pool matches 1 if score #pool bw.v matches 5 as @a[tag=bw.in,scores={{bw.state=1}},distance=..20] if score @s bw.team = #mt bw.v run effect give @s regeneration 6 0 true
execute if score @s bw.trcd matches 1.. run return run scoreboard players remove @s bw.trcd 1
execute unless score @s bw.tr1 matches 1.. run return 0
tag @a remove bw.intr
execute as @a[tag=bw.in,scores={{bw.state=1,bw.milk=0}},distance=..12] unless score @s bw.team = #mt bw.v run tag @s add bw.intr
execute if entity @a[tag=bw.intr] run function bw:base/trap
''')
fn("base/out", f'''
scoreboard players set @s bw.dead 1
scoreboard players set @s bw.bed 0
$setblock ~$(hx) ~ ~$(hz) air strict
setblock ~ ~ ~ air strict
$tellraw {IN} ["",{{text:"\\nTEAM ELIMINATED > ",bold:true}},{{text:"$(n) Team",color:"$(c)"}},{{text:" is out!\\n",color:"red"}}]
''')
TITLE_TEAM = "@a[tag=bw.in,tag=bw.mate]"
fn("base/trap", f'''
scoreboard players operation #tr bw.v = @s bw.tr1
scoreboard players operation @s bw.tr1 = @s bw.tr2
scoreboard players operation @s bw.tr2 = @s bw.tr3
scoreboard players set @s bw.tr3 0
scoreboard players set @s bw.trcd 15
tag @a remove bw.mate
execute as @a[tag=bw.in,scores={{bw.state=1..2}}] if score @s bw.team = #mt bw.v run tag @s add bw.mate
execute if score #tr bw.v matches 1 run effect give @a[tag=bw.intr] blindness 8 0
execute if score #tr bw.v matches 1 run effect give @a[tag=bw.intr] slowness 8 0
execute if score #tr bw.v matches 2 run effect give @a[tag=bw.mate,distance=..30] speed 15 1
execute if score #tr bw.v matches 2 run effect give @a[tag=bw.mate,distance=..30] jump_boost 15 1
execute if score #tr bw.v matches 3 run effect clear @a[tag=bw.intr] invisibility
execute if score #tr bw.v matches 3 run effect give @a[tag=bw.intr] glowing 10 0
execute if score #tr bw.v matches 4 run effect give @a[tag=bw.intr] mining_fatigue 10 0
title {TITLE_TEAM} times 5 40 10
title {TITLE_TEAM} subtitle ["",{{selector:"@a[tag=bw.intr]"}},{T(" is in your base!", "yellow")}]
title {TITLE_TEAM} title {T("TRAP TRIGGERED!", "red", bold=True)}
execute as {TITLE_TEAM} at @s run playsound block.note_block.pling master @s ~ ~ ~ 1 2
tellraw @a[tag=bw.intr] {T("You set off a trap!", "red")}
''')
# beds
fn("bed/missing", '''
# Find who mined it. No enemy breaker (own team, creative mode, glitch) = put the bed back.
scoreboard players operation #mt bw.v = @s bw.team
tag @a remove bw.brk
''' + "\n".join(f"execute if score #mt bw.v matches {i} as @a[tag=bw.in,scores={{bw.m{i}=1..}}] run tag @s add bw.brk" for i in range(1, 17)) + f'''
execute as @a[tag=bw.brk] if score @s bw.team = #mt bw.v run tellraw @s {T("You can't destroy your own bed!", "red")}
execute as @a[tag=bw.brk] if score @s bw.team = #mt bw.v run tag @s remove bw.brk
''' + "\n".join(f"scoreboard players set {IN} bw.m{i} 0" for i in range(1, 17)) + '''
execute unless entity @a[tag=bw.brk] run return run function bw:bed/restore with entity @s data
function bw:bed/destroyed with entity @s data
''')
fn("bed/restore", '''
$setblock ~ ~ ~ $(w)_bed[part=foot,facing=$(f)] strict
$setblock ~$(hx) ~ ~$(hz) $(w)_bed[part=head,facing=$(f)] strict
''')
fn("bed/destroyed", f'''
scoreboard players set @s bw.bed 0
scoreboard players add @a[tag=bw.brk,limit=1] bw.bedsb 1
$tellraw {IN} ["",{{text:"\\nBED DESTRUCTION > ",bold:true}},{{text:"$(n) Bed",color:"$(c)"}},{{text:" was destroyed by ",color:"gray"}},{{selector:"@a[tag=bw.brk,limit=1]"}},{{text:"!\\n",color:"gray"}}]
execute as {IN} at @s run playsound entity.ender_dragon.growl master @s ~ ~ ~ 0.6 1.2
execute as @a[tag=bw.in,scores={{bw.state=1..2}}] if score @s bw.team = #mt bw.v run function bw:bed/lost
''')
fn("bed/lost", f'''
title @s times 5 50 10
title @s subtitle {T("You will no longer respawn!")}
title @s title {T("BED DESTROYED!", "red", bold=True)}
execute at @s run playsound entity.wither.death master @s ~ ~ ~ 0.6 1
''')
fn("bed/gone", '''
$setblock ~$(hx) ~ ~$(hz) air strict
setblock ~ ~ ~ air strict
scoreboard players set @s bw.bed 0
''')
# generators
fn("gen/tick", '''
# 100 rate = base speed: 1 iron/s, 1 gold/3s. Emeralds (Forge III+) every 30s
scoreboard players operation @s bw.ia += @s bw.rate
scoreboard players operation @s bw.ga += @s bw.rate
scoreboard players operation @s bw.ea += @s bw.erate
execute if score @s bw.ia matches 2000.. run function bw:gen/iron
execute if score @s bw.ga matches 6000.. run function bw:gen/gold
execute if score @s bw.ea matches 600.. run function bw:gen/base_emerald
''')
DROP = lambda it, y="~0.3": f'summon item ~ {y} ~ {{Tags:["bw.seen"],Item:{{id:"minecraft:{it}",count:1}},Age:-32768s,PickupDelay:5s,Motion:[0d,0.05d,0d]}}'
CNT = lambda it, r: f"scoreboard players set #c bw.v 0\nexecute as @e[type=item,distance=..{r}] if items entity @s contents {it} run function bw:gen/cnt"
fn("gen/cnt", "execute store result score #x bw.v run data get entity @s Item.count\nscoreboard players operation #c bw.v += #x bw.v")
fn("gen/iron", f"scoreboard players remove @s bw.ia 2000\n{CNT('iron_ingot', 3)}\nexecute if score #c bw.v < @s bw.capi run {DROP('iron_ingot')}")
fn("gen/gold", f"scoreboard players remove @s bw.ga 6000\n{CNT('gold_ingot', 3)}\nexecute if score #c bw.v < @s bw.capg run {DROP('gold_ingot')}")
fn("gen/base_emerald", f"scoreboard players remove @s bw.ea 600\n{CNT('emerald', 3)}\nexecute if score #c bw.v matches ..9 run {DROP('emerald')}")
for nm, k, tb, it in (("diamond", "d", DIAMOND, "diamond"), ("emerald", "e", EMERALD, "emerald")):
    fn(f"gen/{nm}", "\n".join(f"execute if score #{k}tier bw.v matches {i} run scoreboard players set #{k}t bw.v {s}\nexecute if score #{k}tier bw.v matches {i} run scoreboard players set #cap bw.v {c}" for i, (s, c) in enumerate(tb))
       + f"\nexecute as @e[type=marker,tag=bw.{k}gen] at @s run function bw:gen/{nm}_drop")
    fn(f"gen/{nm}_drop", f"{CNT(it, 4)}\nexecute if score #c bw.v < #cap bw.v run {DROP(it)}")
fn("gen/labels", "\n".join(f'''execute store result storage bw:tmp g.s int 1 run scoreboard players get #{k}t bw.v
''' + "\n".join(f'execute if score #{k}tier bw.v matches {i} run data modify storage bw:tmp g.t set value "{r}"' for i, r in enumerate(("I", "II", "III"))) + f'''
execute as @e[type=text_display,tag=bw.{k}txt] run function bw:gen/label_{k} with storage bw:tmp g''' for k in "de"))
for k, nm, col in (("d", "Diamond", "aqua"), ("e", "Emerald", "green")):
    fn(f"gen/label_{k}", f'$data modify entity @s text set value ["",{{text:"Tier $(t)\\n",color:"yellow"}},{{text:"{nm}\\n",color:"{col}",bold:true}},{{text:"Spawns in ",color:"yellow"}},{{text:"$(s)",color:"red"}},{{text:" seconds",color:"yellow"}}]')
# timeline
fn("time/check", "\n".join(f"execute if score #time bw.v matches {s} run function bw:time/ev{i}" for i, (s, _) in enumerate(EVENTS)) + "\n"
   + "\n".join(f'execute if score #time bw.v matches {EVENTS[i-1][0] if i else 0}..{s-1} run scoreboard players set #left bw.v {s}\nexecute if score #time bw.v matches {EVENTS[i-1][0] if i else 0}..{s-1} run data modify storage bw:side ev set value "{n}"' for i, (s, n) in enumerate(EVENTS)) + '''
scoreboard players operation #left bw.v -= #time bw.v
scoreboard players operation #m bw.v = #left bw.v
scoreboard players operation #m bw.v /= #60 bw.v
scoreboard players operation #s bw.v = #left bw.v
scoreboard players operation #s bw.v %= #60 bw.v
execute store result storage bw:side m int 1 run scoreboard players get #m bw.v
execute store result storage bw:side s int 1 run scoreboard players get #s bw.v
data modify storage bw:side z set value ""
execute if score #s bw.v matches ..9 run data modify storage bw:side z set value "0"
''')
for i, (k, tier) in enumerate((("d", 1), ("e", 1), ("d", 2), ("e", 2))):
    nm, col = ("Diamond", "aqua") if k == "d" else ("Emerald", "green"); tb = DIAMOND if k == "d" else EMERALD
    fn(f"time/ev{i}", f'''scoreboard players set #{k}tier bw.v {tier}
execute if score #{k}t bw.v matches {tb[tier][0]}.. run scoreboard players set #{k}t bw.v {tb[tier][0]}
tellraw {IN} ["",{T(nm + " Generators", col)},{T(" are now Tier ", "yellow")},{T("I" * (tier + 1), "red")}]''')
fn("time/ev4", f'''
execute as @e[type=marker,tag=bw.base,scores={{bw.bed=1}}] at @s run function bw:bed/gone with entity @s data
title {IN} times 5 50 10
title {IN} subtitle {T("Nobody respawns any more")}
title {IN} title {T("ALL BEDS DESTROYED", "red", bold=True)}
execute as {IN} at @s run playsound entity.ender_dragon.growl master @s
''')
fn("time/ev5", f'''
gamerule mob_griefing true
execute in bw:arena run gamerule mob_griefing true
execute as @e[type=marker,tag=bw.base,scores={{bw.dead=0}}] run function bw:time/dragon
execute as @e[type=marker,tag=bw.base,scores={{bw.dead=0,bw.dragon=1}}] run function bw:time/dragon
title {IN} times 5 50 10
title {IN} title {T("SUDDEN DEATH", "red", bold=True)}
''')
fn("time/dragon", 'execute in bw:arena run summon ender_dragon 0 105 0 {DragonPhase:0,Tags:["bw.ent"]}')
fn("time/ev6", "scoreboard players set #win bw.v 0\nfunction bw:game/finish")
# sidebar
fn("side/setup", "scoreboard players reset * bw.side\nscoreboard players set ev bw.side 20\nscoreboard players set b1 bw.side 19\nscoreboard players set b2 bw.side 1\nscoreboard players set ft bw.side 0\n"
   'scoreboard players display name b1 bw.side ""\nscoreboard players display name b2 bw.side ""\nscoreboard players display name ft bw.side {text:"Bed Wars datapack",color:"dark_gray"}\n'
   "data remove storage bw:side t\n" + "\n".join(f"data modify storage bw:side t{i} set value '\"\"'" for i in range(1, 17)) + "\n"
   + "\n".join(f"execute if score #n bw.v matches {i}.. run scoreboard players set l{i} bw.side {19-i}" for i in range(1, 9)) + "\nfunction bw:side/update")
fn("side/update", f'''
execute as @e[type=marker,tag=bw.base] run function bw:side/team
execute if score #n bw.v matches ..8 run function bw:side/narrow with storage bw:side
execute if score #n bw.v matches 9.. run function bw:side/wide with storage bw:side
''')
fn("side/team", '''
data modify storage bw:tmp tm2 set from entity @s data
data modify storage bw:tmp tm2.s set value '{text:"✔",color:"green",bold:true}'
execute if score @s bw.bed matches 0 store result storage bw:tmp tm2.k int 1 run scoreboard players get @s bw.alive
execute if score @s bw.bed matches 0 run function bw:side/alive with storage bw:tmp tm2
execute if score @s bw.dead matches 1 run data modify storage bw:tmp tm2.s set value '{text:"✘",color:"red",bold:true}'
function bw:side/team_set with storage bw:tmp tm2
''')
fn("side/alive", "$data modify storage bw:tmp tm2.s set value '{text:\"$(k)\",color:\"yellow\"}'")
fn("side/team_set", "$data modify storage bw:side t$(t) set value '[\"\",{text:\"$(n) \",color:\"$(c)\"},$(s)]'")
EVL = '$scoreboard players display name ev bw.side ["",{text:"$(ev) in ",color:"white"},{text:"$(m):$(z)$(s)",color:"green"}]\n'
fn("side/narrow", EVL + "\n".join(f"$scoreboard players display name l{i} bw.side $(t{i})" for i in range(1, 9)))
fn("side/wide", EVL + "\n".join(f'$scoreboard players display name l{i} bw.side ["",$(t{i}),"   ",$(t{i+8})]' for i in range(1, 9)))
# end of match
fn("game/check", '''
execute if score #solo bw.v matches 1 run return 0
execute store result score #live bw.v if entity @e[type=marker,tag=bw.base,scores={bw.dead=0}]
execute if score #live bw.v matches 2.. run return 0
scoreboard players set #win bw.v 0
execute as @e[type=marker,tag=bw.base,scores={bw.dead=0}] run scoreboard players operation #win bw.v = @s bw.team
function bw:game/finish
''')
fn("game/finish", f'''
scoreboard players set #state bw.v 4
scoreboard players set #end bw.v 12
tag @a remove bw.winner
execute if score #win bw.v matches 1.. as {IN} if score @s bw.team = #win bw.v if score @s bw.gid = #gid bw.v run tag @s add bw.winner
title {IN} times 5 100 20
title {IN} subtitle {T("Thanks for playing", "gray")}
title @a[tag=bw.in,tag=!bw.winner] title {T("GAME OVER!", "red", bold=True)}
title @a[tag=bw.winner] title {T("VICTORY!", "gold", bold=True)}
tellraw {IN} {T("------------- BED WARS -------------", "green", bold=True)}
execute if entity @a[tag=bw.winner] run tellraw {IN} ["",{T("Winner: ", "yellow")},{{selector:"@a[tag=bw.winner]"}}]
execute unless entity @a[tag=bw.winner] run tellraw {IN} {T("It's a draw!", "yellow")}
execute as {IN} if score @s bw.gid = #gid bw.v run tellraw {IN} ["",{NAME},{T(": kills ", "gray")},{{score:{{name:"@s",objective:"bw.kills"}},color:"white"}},{T(", final kills ", "gray")},{{score:{{name:"@s",objective:"bw.finals"}},color:"white"}},{T(", beds ", "gray")},{{score:{{name:"@s",objective:"bw.bedsb"}},color:"white"}}]
effect give @a[tag=bw.in,scores={{bw.state=1}}] resistance 15 4 true
''')
fn("game/ending", f'''
scoreboard players remove #end bw.v 1
execute at @a[tag=bw.winner] run summon firework_rocket ~ ~1 ~ {{LifeTime:20,FireworksItem:{{id:"minecraft:firework_rocket",count:1,components:{{"minecraft:fireworks":{{flight_duration:1b,explosions:[{{shape:"large_ball",colors:[I;16766720,65280,16711680]}}]}}}}}}}}
execute if score #end bw.v matches ..0 run function bw:reset
''')
fn("reset", f'''
# Ends the match, sends everybody to the lobby and wipes the arena
execute if score #state bw.v matches 0 run return run tellraw @s {T("Nothing to reset: the arena is already clear.", "gray")}
execute if score #state bw.v matches 5 run return 0
scoreboard players set #state bw.v 5
schedule clear bw:start/wait
scoreboard objectives setdisplay sidebar
execute as @a[tag=bw.in,scores={{bw.state=1..}}] run clear @s
execute as {IN} run function bw:player/to_lobby
execute if data storage bw:cfg rules run function bw:rules/restore
execute in bw:arena run kill @e[type=!player,distance=0..,tag=!bw.lobby]
scoreboard players set #clr bw.v 0
tellraw {IN} {T("Resetting the arena...", "gray")}
function bw:clear/step
''')
CH = [(x, z) for x in range(-8, 8) for z in range(-8, 8)]
fn("clear/step", '''
execute unless score #state bw.v matches 5 run return 0
execute store result storage bw:tmp cl.i int 1 run scoreboard players get #clr bw.v
execute in bw:arena run function bw:clear/run with storage bw:tmp cl
scoreboard players add #clr bw.v 1
execute if score #clr bw.v matches ..63 run return run schedule function bw:clear/step 1t
execute in bw:arena run kill @e[type=!player,distance=0..,tag=!bw.lobby]
execute in bw:arena run forceload remove -128 -128 127 127
scoreboard players set #state bw.v 0
tellraw @a[tag=bw.in] {text:"Arena is clean. Ready for the next match!",color:"green"}
''')
fn("clear/run", "$function bw:clear/$(i)")
for i in range(64): fn(f"clear/{i}", "\n".join(f"fill {x*16} 30 {z*16} {x*16+15} 157 {z*16+15} air strict" for x, z in CH[i*4:i*4+4]))

# ---------------------------------------------------------------- special items
fn("fx/src", "tag @a remove bw.src\nexecute as @a[tag=bw.in] if score @s bw.id = #oid bw.v run tag @s add bw.src")
def boom(name, lvl, rad, own, dmg):
    fn(f"fx/{name}", f'''
function bw:fx/src
summon armor_stand ~ ~ ~ {{Tags:["bw.boomer","bw.ent"],Marker:1b,Invisible:1b,NoGravity:1b,Invulnerable:1b,equipment:{{mainhand:{{id:"minecraft:stone",count:1,components:{{"minecraft:enchantments":{{"bw:boom":{lvl}}}}}}}}}}}
execute as @a[tag=bw.in,scores={{bw.state=1}},distance=..{rad}] run function bw:fx/{name}_hurt
''')
    fn(f"fx/{name}_hurt", f'''
execute if entity @s[tag=bw.src] run return run damage @s {own} minecraft:explosion
execute if entity @a[tag=bw.src] run return run damage @s {dmg} minecraft:player_explosion by @a[tag=bw.src,limit=1]
damage @s {dmg} minecraft:explosion
''')
boom("boom1", 1, 4, 2, 4); boom("boom2", 2, 5, 4, 8)
fn("use/fireball", '''
scoreboard players set @s bw.ufb 0
execute in bw:arena positioned 0.0 0.0 0.0 run summon marker ^ ^ ^1 {Tags:["bw.vec","bw.ent"]}
execute anchored eyes positioned ^ ^ ^1.2 run summon fireball ~ ~ ~ {ExplosionPower:0b,acceleration_power:0.06d,Tags:["bw.fb","bw.fbn","bw.ent"],Passengers:[{id:"minecraft:marker",Tags:["bw.fbm","bw.fbmn","bw.ent"]}]}
data modify entity @e[type=fireball,tag=bw.fbn,limit=1] Motion set from entity @e[type=marker,tag=bw.vec,limit=1] Pos
data modify entity @e[type=fireball,tag=bw.fbn,limit=1] Owner set from entity @s UUID
scoreboard players operation @e[type=marker,tag=bw.fbmn] bw.id = @s bw.id
scoreboard players set @e[type=marker,tag=bw.fbmn] bw.fuse 120
tag @e[type=fireball,tag=bw.fbn] remove bw.fbn
tag @e[type=marker,tag=bw.fbmn] remove bw.fbmn
kill @e[type=marker,tag=bw.vec]
playsound entity.ghast.shoot player @a ~ ~ ~ 1 1
''')
fn("fx/fb_tick", '''
# The marker rides the fireball. When its ride is gone, the fireball hit something.
scoreboard players remove @s bw.fuse 1
execute if score @s bw.fuse matches ..0 on vehicle run kill @s
execute if score @s bw.fuse matches ..0 run return run kill @s
scoreboard players set #r bw.v 0
execute on vehicle run scoreboard players set #r bw.v 1
execute if score #r bw.v matches 1 run return 0
scoreboard players operation #oid bw.v = @s bw.id
function bw:fx/boom1
kill @s
''')
fn("use/tnt", '''
scoreboard players set @s bw.utnt 0
scoreboard players set #ray bw.v 70
scoreboard players set #lit bw.v 0
execute anchored eyes positioned ^ ^ ^ run function bw:use/tnt_ray
# looked away in that instant: search around the player instead
execute if score #lit bw.v matches 0 run function bw:use/tnt_scan
''')
fn("use/tnt_scan", "\n".join(f"execute positioned ~ ~{k} ~ run function bw:use/tnt_scan_y" for k in range(-5, 8)))
fn("use/tnt_scan_y", "\n".join(f"execute positioned ~{k} ~ ~ run function bw:use/tnt_scan_z" for k in range(-6, 7)))
fn("use/tnt_scan_z", "\n".join(f"execute positioned ~ ~ ~{k} if block ~ ~ ~ tnt align xyz positioned ~0.5 ~ ~0.5 run function bw:use/tnt_light" for k in range(-6, 7)))
fn("use/tnt_ray", '''
execute if block ~ ~ ~ tnt align xyz positioned ~0.5 ~ ~0.5 run return run function bw:use/tnt_light
scoreboard players remove #ray bw.v 1
execute if score #ray bw.v matches 1.. positioned ^ ^ ^0.1 run function bw:use/tnt_ray
''')
fn("use/tnt_light", '''
scoreboard players set #lit bw.v 1
setblock ~ ~ ~ air
summon tnt ~ ~ ~ {fuse:100s,Tags:["bw.tnt","bw.tntn","bw.ent"]}
scoreboard players operation @e[type=tnt,tag=bw.tntn] bw.id = @s bw.id
scoreboard players set @e[type=tnt,tag=bw.tntn] bw.fuse 52
tag @e[type=tnt] remove bw.tntn
playsound entity.tnt.primed block @a ~ ~ ~
''')
fn("fx/tnt_tick", '''
scoreboard players remove @s bw.fuse 1
execute if score @s bw.fuse matches 1.. run return 0
scoreboard players operation #oid bw.v = @s bw.id
execute positioned ~ ~0.5 ~ run function bw:fx/boom2
kill @s
''')
fn("fx/egg_tick", '''
scoreboard players add @s bw.fuse 1
execute if score @s bw.fuse matches 32.. run return run kill @s
execute if score @s bw.fuse matches ..2 run return 0
scoreboard players set #et2 bw.v 0
execute on origin run scoreboard players operation #et2 bw.v = @s bw.team
''' + "\n".join(f"execute if score #et2 bw.v matches {i+1} run fill ~ ~-2 ~ ~1 ~-2 ~1 {c}_wool replace air" for i, c in enumerate(COLS)) + "\nplaysound block.wool.place block @a ~ ~ ~ 0.6 1.4")
fn("fx/bug_new", '''
tag @s add bw.bb
summon marker ~ ~ ~ {Tags:["bw.bbm","bw.bbn","bw.ent"]}
scoreboard players set #et2 bw.v 0
execute on origin run scoreboard players operation #et2 bw.v = @s bw.team
scoreboard players operation @e[type=marker,tag=bw.bbn] bw.team = #et2 bw.v
ride @e[type=marker,tag=bw.bbn,limit=1] mount @s
tag @e[type=marker,tag=bw.bbn] remove bw.bbn
''')
def pet(kind, mob, life, extra=""):
    return f'''summon {mob} ~ ~ ~ {{Tags:["bw.pet","bw.petn","bw.{kind}","bw.ent"],PersistenceRequired:1b,DeathLootTable:"minecraft:empty"{extra}}}
scoreboard players operation @e[tag=bw.petn] bw.team = @s bw.team
scoreboard players set @e[tag=bw.petn] bw.life {life}
execute as @e[tag=bw.petn] run function bw:util/join
tag @e[tag=bw.petn] remove bw.petn'''
fn("fx/bug_tick", f'''
scoreboard players set #r bw.v 0
execute on vehicle run scoreboard players set #r bw.v 1
execute if score #r bw.v matches 1 run return 0
{pet("bug", "silverfish", 15)}
kill @s
''')
fn("use/golem", f"scoreboard players set @s bw.ugo 0\n{pet('golem', 'iron_golem', 240, ',Silent:1b')}\nplaysound entity.iron_golem.repair player @a ~ ~ ~")
fn("fx/pet_second", '''
scoreboard players remove @s bw.life 1
execute if score @s bw.life matches ..0 run return run kill @s
execute unless entity @s[tag=bw.golem] run return 0
# Provoke the golem at the nearest enemy
scoreboard players operation #mt bw.v = @s bw.team
tag @a remove bw.tgt
execute as @a[tag=bw.in,scores={bw.state=1},distance=..14] unless score @s bw.team = #mt bw.v run tag @s add bw.tgt
execute if entity @a[tag=bw.tgt] run damage @s 0.01 minecraft:mob_attack by @a[tag=bw.tgt,sort=nearest,limit=1]
''')
fn("use/milk", f"scoreboard players set @s bw.umi 0\nscoreboard players set @s bw.milk 30\ntellraw @s {T('Traps ignore you for 30 seconds.', 'green')}")
tw = []
for d, (dx, dz) in {"south": (0, 1), "west": (-1, 0), "north": (0, -1), "east": (1, 0)}.items():
    cx, cz = dx * 3, dz * 3; L = []
    for y in range(0, 5):
        for x, z in TOWER_WALL:
            if y < 2 and (x, z) == (-dx, -dz): continue            # doorway faces the player
            L.append(f"$fill ~{cx+x} ~{y} ~{cz+z} ~{cx+x} ~{y} ~{cz+z} $(w)_wool keep")
    for y in range(0, 6): L.append(f"fill ~{cx} ~{y} ~{cz} ~{cx} ~{y} ~{cz} ladder[facing={ {(0,1):'north',(-1,0):'east',(0,-1):'south',(1,0):'west'}[(dx,dz)] }] keep")
    for x in range(-2, 3):
        for z in range(-2, 3):
            if (x, z) != (0, 0): L.append(f"$fill ~{cx+x} ~5 ~{cz+z} ~{cx+x} ~5 ~{cz+z} $(w)_wool keep")
            if max(abs(x), abs(z)) == 2 and (x + z) % 2 == 0: L.append(f"$fill ~{cx+x} ~6 ~{cz+z} ~{cx+x} ~6 ~{cz+z} $(w)_wool keep")
    fn(f"use/tower_{d}", "\n".join(L))
fn("use/tower", '''
scoreboard players set @s bw.uto 0
function bw:util/mine
execute if entity @s[y_rotation=-45..45] align xyz run return run function bw:use/tower_south with storage bw:tmp tm
execute if entity @s[y_rotation=45..135] align xyz run return run function bw:use/tower_west with storage bw:tmp tm
execute if entity @s[y_rotation=135..-135] align xyz run return run function bw:use/tower_north with storage bw:tmp tm
execute align xyz run function bw:use/tower_east with storage bw:tmp tm
''')

# ---------------------------------------------------------------- shop
WT = "$(w)"      # wool colour macro
P_ENCH = lambda **k: k
GIVE = {
    "glass": "give @s glass%s 4" % BLK, "endstone": "give @s end_stone%s 12" % BLK, "ladder": "give @s ladder%s 8" % BLK, "planks": "give @s oak_planks%s 16" % BLK,
    "obsidian": "give @s obsidian%s 4" % BLK, "sponge": "give @s sponge%s 4" % BLK, "tnt": "give @s tnt[%s] 1" % PUT, "water": "give @s water_bucket[%s] 1" % PUT,
    "kbstick": 'give @s stick[enchantments={"minecraft:knockback":1},item_name="Knockback Stick",%s]' % BRK, "arrow": "give @s arrow 6", "bow": "give @s bow[unbreakable={}]",
    "bow2": 'give @s bow[enchantments={"minecraft:power":1},unbreakable={}]', "bow3": 'give @s bow[enchantments={"minecraft:power":1,"minecraft:punch":1},unbreakable={}]',
    "speed": 'give @s potion[item_name="Speed II (45s)",potion_contents={custom_color:8171462,custom_effects:[{id:"minecraft:speed",amplifier:1,duration:900}]}]',
    "jump": 'give @s potion[item_name="Jump Boost V (45s)",potion_contents={custom_color:2293580,custom_effects:[{id:"minecraft:jump_boost",amplifier:4,duration:900}]}]',
    "invis": 'give @s potion[item_name="Invisibility (30s)",potion_contents={custom_color:8356754,custom_effects:[{id:"minecraft:invisibility",amplifier:0,duration:600,show_particles:false}]}]',
    "gapple": "give @s golden_apple", "bedbug": 'give @s snowball[item_name="Bed Bug"]', "pearl": "give @s ender_pearl", "egg": 'give @s egg[item_name="Bridge Egg"]',
    "milk": 'give @s milk_bucket[item_name="Magic Milk"]',
    "golem": "give @s " + use_item("clay_ball", "iron_golem_spawn_egg", "Dream Defender", "white"), "fireball": "give @s " + use_item("fire_charge", "fire_charge", "Fireball", "gold"),
    "tower": "give @s " + use_item("brick", "chest", "Popup Tower", "yellow"),
}
fn("shop/run", "$function bw:shop/i$(id) with storage bw:tmp tm")
for c, it in CUR.items():
    fn(f"shop/pay_{c}", f'''
scoreboard players set #ok bw.v 0
execute store result score #have bw.v run clear @s {it} 0
execute if score #have bw.v < #cost bw.v run return run function bw:shop/poor
execute store result storage bw:tmp pay.n int 1 run scoreboard players get #cost bw.v
function bw:shop/take_{c} with storage bw:tmp pay
scoreboard players set #ok bw.v 1
playsound block.note_block.pling player @s ~ ~ ~ 1 1.8
''')
    fn(f"shop/take_{c}", f"$clear @s {it} $(n)")
fn("shop/poor", f"tellraw @s {T('You do not have enough resources!', 'red')}\nplaysound entity.villager.no player @s")
def pay(s, b, cur):
    h = f"scoreboard players set #cost bw.v {s}\n" + (f"execute if score #big bw.v matches 1 run scoreboard players set #cost bw.v {b}\n" if s != b else "")
    return h + f"function bw:shop/pay_{cur}\nexecute unless score #ok bw.v matches 1 run return 0\n"
OWN = f"run return run tellraw @s {T('You already have that!', 'red')}"
IID = {}
for i, (k, tab, name, amt, cur, s, b, tip) in enumerate(ITEMS):
    IID[k] = 10 + i; pre = ""
    if k in ("wool", "clay"): g = f"$give @s $(w)_{'wool' if k=='wool' else 'terracotta'}{BLK} 16"
    elif k.endswith("_sword"): g = f"give @s {k}{tool()}\nclear @s wooden_sword\nfunction bw:gear/sync"
    elif tab == "armor":
        lv = {"chain": 1, "ironarmor": 2, "diaarmor": 3}[k]; pre = f"execute if score @s bw.armor matches {lv}.. {OWN}\n"; g = f"scoreboard players set @s bw.armor {lv}\nfunction bw:gear/armor"
    elif k == "shears": pre = f"execute if score @s bw.shears matches 1 {OWN}\n"; g = "scoreboard players set @s bw.shears 1\nfunction bw:gear/sync"
    else: g = GIVE[k]
    fn(f"shop/i{10+i}", pre + pay(s, b, cur) + g)
IP, IA = 60, 61
for iid, ob, tiers, f in ((IP, "pick", PICKS, "pick"), (IA, "axe", AXES, "axe")):
    fn(f"shop/i{iid}", f"execute if score @s bw.{ob} matches 4.. {OWN}\n" + "\n".join(f"execute if score @s bw.{ob} matches {i} run return run function bw:shop/{ob}{i+1}" for i in range(4)))
    for i, (n, it, c, p, e) in enumerate(tiers): fn(f"shop/{ob}{i+1}", pay(p, p, c) + f"scoreboard players set @s bw.{ob} {i+1}\nfunction bw:gear/{f}")
UID = {}; NEAR = "@a[tag=bw.in,tag=bw.mate]"
for i, (k, name, cs, cb, tip) in enumerate(UPGRADES):
    UID[k] = 70 + i
    fn(f"shop/i{70+i}", f"execute if score {MYB} bw.{k} matches {len(cs)}.. {OWN}\n" + "\n".join(f"execute if score {MYB} bw.{k} matches {l} run return run function bw:shop/u_{k}{l+1} with storage bw:tmp tm" for l in range(len(cs))))
    for l in range(len(cs)):
        after = ""
        if k == "forge":
            r, ci, cg, em = FORGE[l + 1]
            after = "\n" + "\n".join(f"scoreboard players set {MYG} bw.{o} {v}" for o, v in dict(rate=r, capi=ci, capg=cg, erate=em).items())
        if k == "prot": after = "\nexecute as @a[tag=bw.mate,scores={bw.state=1}] run function bw:gear/armor"
        if k == "sharp": after = "\nexecute as @a[tag=bw.mate,scores={bw.state=1}] run function bw:gear/sharp"
        fn(f"shop/u_{k}{l+1}", pay(cs[l], cb[l], D) + f"scoreboard players set {MYB} bw.{k} {l+1}\n$function bw:shop/bought {{n:\"{name}{' ' + 'I II III IV'.split()[l] if len(cs) > 1 else ''}\"}}".replace("$function", "function") + after)
fn("shop/bought", f'''
tag @a remove bw.mate
execute as @a[tag=bw.in,scores={{bw.state=1..2}}] if score @s bw.team = #mt bw.v run tag @s add bw.mate
$tellraw {NEAR} ["",{NAME},{T(" purchased ", "green")},{{text:"$(n)",color:"gold"}}]
''')
for i, (n, tip) in enumerate(TRAPS):
    fn(f"shop/i{80+i}", f"execute if score {MYB} bw.tr3 matches 1.. run return run tellraw @s {T('Your trap queue is full (3).', 'red')}\nscoreboard players set #cost bw.v {TRAP_COST[0]}\n"
       f"execute if score {MYB} bw.tr1 matches 1.. run scoreboard players set #cost bw.v {TRAP_COST[1]}\nexecute if score {MYB} bw.tr2 matches 1.. run scoreboard players set #cost bw.v {TRAP_COST[2]}\n"
       f"function bw:shop/pay_{D}\nexecute unless score #ok bw.v matches 1 run return 0\nfunction bw:shop/bought {{n:\"{n}\"}}\n"
       f"execute unless score {MYB} bw.tr1 matches 1.. run return run scoreboard players set {MYB} bw.tr1 {i+1}\nexecute unless score {MYB} bw.tr2 matches 1.. run return run scoreboard players set {MYB} bw.tr2 {i+1}\nscoreboard players set {MYB} bw.tr3 {i+1}")
# The shop menu. Every slot holds an icon marked custom_data {bws:1b,id:N}. Taking one out in any way (click, shift, number key)
# means "buy N" or "open tab N": shop/player takes the icon back and acts on it, shop/cart_fill puts the menu in order again.
fn("shop/player", f'''
execute store result score #q bw.v run clear @s {ICON} 0
execute if score #q bw.v matches ..0 run return 0
scoreboard players set #b bw.v 0
function bw:shop/which
clear @s {ICON}
execute unless score #state bw.v matches 3 run return 0
execute if score #b bw.v matches 1..6 run return run function bw:shop/tab
execute if score #b bw.v matches 10.. run function bw:shop/buy
''')
fn("shop/which", "\n".join(f"execute store result score #q bw.v run clear @s *[custom_data~{{bws:1b,id:{i}}}] 0\nexecute if score #q bw.v matches 1.. run return run scoreboard players set #b bw.v {i}"
   for i in list(range(1, 7)) + list(IID.values()) + [IP, IA] + list(UID.values()) + [80 + i for i in range(len(TRAPS))]))
fn("shop/buy", '''
function bw:util/mine
execute store result storage bw:tmp b.id int 1 run scoreboard players get #b bw.v
function bw:shop/run with storage bw:tmp b
''')
# The tab icon with id N sits in slot N, so the chest that lost it is the one that was clicked
fn("shop/tab", "playsound ui.button.click master @s ~ ~ ~ 0.4\n"
   + "\n".join(f"execute if score #b bw.v matches {i} as @e[type=chest_minecart,tag=bw.cart,distance=..14] unless score @s bw.page matches 9 unless items entity @s container.{i} *[custom_data~{{bws:1b,id:{i}}}] run scoreboard players set @s bw.page {i}" for i in range(1, 7)))
fn("shop/back", '''
tag @e[type=item,tag=bw.back] remove bw.back
summon item ~ ~1 ~ {Tags:["bw.back","bw.seen"],Item:{id:"minecraft:stone",count:1},PickupDelay:0s}
$item replace entity @e[type=item,tag=bw.back,limit=1] contents from block ~ ~ ~ container.$(s)
$item replace block ~ ~ ~ container.$(s) with air
execute at @p[tag=bw.in,scores={bw.state=1}] run tp @e[type=item,tag=bw.back,limit=1] ~ ~ ~
''')
IHIDE = 'tooltip_display={hidden_components:["minecraft:attribute_modifiers","minecraft:enchantments","minecraft:potion_contents","minecraft:unbreakable"]}'
def icon(slot, iid, item, name, color, lines, n=1, glint=False, comp=""):
    lore = ",".join("{" + f'text:{J(t)},color:"{c}",italic:false' + (f',extra:[{{text:{J(x)},color:"{xc}"}}]' if x else "") + "}" for t, c, x, xc in lines)
    line = (f'item replace block ~ ~ ~ container.{slot} with {item}[custom_data={{bws:1b,id:{iid}}},custom_name={{text:{J(name)},color:"{color}",italic:false}},lore=[{lore}],'
            f'{IHIDE},enchantment_glint_override={"true" if glint else "false"}{comp}] {n}')
    return ("$" if "$(" in line else "") + line
def blank(slot): return f"item replace block ~ ~ ~ container.{slot} with gray_stained_glass_pane[custom_data={{bws:1b,id:0}},tooltip_display={{hide_tooltip:true}}]"
def offer(price, cur, tip): return [("Cost: ", "gray", f"{price} {cur.title()}", CCOL[cur]), (tip, "gray", "", ""), ("Click to buy", "yellow", "", "")]
IOF = {"wool": "$(w)_wool", "clay": "$(w)_terracotta", "endstone": "end_stone", "planks": "oak_planks", "kbstick": "stick", "bow2": "bow", "bow3": "bow", "chain": "chainmail_boots",
       "ironarmor": "iron_boots", "diaarmor": "diamond_boots", "speed": "potion", "jump": "potion", "invis": "potion", "gapple": "golden_apple", "bedbug": "snowball", "golem": "iron_golem_spawn_egg",
       "fireball": "fire_charge", "pearl": "ender_pearl", "water": "water_bucket", "milk": "milk_bucket", "tower": "chest"}
IGLOW = {"kbstick", "bow2", "bow3"}; ICOMP = {"speed": 8171462, "jump": 2293580, "invis": 8356754}
TABS = [("quick", "Quick Buy", "nether_star"), ("blocks", "Blocks", "bricks"), ("combat", "Combat", "golden_sword"), ("armor", "Armor", "chainmail_chestplate"), ("tools", "Tools", "stone_pickaxe"), ("utility", "Potions and Utility", "brewing_stand")]
GRID = list(range(10, 17)) + list(range(19, 26))          # two rows of seven under the tabs
add("shop/draw", "# @s = the player nearest to the chest, position = the chest\nfunction bw:util/mine")
for num, (pg, _, _) in enumerate(TABS, 1):
    keys = QUICK + ["pick", "axe"] if pg == "quick" else [x[0] for x in ITEMS if x[1] == pg] + (["pick", "axe"] if pg == "tools" else [])
    assert len(keys) <= len(GRID), pg
    for big in (0, 1):
        L = [icon(i, i, it, nm, "green" if i == num else "yellow", [("You are here" if i == num else "Click to open", "gray", "", "")], glint=i == num) for i, (_, nm, it) in enumerate(TABS, 1)]
        for slot, k in zip(GRID, keys):
            if k in ("pick", "axe"):
                tiers, iid, nm = (PICKS, IP, "Pickaxe") if k == "pick" else (AXES, IA, "Axe")
                L += [f"execute if score @s bw.{k} matches {i} run " + icon(slot, iid, it, n, "white", offer(p, c, "Drops one level when you die, never below wood.")) for i, (n, it, c, p, e) in enumerate(tiers)]
                L.append(f"execute if score @s bw.{k} matches 4 run " + icon(slot, iid, tiers[3][1], nm + ": max level", "green", [("You have the best one.", "gray", "", "")], glint=True))
            else:
                _, tab, name, amt, cur, sm, bg, tip = next(x for x in ITEMS if x[0] == k)
                L.append(icon(slot, IID[k], IOF.get(k, k), name + (f" x{amt}" if amt > 1 else ""), "white", offer(bg if big else sm, cur, tip), amt, k in IGLOW, f",potion_contents={{custom_color:{ICOMP[k]}}}" if k in ICOMP else ""))
        used = set(range(1, 7)) | set(GRID[:len(keys)]); L += [blank(i) for i in range(27) if i not in used]
        fn(f"shop/d{big}_{num}", "\n".join(L))
        add("shop/draw", f"execute if score #big bw.v matches {big} if score #pg bw.v matches {num} run return run function bw:shop/d{big}_{num} with storage bw:tmp tm")
add("shop/draw", "function bw:shop/draw_upg")
UI = {"sharp": "iron_sword", "prot": "iron_chestplate", "haste": "golden_pickaxe", "forge": "furnace", "pool": "beacon", "dragon": "dragon_egg"}
USLOT = [1, 2, 3, 5, 6, 7]; TSLOT = [10, 12, 14, 16]; QSLOT = [21, 22, 23]; TI = ["tripwire_hook", "feather", "redstone_torch", "iron_pickaxe"]; L = []
for slot, (k, name, cs, cb, tip) in zip(USLOT, UPGRADES):
    for l in range(len(cs)):
        lvl = " " + "I II III IV".split()[l] if len(cs) > 1 else ""
        for big, c in ((0, cs), (1, cb)): L.append(f"execute if score #big bw.v matches {big} if score {MYB} bw.{k} matches {l} run " + icon(slot, UID[k], UI[k], name + lvl, "aqua", offer(c[l], D, tip)))
    L.append(f"execute if score {MYB} bw.{k} matches {len(cs)}.. run " + icon(slot, UID[k], UI[k], name + ": maxed", "green", [(tip, "gray", "", "")], glint=True))
L.append("scoreboard players set #tq bw.v 0\n" + "\n".join(f"execute if score {MYB} bw.tr{i} matches 1.. run scoreboard players set #tq bw.v {i}" for i in (1, 2, 3)))
for i, (slot, (n, tip)) in enumerate(zip(TSLOT, TRAPS)):
    L += [f"execute if score #tq bw.v matches {q} run " + icon(slot, 80 + i, TI[i], n, "yellow", offer(TRAP_COST[q], D, tip)) for q in range(3)]
    L.append(f"execute if score #tq bw.v matches 3 run " + icon(slot, 80 + i, TI[i], n, "red", [(tip, "gray", "", ""), ("Your trap queue is full (3).", "red", "", "")]))
for q, slot in enumerate(QSLOT, 1):
    L.append(icon(slot, 0, "light_gray_stained_glass_pane", f"Trap {q}: empty", "gray", [("Traps you buy wait here and go off in order.", "gray", "", "")]))
    L += [f"execute if score {MYB} bw.tr{q} matches {i+1} run " + icon(slot, 0, TI[i], f"Trap {q}: {n}", "yellow", [(tip, "gray", "", "")], glint=True) for i, (n, tip) in enumerate(TRAPS)]
fn("shop/draw_upg", "\n".join(L + [blank(i) for i in range(27) if i not in USLOT + TSLOT + QSLOT]))

# Clicking the villager itself. No command can open a chest menu, so while a player looks at a shop villager from close by, a chest
# minecart of their own sits on the villager and catches the click. BedWars_Java_ResourcePack makes minecarts invisible.
# It is only a little wider than the villager and leaves when they look away, so it does not get in the way of a fight.
KEEP = "@e[type=interaction,tag=bw.npc,tag=bw.ent,sort=nearest,limit=1]"; CART = "@e[type=chest_minecart,tag=bw.cur,limit=1]"
fn("shop/look", "scoreboard players set #ray bw.v 22\nexecute anchored eyes positioned ^ ^ ^ run function bw:shop/look_ray")
fn("shop/look_ray", '''
# Both 1-block boxes touch the villager's hitbox only when this point is inside it
execute if entity @e[type=interaction,tag=bw.npc,tag=bw.ent,dx=0] positioned ~-1 ~-1 ~-1 if entity @e[type=interaction,tag=bw.npc,tag=bw.ent,dx=0] positioned ~1 ~1 ~1 run return run function bw:shop/look_hit
scoreboard players remove #ray bw.v 1
execute if score #ray bw.v matches 1.. positioned ^ ^ ^0.25 run function bw:shop/look_ray
''')
fn("shop/look_hit", f'''
tag @e[type=chest_minecart,tag=bw.cur] remove bw.cur
scoreboard players operation #own bw.v = @s bw.id
execute as @e[type=chest_minecart,tag=bw.cart] if score @s bw.id = #own bw.v run tag @s add bw.cur
execute unless entity {CART} at {KEEP} run function bw:shop/cart_new
# Take the nearest villager first, then check which one it is (a tag inside the selector would match either villager)
execute as {KEEP} if entity @s[tag=bw.nupg] unless score {CART} bw.page matches 9 as {CART} run function bw:shop/cart_kind {{p:9}}
execute as {KEEP} if entity @s[tag=bw.nshop] unless score {CART} bw.page matches 1..6 as {CART} run function bw:shop/cart_kind {{p:1}}
scoreboard players set {CART} bw.life 6
# The cart is 0.7 high: put it where the player is looking (feet, waist, chest, head)
execute positioned ~ ~1.45 ~ if entity @e[type=interaction,tag=bw.npc,tag=bw.ent,dx=0] at {KEEP} run return run tp {CART} ~ ~ ~
execute positioned ~ ~1.02 ~ if entity @e[type=interaction,tag=bw.npc,tag=bw.ent,dx=0] at {KEEP} run return run tp {CART} ~ ~0.42 ~
execute positioned ~ ~0.58 ~ if entity @e[type=interaction,tag=bw.npc,tag=bw.ent,dx=0] at {KEEP} run return run tp {CART} ~ ~0.85 ~
execute at {KEEP} run tp {CART} ~ ~1.3 ~
''')
# 26.3 renamed the block key from Name to id, so both are written. Barrier has no model. Air would not work: the game sends it as "not set" and shows the chest again.
# No CustomName: a named cart shows its name over the villager when looked at.
fn("shop/cart_new", '''
summon chest_minecart ~ ~ ~ {Tags:["bw.ent","bw.cart","bw.cur"],NoGravity:1b,Invulnerable:1b,Silent:1b,DisplayState:{id:"minecraft:barrier",Name:"minecraft:barrier"}}
team join bwcart @e[type=chest_minecart,tag=bw.cur]
scoreboard players operation @e[type=chest_minecart,tag=bw.cur] bw.id = #own bw.v
scoreboard players set @e[type=chest_minecart,tag=bw.cur] bw.page 0
''')
fn("shop/cart_kind", '$scoreboard players set @s bw.page $(p)\nscoreboard players set @s bw.exp -1')
fn("shop/cart_tick", f'''
scoreboard players remove @s bw.life 1
execute if score @s bw.life matches ..0 run return run function bw:shop/cart_end
execute store result score #q bw.v if items entity @s container.* {ICON}
execute unless score #q bw.v = @s bw.exp run function bw:shop/cart_fill
''')
fn("shop/cart_back", "tag @a remove bw.view\nscoreboard players operation #own bw.v = @s bw.id\nexecute as @a[tag=bw.in] if score @s bw.id = #own bw.v run tag @s add bw.view\ntag @e[type=chest_minecart,tag=bw.cur] remove bw.cur\ntag @s add bw.cur\n"
   + "\n".join(f"execute if items entity @s container.{i} *[!custom_data~{{bws:1b}}] run function bw:shop/cart_give {{s:{i}}}" for i in range(27)))
fn("shop/cart_give", F["shop/back"].replace("from block ~ ~ ~ container", "from entity @s container").replace("item replace block ~ ~ ~ container", "item replace entity @s container").replace("@p[tag=bw.in,scores={bw.state=1}]", "@a[tag=bw.view,limit=1]"))
fn("shop/cart_fill", f'''
function bw:shop/cart_back
scoreboard players operation #pg bw.v = @s bw.page
execute as @a[tag=bw.view,limit=1] run function bw:shop/cdraw
execute store result score @s bw.exp if items entity @s container.* {ICON}
''')
# Empty it first, or removing the cart would drop the icons
fn("shop/cart_end", "function bw:shop/cart_back\ndata modify entity @s Items set value []\nkill @s")
for p in [p for p in F if p.startswith("shop/d")]:       # the same pages, written to the cart in place of the chest
    F["shop/c" + p[5:]] = F[p].replace("item replace block ~ ~ ~ container", f"item replace entity {CART} container").replace("function bw:shop/d", "function bw:shop/cd")

for p in [p for p in F if p.startswith("shop/d") or p == "shop/back"]: del F[p]      # only templates for the cart versions

# ---------------------------------------------------------------- resource pack: invisible minecarts
import zipfile, zlib
RP = os.path.join(OUT, "..", "BedWars_Java_ResourcePack"); 
def png(w, h):                                           # a fully transparent image
    ch = lambda t, d: struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d))
    return b"\x89PNG\r\n\x1a\n" + ch(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 6, 0, 0, 0)) + ch(b"IDAT", zlib.compress((b"\0" + b"\0" * w * 4) * h)) + ch(b"IEND", b"")
RPF = {"pack.mcmeta": json.dumps({"pack": {"description": "Bed Wars: hides the shop minecarts and names the shop menu", "min_format": [84, 0], "max_format": [200, 0]}}, indent=1).encode(),
       "assets/minecraft/textures/entity/minecart/minecart.png": png(64, 32),
       # menu title: naming the cart itself would show the name over the villager
       **{f"assets/minecraft/lang/{l}.json": json.dumps({"entity.minecraft.chest_minecart": "Shop"}).encode() for l in ("en_us", "en_gb", "en_ca", "en_au", "en_nz")}, "pack.png": open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "icon.png"), "rb").read()}
for n, d in RPF.items():
    f = os.path.join(RP, n); os.makedirs(os.path.dirname(f), exist_ok=True); open(f, "wb").write(d)
RPZ = os.path.join(RP, "BedWars_Java_ResourcePack.zip")
def same():
    try: z = zipfile.ZipFile(RPZ); return {n: z.read(n) for n in z.namelist()} == RPF
    except (OSError, zipfile.BadZipFile): return False
if not same():                                           # leave an unchanged zip alone, so resource-pack-sha1 on the server stays right
    with zipfile.ZipFile(RPZ, "w", zipfile.ZIP_DEFLATED) as z:
        for n, d in RPF.items(): z.writestr(n, d)

# ---------------------------------------------------------------- write
for p, t in F.items():
    f = os.path.join(OUT, "data/bw/function", p + ".mcfunction"); os.makedirs(os.path.dirname(f), exist_ok=True)
    open(f, "w", encoding="utf8", newline="\n").write(t)
open(os.path.join(OUT, "pack.mcmeta"), "w", newline="\n").write(json.dumps({"pack": {"description": "Bed Wars - void islands, generators, shops, teams and FFA", "min_format": [107, 0], "max_format": [200, 0]}}, indent=1))
shutil.copy(os.path.join(os.path.dirname(os.path.abspath(__file__)), "icon.png"), os.path.join(OUT, "pack.png"))
print(len(F), "functions,", len(USED), "map blocks")
