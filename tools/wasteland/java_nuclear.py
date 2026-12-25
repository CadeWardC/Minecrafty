"""Java side of nuclear.py: radiation, the reactor, the city's power station, the radio and its locked bunkers. Called by build_java.py, which passes its helpers."""
import json, os
import nuclear as X, skills
from data import name

def build(B):
    w, fn, T, J, DP, RP, OV, arg, pred, stack = (B[k] for k in ("w", "fn", "T", "J", "DP", "RP", "OV", "arg", "pred", "stack")); V = "wl.v"; lines = lambda f, l: "\n".join(f(x) for x in l)
    M = "@e[type=minecraft:item_display,tag=wl.m"; WHO = "@a[tag=wl.who,limit=1]"; ALIVE = "gamemode=!creative,gamemode=!spectator,tag=!wl.safe"
    say = lambda t, c, who="@a[tag=wl.who]": f"title {who} actionbar {T(t, c)}"; sound = lambda s, vol, pitch: f"playsound minecraft:{s} block @a ~ ~ ~ {vol} {pitch}"
    num = lambda n, c="white": f'{{score:{{name:"{n}",objective:"{V}"}},color:"{c}"}}'; R = X.RAD
    fn("nuke/load", f"""
    scoreboard objectives add wl.dose dummy
    scoreboard objectives add wl.pin trigger
    scoreboard players add #bk {V} 0
    scoreboard players add #bk_t {V} 0
    """)
    fn("nuke/tick", f"""
    scoreboard players add #nk {V} 1
    execute if score #nk {V} matches 20.. run scoreboard players set #nk {V} 0
    execute if score #nk {V} matches 11 run function wl:nuke/second
    execute as @a[scores={{wl.pin=1..}}] at @s run function wl:bunker/typed
    """)
    fn("nuke/second", f"""
    scoreboard players add #rad {V} 1
    execute if score #rad {V} matches {R['every']}.. run scoreboard players set #rad {V} 0
    execute as @e[type=minecraft:marker,tag=wl.leak] at @s run function wl:rad/leak
    execute as @a[{ALIVE}] at @s run function wl:rad/player
    execute if score #bk {V} matches 1 as @a[predicate=wl:overworld] at @s run function wl:bunker/near with storage wl:pw b
    """)

    # ------------------------------------------------------------ radiation: a marker stands in the middle of it. wl.dose = seconds in there, it goes down again outside
    suit = " ".join(f"if items entity @s armor.{s} {pred(k)}" for s, k in zip(("head", "chest", "legs", "feet"), X.SUIT))
    fn("rad/leak", f"""
    scoreboard players remove @s wl.age 1
    execute if score @s wl.age matches ..0 run return run kill @s
    particle minecraft:dust{{color:[0.45,1.0,0.2],scale:2.0}} ~ ~1 ~ {X.RAD['leak'] / 3} 1.5 {X.RAD['leak'] / 3} 0 40
    """)
    fn("rad/player", f"""
    scoreboard players add @s wl.dose 0
    scoreboard players set #in {V} 0
    execute if entity @e[type=minecraft:marker,tag=wl.rad,tag=!wl.leak,distance=..{R['site']}] run scoreboard players set #in {V} 1
    execute if entity @e[type=minecraft:marker,tag=wl.leak,distance=..{R['leak']}] run scoreboard players set #in {V} 1
    execute if score #in {V} matches 1 run playsound minecraft:block.note_block.hat player @s ~ ~ ~ .5 1.8
    execute if score #in {V} matches 0 if items entity @s container.* {pred('uranium')} run scoreboard players set #in {V} 2
    execute if score #in {V} matches 0 if items entity @s weapon.offhand {pred('uranium')} run scoreboard players set #in {V} 2
    execute if score #in {V} matches 0 unless score @s wl.dose matches 1.. run return 0
    execute if score #in {V} matches 1.. {suit} run return run function wl:rad/suited
    execute if score #in {V} matches 0 run return run scoreboard players remove @s wl.dose 1
    execute if score @s wl.dose matches ..{R['most'] - 1} run scoreboard players add @s wl.dose 1
    playsound minecraft:block.note_block.hat player @s ~ ~ ~ .6 2
    execute if score #in {V} matches 1 run {say("Radiation! Get out, or wear a full Hazard Suit", "green", "@s")}
    execute if score #in {V} matches 2 run {say("The uranium burns you. Put it away, or wear a full Hazard Suit", "green", "@s")}
    execute if score #rad {V} matches 1.. run return 0
    execute if score @s wl.dose matches {R['bad'] + 1}.. run return run damage @s {R['hurt'][1]} wl:radiation
    execute if score @s wl.dose matches {R['grace'] + 1}.. run damage @s {R['hurt'][0]} wl:radiation
    """)
    fn("rad/suited", f"execute if score @s wl.dose matches 1.. run scoreboard players remove @s wl.dose 1\nexecute if score #in {V} matches 1 run {say('Radiation. Your suit keeps it out', 'gray', '@s')}")
    w(DP, "data/wl/damage_type/radiation.json", {"message_id": "wl.radiation", "scaling": "never", "exhaustion": 0.1})
    for t in ("bypasses_armor", "no_knockback"):
        p = os.path.join(DP, f"data/minecraft/tags/damage_type/{t}.json"); old = json.load(open(p))["values"] if os.path.exists(p) else []; w(DP, f"data/minecraft/tags/damage_type/{t}.json", {"values": [*old, "wl:radiation"]})

    # ------------------------------------------------------------ the reactor. wl.tank = seconds of fuel, like in a generator
    rod, full = X.REACTOR["rod"], X.REACTOR["rod"] * X.REACTOR["most"]
    fn("reactor/tap", f"""
    scoreboard players set #fed {V} 0
    execute if items entity {WHO} weapon.mainhand {pred('uranium_rod')} run return run function wl:reactor/feed
    execute if entity @s[tag=!wl.on] unless score @s wl.tank matches 1.. run return 0
    function wl:power/toggle
    """)
    fn("reactor/feed", f"""
    execute if score @s wl.tank matches {full - rod + 1}.. run scoreboard players set #fed {V} 1
    execute if score @s wl.tank matches {full - rod + 1}.. run return run {say(f"It holds {X.REACTOR['most']} Fuel Rods, no more", "yellow")}
    scoreboard players add @s wl.tank {rod}
    clear @a[tag=wl.who,gamemode=!creative] {pred('uranium_rod')} 1
    {sound("block.copper.place", 1, .6)}
    """)
    fn("reactor/run", f"""
    scoreboard players remove @s wl.tank 1
    execute if score @s wl.tank matches ..0 run function wl:power/off
    execute if score @s wl.tank matches ..0 run return run {sound("block.fire.extinguish", ".6", ".6")}
    particle minecraft:dust{{color:[0.45,1.0,0.2],scale:1.0}} ~ ~1.3 ~ .3 .2 .3 0 3
    execute if score #beat {V} matches 0..1 run {sound("block.beacon.ambient", ".7", ".6")}
    """)
    # broken while it runs: the place is dangerous for a while. Switched off, its whole rods drop
    fn("reactor/gone", f"""
    execute if entity @s[tag=wl.on] run return run function wl:reactor/burst
    execute if score @s wl.tank matches {rod}.. run function wl:reactor/rods
    """)
    fn("reactor/rods", f"summon minecraft:item ~ ~ ~ {{PickupDelay:5,Item:{J(stack('uranium_rod'))}}}\nscoreboard players remove @s wl.tank {rod}\nexecute if score @s wl.tank matches {rod}.. run function wl:reactor/rods")
    fn("reactor/burst", f"""
    summon minecraft:marker ~ ~ ~ {{Tags:["wl.rad","wl.leak","wl.new"]}}
    scoreboard players set @e[type=minecraft:marker,tag=wl.new,distance=..1] wl.age {R['lasts']}
    tag @e[type=minecraft:marker,tag=wl.new,distance=..1] remove wl.new
    {sound("block.fire.extinguish", 3, ".5")}
    tellraw @a[distance=..64] {T(f"A reactor broke! It leaks radiation for {R['lasts'] // 60} minutes.", "green")}
    """)

    # ------------------------------------------------------------ vaults and bunkers: the door is made of a block that is nowhere else
    fn("bunker/open_door", f"fill ~-4 ~-2 ~-4 ~4 ~4 ~4 minecraft:air replace minecraft:reinforced_deepslate\n{sound('block.iron_door.open', 2, '.5')}\n{sound('block.piston.contract', 2, '.6')}")
    fn("bunker/vault", f"scoreboard players set @s wl.mode 1\nfunction wl:bunker/open_door\n{say('The vault is open', 'gold', '@a[distance=..12]')}")
    # the code comes from the radio. One that was put down without it makes up its own
    fn("bunker/keypad", f"execute store result score @s wl.mode run random value 1000..9999\nexecute if score #bk {V} matches 2 run scoreboard players operation @s wl.mode = #bk_code {V}")
    fn("bunker/ask", f"""
    execute if entity @s[tag=wl.on] run return run {say("It is open", "gray")}
    scoreboard players enable @a[tag=wl.who] wl.pin
    {sound("block.lever.click", ".6", "1.6")}
    execute as {WHO} run dialog show @s {{type:"minecraft:multi_action",title:{T("Keypad", "gold", bold=True)},body:[{{type:"minecraft:plain_message",contents:{T("Four numbers. A radio may tell you the code", "gray")},width:300}}],inputs:[{{type:"minecraft:text",key:"pin",label:{T("Code")},max_length:4,width:100}}],pause:false,after_action:"close",columns:1,exit_action:{{label:{T("Close")}}},actions:[{{label:{T("Open")},width:150,action:{{type:"minecraft:dynamic/run_command",template:"trigger wl.pin set $(pin)"}}}}]}}
    """)
    fn("bunker/typed", f"""
    scoreboard players operation #pin {V} = @s wl.pin
    scoreboard players set @s wl.pin 0
    tag @s add wl.who
    execute as {M},tag=wl.d_keypad,tag=!wl.on,distance=..7,sort=nearest,limit=1] at @s run function wl:bunker/try
    tag @s remove wl.who
    """)
    fn("bunker/try", f"""
    execute unless score #pin {V} = @s wl.mode run {say("Wrong code. Something heard that", "red")}
    execute unless score #pin {V} = @s wl.mode run {sound("block.note_block.bass", 2, ".5")}
    execute unless score #pin {V} = @s wl.mode run return run function wl:power/noise
    execute if score #bk {V} matches 2 if score @s wl.mode = #bk_code {V} run scoreboard players set #bk {V} 3
    function wl:power/on
    function wl:bunker/open_door
    {say("The bunker is open", "gold")}
    scoreboard players set #xp {V} {skills.XP['loot'] * 4}
    execute as {WHO} at @s run function wl:skill/gain_scavenging
    """)

    # ------------------------------------------------------------ the radio. #bk: 0 nothing, 1 told, 2 built, 3 open
    Q = X.RADIO
    fn("bunker/radio", f"""
    execute if entity @s[tag=!wl.on] run return run {say("The radio needs power. Run a cable to it", "yellow")}
    execute store result score #now {V} run time query gametime
    scoreboard players operation #age {V} = #now {V}
    scoreboard players operation #age {V} -= #bk_t {V}
    scoreboard players set #new {V} 0
    execute if score #bk {V} matches 0 run scoreboard players set #new {V} 1
    execute if score #bk {V} matches 3 if score #age {V} matches {Q['wait']}.. run scoreboard players set #new {V} 1
    execute if score #bk {V} matches 1..2 if score #age {V} matches {Q['old']}.. run scoreboard players set #new {V} 1
    execute if score #new {V} matches 1 unless predicate wl:overworld run return run {say("Only static down here", "gray")}
    execute if score #new {V} matches 1 run function wl:bunker/pick
    execute if score #bk {V} matches 1..2 run return run function wl:bunker/tell
    scoreboard players set #min {V} {Q['wait'] + 1199}
    scoreboard players operation #min {V} -= #age {V}
    scoreboard players set #k {V} 1200
    scoreboard players operation #min {V} /= #k {V}
    playsound minecraft:block.lava.extinguish block @a ~ ~ ~ .3 1.8
    title @a[tag=wl.who] actionbar ["",{T("Only static. Try again in ", "gray")},{num("#min")},{T(" min", "gray")}]
    """)
    fn("bunker/pick", f"""
    scoreboard players operation #bk_t {V} = #now {V}
    scoreboard players set #bk {V} 1
    execute store result score #bk_code {V} run random value 1000..9999
    execute store result score #bk_x {V} run data get entity @s Pos[0]
    execute store result score #bk_z {V} run data get entity @s Pos[2]
    # far enough in one direction, anything in the other
    execute store result score #a {V} run random value {Q['near']}..{Q['far']}
    execute store result score #b {V} run random value -{Q['far']}..{Q['far']}
    execute store result score #r {V} run random value 0..3
    scoreboard players set #-1 {V} -1
    execute if score #r {V} matches 1 run scoreboard players operation #a {V} *= #-1 {V}
    execute if score #r {V} matches 3 run scoreboard players operation #a {V} *= #-1 {V}
    execute if score #r {V} matches 0..1 run scoreboard players operation #bk_x {V} += #a {V}
    execute if score #r {V} matches 0..1 run scoreboard players operation #bk_z {V} += #b {V}
    execute if score #r {V} matches 2..3 run scoreboard players operation #bk_x {V} += #b {V}
    execute if score #r {V} matches 2..3 run scoreboard players operation #bk_z {V} += #a {V}
    function wl:bunker/keep
    """)
    fn("bunker/keep", f"execute store result storage wl:pw b.x int 1 run scoreboard players get #bk_x {V}\nexecute store result storage wl:pw b.z int 1 run scoreboard players get #bk_z {V}")
    fn("bunker/tell", f"""
    playsound minecraft:block.note_block.bit block @a ~ ~ ~ 1 1.6
    tellraw @a[distance=..24] ["",{T("[Radio] ", "gold")},{T("...locked bunker at x ", "gray")},{num("#bk_x", "yellow")},{T(", z ", "gray")},{num("#bk_z", "yellow")},{T(". Look for a mast with a red flag. The code is ", "gray")},{num("#bk_code", "green")}]
    """)
    # somebody is close: now it has to be there. Never on top of what people built
    fn("bunker/near", f"$execute positioned $(x) ~ $(z) if entity @s[distance=..{X.BUNKER['seen']}] positioned over motion_blocking_no_leaves run function wl:bunker/build")
    fn("bunker/build", f"""
    execute unless score #bk {V} matches 1 run return 0
    execute if entity @e[type=minecraft:item_display,tag=wl.dev,distance=..24] run return run function wl:bunker/move
    execute if entity @e[type=minecraft:marker,tag=wl.haven,distance=..60] run return run function wl:bunker/move
    scoreboard players set #bk {V} 2
    execute positioned ~-{X.BUNKER['half']} ~-{X.BUNKER['ground'] + 1} ~-{X.BUNKER['half']} run place template wl:locked_bunker ~ ~ ~
    tellraw @a[distance=..64] {T("There it is: the mast of the locked bunker.", "gold")}
    """)
    fn("bunker/move", f"scoreboard players add #bk_x {V} 60\nfunction wl:bunker/keep\nfunction wl:bunker/tell")

    # ------------------------------------------------------------ the city's power station
    need = X.GRID["needs"]
    fn("grid/fix", f"""
    {lines(lambda k: f"execute store result score #{k} {V} run clear {WHO} {pred(k)} 0", need)}
    scoreboard players set #ok {V} 0
    execute {" ".join(f"if score #{k} {V} matches {n}.." for k, n in need.items())} run scoreboard players set #ok {V} 1
    execute if entity @a[tag=wl.who,gamemode=creative] run scoreboard players set #ok {V} 1
    execute if score #ok {V} matches 0 run return run {say("Broken. Bring " + ", ".join(f"{n} {name(k)}" for k, n in need.items()), "yellow")}
    {lines(lambda q: f"clear @a[tag=wl.who,gamemode=!creative] {pred(q[0])} {q[1]}", need.items())}
    function wl:power/on
    {sound("block.beacon.activate", 3, ".7")}
    tellraw @a[distance=..{X.GRID['range']}] {T("The power is back on in this city! Street lights and gas pumps work again.", "gold")}
    scoreboard players set #xp {V} {skills.XP['repair'] * 5}
    execute as {WHO} at @s run function wl:skill/gain_building
    function wl:power/solve_now
    """)
    bulb = "minecraft:waxed_weathered_copper_bulb"
    fn("grid/lights", f"scoreboard players operation #odd {V} = #beat {V}\nscoreboard players operation #odd {V} %= #2 {V}\nexecute if score #odd {V} matches 0 as @a[distance=..{X.GRID['view']}] at @s run fill ~-15 ~-10 ~-15 ~16 ~21 ~16 {bulb}[lit=true] replace {bulb}[lit=false]")

    # ------------------------------------------------------------ ore. Two blocks that nothing in this world uses get a new look, a new name and new drops
    tex = X.textures(); lang = {}
    for root, new in (("", False), (OV + "/", True)):
        for k, d in X.ORE.items():
            f = "type" if new else "function"; m = "modifier" if new else "functions"; s = stack(d["drop"]); lo, hi = d["many"]
            mods = [{f: "minecraft:set_components", "components": s["components"]}, {f: "minecraft:set_count", "count": {"type": "minecraft:uniform", "min": lo, "max": hi}}]
            w(DP, f"{root}data/minecraft/loot_table/blocks/{d['java']}.json", {"type": "minecraft:block", "pools": [{"rolls": 1, "entries": [{"type": "minecraft:item", "name": s["id"], m: mods}]}]})
    for k, d in X.ORE.items(): w(RP, f"assets/minecraft/textures/block/{d['java']}.png", tex[k]); lang[f"block.minecraft.{d['java']}"] = d["name"]
    w(RP, "assets/minecraft/lang/en_us.json", lang)
    p = os.path.join(RP, "assets/wl/lang/en_us.json"); s = json.load(open(p)); s.update({"death.attack.wl.radiation": "%1$s died of radiation", "death.attack.wl.radiation.player": "%1$s died of radiation"}); w(RP, "assets/wl/lang/en_us.json", s)
