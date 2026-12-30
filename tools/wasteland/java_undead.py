"""Java zombies, hordes, base damage, barricades, traps and turrets. Called by build_java.py, which passes its helpers."""
import json, os, zipfile
import nuclear, power as P
import guns, gear
import undead as U
from java_skills import PERK
from cars import HITS, HUSH
from undead import MOBS, DEVICES, SPIT, ROCK, BLAST, SCREAM, SHIELD, AWAKE, HORDE, NIGHT, LIMIT, TOUGH, TRAP, TURRET

def build(B):
    w, fn, T, J, DP, RP, OV, pred, stack, comps = (B[k] for k in ("w", "fn", "T", "J", "DP", "RP", "OV", "pred", "stack", "comps"))
    V = "wl.v"; ALIVE = "gamemode=!creative,gamemode=!spectator,tag=!wl.safe"; SPECIAL = [k for k in MOBS if k != "walker"]
    box = "positioned ~-.99 ~-.99 ~-.99"; inside = "if entity @s[dx=0,dy=0,dz=0] positioned ~.99 ~.99 ~.99 if entity @s[dx=0,dy=0,dz=0]"
    def both(path, f): w(DP, f"data/wl/function/{path}.mcfunction", f("function")); w(DP, f"{OV}/data/wl/function/{path}.mcfunction", f("type"))   # 26.3 renamed a key

    fn("undead/load", "\n".join(f"scoreboard objectives add wl.{o} dummy" for o in ("hp", "max", "chase", "pw", "x", "y", "z", "dig", "age")) + f"""
    scoreboard objectives add wl.dewire minecraft.mined:minecraft.gray_carpet
    scoreboard players add #tick {V} 0
    scoreboard objectives add wl.turn dummy
    scoreboard players add #turns {V} 0
    function wl:rope/load
    execute unless score #horde {V} matches 1.. store result score #horde {V} run random value {HORDE['low']}..{HORDE['high']}
    """)
    fn("undead/tick", f"""
    function wl:beast/tick
    execute as @e[type=#wl:diggers,tag=!wl.z] at @s run function wl:mob/new
    execute as @e[type=minecraft:zombie,tag=wl.bomber,tag=!wl.boomed] at @s run function wl:mob/bomber
    execute as @e[type=minecraft:item_display,tag=wl.fusebox] run function wl:mob/fusebox
    execute as @e[type=minecraft:item_display,tag=wl.shot] at @s run function wl:mob/shot
    execute if entity @e[type=minecraft:item_display,tag=wl.rope,limit=1] run function wl:rope/all
    execute as @e[type=#wl:diggers,tag=wl.wet,tag=!wl.asleep,tag=!wl.tread] at @s run function wl:mob/water
    execute as @e[type=minecraft:item_display,tag=wl.bomb] at @s run function wl:bomb/tick
    execute as @e[type=minecraft:marker,tag=wl.put] at @s align xyz positioned ~.5 ~ ~.5 run function wl:dev/place
    scoreboard players add #tick {V} 1
    execute if score #tick {V} matches 20.. run scoreboard players set #tick {V} 0
    # every zombie thinks twice a second, a tenth of them each tick. All at once took 20 ms with a hundred of them
    scoreboard players operation #turn {V} = #tick {V}
    scoreboard players set #10 {V} 10
    scoreboard players operation #turn {V} %= #10 {V}
    execute as @e[type=#wl:diggers,tag=wl.z] if score @s wl.turn = #turn {V} at @s run function wl:mob/think
    execute if score #tick {V} matches 0 run function wl:undead/second
    execute if score #tick {V} matches 5 run function wl:undead/half
    execute if score #tick {V} matches 15 run function wl:undead/half
    execute if score #tick {V} matches 1 run function wl:undead/devices
    execute if score #tick {V} matches 3 run function wl:beast/half
    execute if score #tick {V} matches 13 run function wl:beast/half
    execute if score #tick {V} matches 6 run function wl:undead/devices
    execute if score #tick {V} matches 11 run function wl:undead/devices
    execute if score #tick {V} matches 16 run function wl:undead/devices
    execute if score #tick {V} matches 4 run function wl:power/gates
    execute if score #tick {V} matches 9 run function wl:power/sensors
    execute if score #tick {V} matches 19 run function wl:power/sensors
    execute if score #tick {V} matches 14 run function wl:power/gates
    """)
    fn("undead/half", f"""
    execute store result score #grief {V} run gamerule mob_griefing
    execute as @e[type=#wl:diggers,tag=wl.z] unless score @s wl.turn matches 0.. run function wl:mob/turn
    execute as @e[type=minecraft:marker,tag=wl.pool] at @s run function wl:mob/pool
    execute as @e[type=minecraft:marker,tag=wl.fire] at @s run function wl:bomb/burn
    execute as @e[type=minecraft:bat,tag=wl.lure] at @s unless entity @e[type=minecraft:item_display,tag=wl.bomb,distance=..3] run tp @s ~ -600 ~
    execute as @e[type=minecraft:bat,tag=wl.lure,y=-700,dy=200] run kill @s
    execute as @e[type=minecraft:item_display,tag=wl.crack] at @s run function wl:mob/crack_age
    """)
    fn("undead/devices", "execute as @e[type=minecraft:item_display,tag=wl.dev] at @s run function wl:dev/tick\nscoreboard players reset @a wl.dewire")

    # ------------------------------------------------------------ new zombies: weighted roll
    lo, rolls = 1, []
    for k, m in MOBS.items():
        if k != "walker": rolls.append(f"execute if score #r {V} matches {lo}..{lo + m['weight'] - 1} {'unless entity @s[tag=wl.horde] ' if k == 'sleeper' else ''}run function wl:mob/make/{k}")
        lo += m["weight"]
    fn("mob/turn", f"scoreboard players add #turns {V} 1\nexecute if score #turns {V} matches 10.. run scoreboard players set #turns {V} 0\nscoreboard players operation @s wl.turn = #turns {V}")
    fn("mob/new", f"""
    function wl:mob/turn
    tag @s add wl.z
    scoreboard players set @s wl.dig 1
    scoreboard players add @s wl.chase 0
    scoreboard players add @s wl.quiet 0
    scoreboard players set @s wl.pw 0
    execute unless entity @s[tag=wl.horde] run attribute @s minecraft:follow_range base set {NIGHT['sight'][0]}
    execute if score #sly {V} matches 1 unless entity @s[tag=wl.horde] run function wl:mob/notice
    execute if entity @s[type=!minecraft:zombie] run return 0
    execute if entity @s[tag=wl.nap] run return run function wl:mob/make/sleeper
    execute if entity @s[tag=wl.typed] run return 0
    execute if data entity @s {{NoAI:1b}} run return 0
    execute if data entity @s {{IsBaby:1b}} run return 0
    execute store result score #r {V} run random value 1..1000
    # more of the special kinds after dark
    execute if score #night {V} matches 1 store result score #r {V} run random value {NIGHT['kinds'] + 1}..1000
    """ + "\n".join(rolls))
    # ------------------------------------------------------------ after dark: faster, they see farther. Checked once a second
    say = lambda c, t: f"execute unless score #diff {V} matches 0 run tellraw @a[predicate=wl:overworld] {T(t, c)}"
    fn("night/clock", f"""
    execute store result score #time {V} run time query minecraft:day
    scoreboard players operation #time {V} %= #24000 {V}
    scoreboard players set #part {V} 0
    execute if score #time {V} matches {NIGHT['dusk']}..{NIGHT['start'] - 1} run scoreboard players set #part {V} 1
    execute if score #time {V} matches {NIGHT['start']}..{NIGHT['end'] - 1} run scoreboard players set #part {V} 2
    scoreboard players set #night {V} 0
    execute if score #part {V} matches 2 run scoreboard players set #night {V} 1
    execute unless score #part {V} = #said {V} run function wl:night/change
    scoreboard players set #sly {V} 0
    execute if entity @a[scores={{wl.stealth=1..}}] run scoreboard players set #sly {V} 1
    execute if entity @a[tag=wl.hush] run scoreboard players set #sly {V} 1
    execute if score #sly {V} matches 1 as @e[type=#wl:diggers,tag=wl.z,tag=!wl.horde,tag=!wl.asleep] at @s run function wl:mob/notice
    execute if score #sly {V} matches 0 as @e[type=#wl:diggers,tag=wl.z,scores={{wl.quiet=1..}}] at @s run function wl:mob/notice
    execute if score #night {V} matches 1 as @e[type=#wl:diggers,tag=wl.z,tag=!wl.night,tag=!wl.asleep] run function wl:night/on
    execute if score #night {V} matches 0 as @e[type=#wl:diggers,tag=wl.night] run function wl:night/off
    """)
    # nothing is said when the world starts
    fn("night/change", f"""
    execute store result score #diff {V} run difficulty
    execute if score #said {V} matches 0..2 if score #part {V} matches 1 run function wl:night/dusk
    execute if score #said {V} matches 0..2 if score #part {V} matches 2 run function wl:night/fall
    execute if score #said {V} matches 2 if score #part {V} matches 0 run function wl:night/over
    scoreboard players operation #said {V} = #part {V}
    """)
    # not after anybody: 1 in #unaware
    fn("mob/unaware", f"scoreboard players set #unaware {V} 0\nexecute unless entity @s[tag=wl.z] run return 0\nexecute if score @s wl.chase matches 1.. run return 0\nscoreboard players set #unaware {V} 1\nexecute on target run scoreboard players set #unaware {V} 0")
    # a quiet player close by makes it look less far, until it has noticed somebody
    fn("mob/notice", f"""
    scoreboard players set #q {V} 0
    execute unless score @s wl.chase matches 1.. store result score #q {V} run scoreboard players get @p[distance=..64,{ALIVE}] wl.stealth
    # hardly to be heard in an electric car
    execute unless score @s wl.chase matches 1.. if score #q {V} matches ..{HUSH * 10 // PERK['quiet'][1] - 1} as @p[distance=..64,{ALIVE}] if entity @s[tag=wl.hush] run scoreboard players set #q {V} {HUSH * 10 // PERK['quiet'][1]}
    execute if score #q {V} = @s wl.quiet run return 0
    scoreboard players operation @s wl.quiet = #q {V}
    attribute @s minecraft:follow_range modifier remove wl:quiet
    execute if score #q {V} matches 0 run return 0
    scoreboard players set #m {V} -{PERK['quiet'][1]}
    scoreboard players operation #m {V} *= #q {V}
    execute store result storage wl:mob q.v double .001 run scoreboard players get #m {V}
    function wl:mob/quiet with storage wl:mob q
    """)
    fn("mob/quiet", "$attribute @s minecraft:follow_range modifier add wl:quiet $(v) add_multiplied_total")
    fn("night/dusk", say("gold", "The sun is going down. Get inside."))
    fn("night/fall", say("dark_red", "Night. They are faster now, and they see farther.") + f"\nexecute unless score #diff {V} matches 0 as @a[predicate=wl:overworld] at @s run playsound wl:horde hostile @s ~ ~ ~ .4 .8")
    fn("night/over", say("yellow", "Morning. They slow down."))
    fn("night/on", f"tag @s add wl.night\nattribute @s minecraft:movement_speed modifier add wl:night {NIGHT['speed'] / 100} add_multiplied_base\nattribute @s minecraft:follow_range modifier add wl:night {NIGHT['sight'][1] - NIGHT['sight'][0]} add_value")
    fn("night/off", "tag @s remove wl.night\nattribute @s minecraft:movement_speed modifier remove wl:night\nattribute @s minecraft:follow_range modifier remove wl:night")
    # a skin is a set of armour with no protection that covers the whole body
    for k in SPECIAL:
        m = MOBS[k]; worn = lambda slot: {"id": "minecraft:music_disc_5", "count": 1, "components": {"minecraft:equippable": {"slot": slot, "asset_id": f"wl:{k}", "damage_on_hurt": False}, "!minecraft:jukebox_playable": {}}}
        nbt = J({"DeathLootTable": f"wl:entities/{k}", "equipment": {**{s: worn(s) for s in ("head", "chest", "legs")}, **({"mainhand": {"id": "minecraft:music_disc_5", "count": 1, "components": {"minecraft:item_model": "wl:riot_shield"}}} if k == "riot" else {})}, "drop_chances": {s: 0.0 for s in ("head", "chest", "legs", *(["mainhand"] if k == "riot" else []))}})[:-1] + f",Health:{m['hp']}f,CanPickUpLoot:0b,CanBreakDoors:0b" + "}"
        fn(f"mob/make/{k}", f"""
        tag @s add wl.typed
        tag @s add wl.{k}
        attribute @s minecraft:max_health base set {m['hp']}
        attribute @s minecraft:movement_speed base set {m['speed']}
        attribute @s minecraft:attack_damage base set {m['damage']}
        attribute @s minecraft:scale base set {m['scale']}
        scoreboard players set @s wl.dig {m['dig']}
        """ + ("attribute @s minecraft:knockback_resistance base set 1\nattribute @s minecraft:attack_knockback base set 1.5\nattribute @s minecraft:step_height base set 1.1\nplaysound wl:roar hostile @a ~ ~ ~ 3\ntag @s add wl.hard\n" if k == "tank" else "tag @s add wl.hard\n" if k == "riot" else "tag @s add wl.asleep\nattribute @s minecraft:follow_range base set 0\n" if k == "sleeper" else "") + f"data merge entity @s {nbt}" + ('\nexecute at @s run summon minecraft:item_display ~ ~ ~ {Tags:["wl.fusebox","wl.new"]}\nexecute at @s run ride @e[type=minecraft:item_display,tag=wl.new,distance=..1,limit=1] mount @s\nexecute at @s run tag @e[type=minecraft:item_display,tag=wl.new,distance=..4] remove wl.new' if k == "bomber" else ""))
        fn(f"spawn/{k}", f'summon minecraft:zombie ~ ~ ~ {{Tags:["wl.fresh","wl.typed","wl.z"]}}\nexecute as @e[type=minecraft:zombie,tag=wl.fresh,distance=..2] run function wl:mob/new_typed\nexecute as @e[type=minecraft:zombie,tag=wl.fresh,distance=..2] at @s run function wl:mob/make/{k}\ntag @e[tag=wl.fresh,distance=..2] remove wl.fresh')
    fn("spawn/walker", 'summon minecraft:zombie ~ ~ ~ {Tags:["wl.typed"]}')
    fn("mob/new_typed", f"scoreboard players set @s wl.chase 0\nscoreboard players set @s wl.pw 0\nattribute @s minecraft:follow_range base set {NIGHT['sight'][0]}\nscoreboard players set @s wl.quiet 0\nexecute if score #sly {V} matches 1 at @s run function wl:mob/notice")

    # ------------------------------------------------------------ twice a second: chase, dig, special moves
    # ---- sleepwalkers see and hear nothing. A light or a blow wakes them
    fn("mob/doze", f"""
    execute store result score #h {V} run data get entity @s Health
    execute if score #h {V} matches ..{MOBS['sleeper']['hp'] - 1} run function wl:mob/wake
    """)
    fn("mob/wake", f"""
    execute unless entity @s[tag=wl.asleep] run return 0
    tag @s remove wl.asleep
    attribute @s minecraft:follow_range base set {NIGHT['sight'][0]}
    attribute @s minecraft:movement_speed base set {AWAKE['speed']}
    playsound minecraft:entity.zombie_villager.ambient hostile @a ~ ~ ~ 1.5 .6
    particle minecraft:angry_villager ~ ~1.9 ~ .2 .1 .2 0 3
    execute unless entity @p[distance=..{AWAKE['near'] * 2},{ALIVE}] run return 0
    tag @p[distance=..{AWAKE['near'] * 2},{ALIVE}] add wl.hunted
    function wl:horde/hunt
    tag @a[tag=wl.hunted] remove wl.hunted
    """)
    # ---- riot zombies: bullets from the front hit the shield, unless something stuns them. #from = which way the bullet flies, 1 in #blocked
    fn("mob/shield_shot", f"execute store result score #from {V} run data get entity @a[tag=wl.shooter,limit=1] Rotation[0]\nfunction wl:mob/shield\nexecute if score #blocked {V} matches 1 run function wl:mob/clang")
    fn("mob/clang", "playsound wl:blocked hostile @a ~ ~ ~ 1 1\nparticle minecraft:crit ~ ~ ~ .1 .1 .1 .2 4")
    fn("mob/shield", f"""
    scoreboard players set #blocked {V} 0
    execute if data entity @s active_effects[{{id:"minecraft:slowness",amplifier:{SHIELD['stun']}b}}] run return 0
    execute store result score #yaw {V} run data get entity @s Rotation[0]
    scoreboard players operation #yaw {V} -= #from {V}
    scoreboard players add #yaw {V} 900
    scoreboard players set #w {V} 360
    scoreboard players operation #yaw {V} %= #w {V}
    # 0 = shot in the face, 180 = in the back
    execute if score #yaw {V} matches ..{SHIELD['front']} run scoreboard players set #blocked {V} 1
    execute if score #yaw {V} matches {360 - SHIELD['front']}.. run scoreboard players set #blocked {V} 1
    """)
    # the same for a gun without a player: runs as the zombie, from the gun, looking at the zombie
    fn("mob/shield_gun", f"""
    summon minecraft:marker ~ ~ ~ {{Tags:["wl.eye"]}}
    tp @e[type=minecraft:marker,tag=wl.eye,limit=1] ~ ~ ~ ~ ~
    execute store result score #from {V} run data get entity @e[type=minecraft:marker,tag=wl.eye,limit=1] Rotation[0]
    kill @e[type=minecraft:marker,tag=wl.eye]
    function wl:mob/shield
    """)
    fn("mob/shock", f"""
    execute unless entity @s[tag=wl.tank] unless entity @s[tag=wl.boss] run effect give @s minecraft:slowness {guns.SPECIAL['shock']['stun'] // 20} {SHIELD['stun']} true
    execute if entity @s[tag=wl.hard,tag=!wl.riot] run effect give @s minecraft:slowness {guns.SPECIAL['shock']['stun'] // 20} 1 true
    execute at @s run particle minecraft:electric_spark ~ ~1 ~ .3 .5 .3 .1 8
    execute at @s run playsound wl:zap hostile @a ~ ~ ~ .7 1
    """)
    fn("mob/think", f"""
    execute if predicate wl:wet run tag @s add wl.wet
    execute if entity @s[tag=wl.asleep] run return run function wl:mob/doze
    # it runs to a pipe bomb that beeps
    execute if entity @s[tag=wl.lured] at @s if entity @e[type=minecraft:bat,tag=wl.lure,distance=..40] run return 0
    execute if entity @s[tag=wl.lured] run attribute @s minecraft:follow_range base set 64
    execute if entity @s[tag=wl.lured,tag=!wl.horde] unless score @s wl.chase matches 1.. run attribute @s minecraft:follow_range base set {NIGHT['sight'][0]}
    execute if entity @s[tag=wl.lured] run tag @s remove wl.lured
    scoreboard players set #seen {V} 0
    execute on target if entity @s[type=minecraft:player,{ALIVE}] run function wl:mob/prey
    # seeing its player keeps it going. That is checked every 5 seconds, so hiding long enough works
    execute if score #seen {V} matches 1 if score @s wl.chase matches ..{U.CHASE - 10} run function wl:mob/look
    execute if score #seen {V} matches 1 unless score @s wl.chase matches 1.. run return run function wl:mob/calm
    execute if score #seen {V} matches 0 unless score @s wl.chase matches 1.. run return run function wl:mob/calm
    execute if score #seen {V} matches 0 run return run function wl:mob/remember
    scoreboard players remove @s wl.chase 1
    scoreboard players remove @s[scores={{wl.pw=1..}}] wl.pw 1
    """ + "\n".join(f"execute if entity @s[tag=wl.{k}] run function wl:{'boss/think' if k == 'boss' else 'mob/' + k}" for k in ("spitter", "tank", "screamer", "roper", "boss")) + f"""
    # asking an entity for anything makes the game write all of it down, so only once
    data modify storage wl:mob p set from entity @s Pos
    execute store result score #x {V} run data get storage wl:mob p[0] 10
    execute store result score #y {V} run data get storage wl:mob p[1] 10
    execute store result score #z {V} run data get storage wl:mob p[2] 10
    scoreboard players operation @s wl.x -= #x {V}
    scoreboard players operation @s wl.y -= #y {V}
    scoreboard players operation @s wl.z -= #z {V}
    execute if score #grief {V} matches 1 if entity @s[tag=!wl.tread] if score @s wl.x matches -3..3 if score @s wl.y matches -3..3 if score @s wl.z matches -3..3 run function wl:mob/dig
    scoreboard players operation @s wl.x = #x {V}
    scoreboard players operation @s wl.y = #y {V}
    scoreboard players operation @s wl.z = #z {V}
    tag @a[tag=wl.prey] remove wl.prey
    """)
    fn("mob/prey", f"tag @s add wl.prey\nscoreboard players set #seen {V} 1")
    fn("mob/look", f"""
    scoreboard players set #sight {V} 0
    scoreboard players set #left {V} 120
    execute anchored eyes positioned ^ ^ ^ facing entity @a[tag=wl.prey,limit=1] eyes run function wl:mob/sight
    execute if score #sight {V} matches 1 run scoreboard players set @s wl.chase {U.CHASE}
    """)
    # the chase is over: it sees no further than any other again
    fn("mob/calm", f"tag @a[tag=wl.prey] remove wl.prey\nexecute if entity @s[tag=wl.far] run attribute @s minecraft:follow_range base set {NIGHT['sight'][0]}\ntag @s remove wl.far")
    fn("mob/remember", f"""
    # it lost sight of its player but still knows where they went
    scoreboard players remove @s wl.chase 1
    execute unless entity @a[distance=..60,{ALIVE}] run return run scoreboard players set @s wl.chase 0
    damage @s 0.01 wl:nudge by @p[{ALIVE}]
    """)

    # ------------------------------------------------------------ breaking blocks. Only runs for a zombie that is stuck on its way to a player
    fn("mob/dig", f"""
    scoreboard players operation #pow {V} = @s wl.dig
    scoreboard players set #dug {V} 0
    execute store result score #dy {V} run data get entity @a[tag=wl.prey,limit=1] Pos[1] 10
    scoreboard players operation #dy {V} -= #y {V}
    execute facing entity @a[tag=wl.prey,limit=1] feet rotated ~ 0 positioned ~ ~.1 ~ run function wl:mob/dig_way
    """)
    fn("mob/dig_way", f"""
    # up: clear headroom and leave a step. Down: dig out the floor when right above. Otherwise straight on, then a little to each side
    execute if score #dy {V} matches 15.. run function wl:mob/dig_up
    execute if score #dug {V} matches 0 if score #dy {V} matches ..-15 at @s if entity @a[tag=wl.prey,distance=..12] run function wl:mob/dig_down
    execute if score #dug {V} matches 0 run function wl:mob/dig_front
    execute if score #dug {V} matches 0 rotated ~50 ~ run function wl:mob/dig_front
    execute if score #dug {V} matches 0 rotated ~-50 ~ run function wl:mob/dig_front
    """)
    fn("mob/dig_up", "execute positioned ~ ~2 ~ run function wl:mob/try\nexecute positioned ^ ^2 ^.9 run function wl:mob/try\nexecute positioned ^ ^1 ^.9 run function wl:mob/try")
    fn("mob/dig_down", f"""
    scoreboard players set #near {V} 0
    execute at @a[tag=wl.prey,limit=1] positioned ~-1.6 ~ ~-1.6 if entity @s[dx=2.2,dy=12,dz=2.2] run scoreboard players set #near {V} 1
    execute if score #near {V} matches 1 at @s positioned ~ ~-.5 ~ run function wl:mob/try
    """)
    fn("mob/dig_front", "execute if entity @s[tag=wl.tank] positioned ^ ^3 ^1.1 run function wl:mob/try\nexecute if entity @s[tag=wl.tank] positioned ^ ^2 ^1.1 run function wl:mob/try\nexecute positioned ^ ^1 ^.9 run function wl:mob/try\nexecute positioned ^ ^ ^.9 run function wl:mob/try")
    fn("mob/try", f"""
    execute if score #dug {V} matches 1 run return 0
    execute if block ~ ~ ~ #wl:walk_through run return 0
    execute if block ~ ~1 ~ minecraft:gray_carpet align xyz positioned ~.5 ~1.5 ~.5 if entity @e[type=minecraft:item_display,tag=wl.d_wire,distance=..0.4] run return 0
    execute if block ~ ~ ~ #wl:unbreakable align xyz positioned ~.5 ~.5 ~.5 unless entity @e[type=minecraft:item_display,tag=wl.d_fence,distance=..0.4] unless entity @e[type=minecraft:item_display,tag=wl.d_gate,distance=..0.4] run return 0
    execute if entity @s[tag=wl.bomber,tag=!wl.boomed] run return run function wl:mob/bomber_stuck
    scoreboard players set #dug {V} 1
    execute align xyz positioned ~.5 ~.5 ~.5 run function wl:mob/hit_block
    """)
    fn("mob/hit_block", f"""
    playsound minecraft:entity.zombie.attack_wooden_door hostile @a ~ ~ ~ .5 .8
    execute if entity @e[type=minecraft:item_display,tag=wl.dev,distance=..0.4] as @e[type=minecraft:item_display,tag=wl.dev,distance=..0.4,limit=1] at @s run return run function wl:dev/hurt
    execute unless entity @e[type=minecraft:item_display,tag=wl.crack,distance=..0.4] run function wl:mob/crack_new
    execute as @e[type=minecraft:item_display,tag=wl.crack,distance=..0.4,limit=1] run function wl:mob/crack_hit
    """)
    fn("mob/crack_new", 'summon minecraft:item_display ~ ~ ~ {Tags:["wl.crack","wl.new"],item:{id:"minecraft:music_disc_5",count:1,components:{"minecraft:item_model":"wl:crack_0"}},item_display:"none"}\nexecute as @e[type=minecraft:item_display,tag=wl.new,distance=..0.4] run function wl:mob/crack_max\ntag @e[type=minecraft:item_display,tag=wl.new,distance=..0.4] remove wl.new')
    fn("mob/crack_max", f"scoreboard players set @s wl.hp 0\nscoreboard players set @s wl.max {TOUGH['stone']}\n" + "\n".join(f"execute if block ~ ~ ~ #wl:{k} run scoreboard players set @s wl.max {TOUGH[k]}" for k in ("hard", "wood", "soft")))
    fn("mob/crack_hit", f"""
    scoreboard players set @s wl.age 20
    scoreboard players operation @s wl.hp += #pow {V}
    execute if score @s wl.hp >= @s wl.max run setblock ~ ~ ~ minecraft:air destroy
    execute if score @s wl.hp >= @s wl.max run return run kill @s
    scoreboard players operation #s {V} = @s wl.hp
    scoreboard players set #10 {V} 10
    scoreboard players operation #s {V} *= #10 {V}
    scoreboard players operation #s {V} /= @s wl.max
    execute store result storage wl:mob c.n int 1 run scoreboard players get #s {V}
    function wl:mob/crack_look with storage wl:mob c
    """)
    fn("mob/crack_look", '$data modify entity @s item.components."minecraft:item_model" set value "wl:crack_$(n)"')
    fn("mob/crack_age", "scoreboard players remove @s wl.age 1\nexecute if score @s wl.age matches ..0 run kill @s\nexecute if block ~ ~ ~ #wl:walk_through run kill @s")

    # ------------------------------------------------------------ spitter and tank: things that fly in a straight line
    see = lambda d: f"scoreboard players set #sight {V} 0\nscoreboard players set #left {V} {d['high'] * 2}\nexecute anchored eyes positioned ^ ^ ^ facing entity @a[tag=wl.prey,limit=1] eyes run function wl:mob/sight\nexecute if score #sight {V} matches 0 run return 0\n"
    fn("mob/sight", f"""
    execute unless block ~ ~ ~ #wl:bullet_pass run return 0
    execute if entity @a[tag=wl.prey,distance=..2] run return run scoreboard players set #sight {V} 1
    scoreboard players remove #left {V} 1
    execute if score #left {V} matches 1.. positioned ^ ^ ^.5 run function wl:mob/sight
    """)
    for k, d, item, scale, aim, snd in (("spitter", SPIT, "minecraft:slime_ball", .8, "feet", "minecraft:entity.llama.spit hostile @a ~ ~ ~ 1.5 .6"), ("tank", ROCK, "minecraft:cobblestone", 1.1, "eyes", "minecraft:entity.iron_golem.attack hostile @a ~ ~ ~ 1.5 .6")):
        fn(f"mob/{k}", f"""
        execute if score @s wl.pw matches 1.. run return 0
        execute unless entity @a[tag=wl.prey,distance={d['low']}..{d['high']}] run return 0
        {see(d)}scoreboard players set @s wl.pw {d['wait']}
        playsound {snd}
        execute anchored eyes positioned ^ ^ ^ run summon minecraft:item_display ~ ~ ~ {{Tags:["wl.shot","wl.shot_{k}","wl.new"],item:{{id:"{item}",count:1}},teleport_duration:1,transformation:{{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[{scale}f,{scale}f,{scale}f]}}}}
        execute as @e[type=minecraft:item_display,tag=wl.new,distance=..4] at @s run rotate @s facing entity @a[tag=wl.prey,limit=1] {aim}
        scoreboard players set @e[type=minecraft:item_display,tag=wl.new,distance=..4] wl.age 40
        tag @e[type=minecraft:item_display,tag=wl.new,distance=..4] remove wl.new
        """)
    fn("mob/shot", f"""
    scoreboard players remove @s wl.age 1
    execute if score @s wl.age matches ..0 run return run kill @s
    execute if entity @s[tag=wl.shot_spitter] run particle minecraft:item_slime ~ ~ ~ .1 .1 .1 0 2
    execute unless block ^ ^ ^.45 #wl:bullet_pass positioned ^ ^ ^.45 run return run function wl:mob/shot_land
    execute unless block ^ ^ ^.9 #wl:bullet_pass positioned ^ ^ ^.9 run return run function wl:mob/shot_land
    execute positioned ~ ~-.9 ~ if entity @a[distance=..1.3,{ALIVE}] positioned ~ ~.9 ~ run return run function wl:mob/shot_land
    tp @s ^ ^ ^.9
    """)
    fn("mob/shot_land", f"""
    execute if entity @s[tag=wl.shot_tank] run return run function wl:mob/rock_land
    playsound minecraft:block.slime_block.break hostile @a ~ ~ ~ 1 .7
    execute positioned ^ ^ ^-.6 run summon minecraft:marker ~ ~ ~ {{Tags:["wl.pool","wl.new"]}}
    scoreboard players set @e[type=minecraft:marker,tag=wl.new,distance=..2] wl.age 12
    tag @e[type=minecraft:marker,tag=wl.new,distance=..2] remove wl.new
    kill @s
    """)
    fn("mob/pool", f"""
    scoreboard players remove @s wl.age 1
    execute if score @s wl.age matches ..0 run return run kill @s
    execute if block ~ ~-1 ~ #wl:walk_through run tp @s ~ ~-1 ~
    execute align y run particle minecraft:item_slime ~ ~.1 ~ 1 .05 1 0 30
    playsound minecraft:block.lava.extinguish hostile @a ~ ~ ~ .15 1.6
    execute positioned ~ ~-1 ~ as @a[distance=..2.6,{ALIVE}] run damage @s {SPIT['damage']} wl:acid
    """)
    fn("mob/rock_land", f"""
    playsound minecraft:entity.generic.explode hostile @a ~ ~ ~ .6 1.5
    particle minecraft:block{{block_state:"minecraft:cobblestone"}} ~ ~ ~ .4 .4 .4 .1 40
    execute positioned ~ ~-.9 ~ as @a[distance=..2,{ALIVE}] run damage @s {ROCK['damage']} wl:rock
    scoreboard players set #pow {V} {ROCK['dig']}
    scoreboard players set #dug {V} 0
    execute if score #grief {V} matches 1 run function wl:mob/try
    kill @s
    """)

    # ------------------------------------------------------------ bomber: hisses next to you, then blows a hole. Shot from afar it only hurts what is near
    fn("mob/bomber", f"""
    execute if score @s wl.age matches 1.. run return run function wl:mob/fuse
    execute if score @s wl.chase matches 1.. if entity @a[distance=..2.2,{ALIVE}] run function wl:mob/light
    """)
    fn("mob/light", "scoreboard players set @s wl.age 18\nplaysound minecraft:entity.creeper.primed hostile @a ~ ~ ~ 1.5 .7")
    fn("mob/bomber_stuck", "execute unless score @s wl.age matches 1.. run function wl:mob/light")
    fn("mob/fuse", f"""
    scoreboard players remove @s wl.age 1
    particle minecraft:smoke ~ ~1.4 ~ .3 .3 .3 .02 4
    execute if score @s wl.age matches 1.. run return 0
    tag @s add wl.boomed
    execute store result score #grief {V} run gamerule mob_griefing
    execute if score #grief {V} matches 1 run function wl:mob/wreck
    function wl:mob/blast
    kill @s
    """)
    # dying mobs can't be found by commands, but whatever rides them can still ask how they are
    fn("mob/fusebox", f"""
    scoreboard players set #ride {V} 0
    execute on vehicle run scoreboard players set #ride {V} 1
    execute if score #ride {V} matches 0 run return run kill @s
    execute on vehicle if entity @s[tag=!wl.boomed] unless data entity @s {{DeathTime:0s}} at @s run function wl:mob/pop
    """)
    fn("mob/pop", "tag @s add wl.boomed\nfunction wl:mob/blast")
    fn("mob/blast", f"""
    particle minecraft:explosion_emitter ~ ~1 ~
    playsound minecraft:entity.generic.explode hostile @a ~ ~ ~ 3 .9
    tag @s add wl.self
    execute as @a[distance=..2.8,{ALIVE}] run damage @s {BLAST['near']} wl:blast
    execute as @a[distance=2.8..4.5,{ALIVE}] run damage @s {BLAST['far']} wl:blast
    execute as @e[type=#wl:hostile,tag=!wl.pet,tag=!wl.self,distance=..4] run damage @s {BLAST['mobs']} wl:blast
    tag @s remove wl.self
    execute as @e[type=minecraft:pig,tag=wl.car,distance=..4] run scoreboard players remove @s wl.hp {HITS['blast']}
    """)
    fn("mob/wreck", f"scoreboard players set #pow {V} {BLAST['dig']}\n" + "\n".join(f"scoreboard players set #dug {V} 0\nexecute positioned ~{x} ~{y + .1} ~{z} run function wl:mob/try" for y in (-1, 0, 1, 2) for x in (-1, 0, 1) for z in (-1, 0, 1)))

    # ------------------------------------------------------------ screamer: shoot it before it finishes
    fn("mob/screamer", f"""
    execute if entity @s[tag=wl.screaming] run return run function wl:mob/screaming
    execute if score @s wl.pw matches 1.. run return 0
    execute unless entity @a[tag=wl.prey,distance=..{SCREAM['range']}] run return 0
    tag @s add wl.screaming
    scoreboard players set @s wl.pw {SCREAM['windup']}
    playsound wl:scream hostile @a ~ ~ ~ 3
    effect give @s minecraft:slowness 3 6 true
    """)
    fn("mob/screaming", f"""
    particle minecraft:sonic_boom ~ ~1.7 ~
    execute if score @s wl.pw matches 1.. run return 0
    tag @s remove wl.screaming
    scoreboard players set @s wl.pw {SCREAM['wait']}
    execute as @e[type=#wl:diggers,tag=wl.z,tag=!wl.asleep,distance=..48] run scoreboard players set @s wl.chase {U.CHASE}
    scoreboard players set #n {V} {SCREAM['calls']}
    execute as @a[tag=wl.prey,limit=1] at @s run function wl:horde/call
    """)

    # ------------------------------------------------------------ hordes
    fn("undead/second", f"""
    function wl:night/clock
    execute as @a[scores={{wl.near=1..}}] at @s run function wl:horde/wait
    execute store result score #diff {V} run difficulty
    execute if score #diff {V} matches 0 run return run function wl:beast/peace
    execute unless entity @a[{ALIVE},predicate=wl:overworld] run return 0
    function wl:beast/second
    # a few wander about by day too. They don't know where anybody is
    scoreboard players add #stroll {V} 1
    execute if score #stroll {V} matches {U.DAY['every']}.. if score #night {V} matches 0 as @a[{ALIVE},predicate=wl:overworld] at @s run function wl:horde/day
    execute if score #stroll {V} matches {U.DAY['every']}.. run scoreboard players set #stroll {V} 0
    scoreboard players remove #horde {V} 1
    execute if score #horde {V} matches 1.. run return 0
    execute store result score #horde {V} run random value {HORDE['low']}..{HORDE['high']}
    # one horde for every {HORDE['share']} players, each for people who are not close to each other
    execute store result score #packs {V} if entity @a[{ALIVE},predicate=wl:overworld]
    scoreboard players add #packs {V} {HORDE['share'] - 1}
    scoreboard players set #share {V} {HORDE['share']}
    scoreboard players operation #packs {V} /= #share {V}
    function wl:horde/next
    tag @a remove wl.horded
    """)
    fn("horde/next", f"""
    scoreboard players remove #packs {V} 1
    execute as @r[{ALIVE},predicate=wl:overworld,tag=!wl.horded] at @s run function wl:horde/pick
    execute if score #packs {V} matches 1.. if entity @a[{ALIVE},predicate=wl:overworld,tag=!wl.horded] run function wl:horde/next
    """)
    fn("horde/pick", f"tag @a[distance=..{HORDE['near']}] add wl.horded\nfunction wl:horde/bring")
    for root, key in (("", "condition"), (OV + "/", "type")): w(DP, f"{root}data/wl/predicate/overworld.json", {key: "minecraft:location_check", "predicate": {"dimension": "minecraft:overworld"}})
    fn("horde/start", f"""
    # run as a player: a pack gathers {HORDE['distance']} blocks away and comes for them
    execute store result score #n {V} run random value {HORDE['size'][0]}..{HORDE['size'][1]}
    # alone or with friends: everybody close by brings a few more. And bigger after dark
    execute store result score #m {V} if entity @a[distance=..{HORDE['near']},{ALIVE}]
    scoreboard players remove #m {V} 1
    scoreboard players set #w {V} {HORDE['friend']}
    scoreboard players operation #m {V} *= #w {V}
    execute if score #m {V} matches 1.. run scoreboard players operation #n {V} += #m {V}
    execute if score #night {V} matches 1 run scoreboard players set #w {V} {100 + NIGHT['horde']}
    execute if score #night {V} matches 1 run scoreboard players operation #n {V} *= #w {V}
    execute if score #night {V} matches 1 run scoreboard players operation #n {V} /= #100 {V}
    playsound wl:horde hostile @a[distance=..80] ~ ~ ~ 1
    tellraw @a[distance=..80] {T("You hear a horde coming.", "dark_red")}
    scoreboard players set #far {V} {HORDE['distance']}
    function wl:horde/gather
    function wl:beast/horde
    """)
    fn("horde/day", f"""
    execute store result score #n {V} run gamerule spawn_mobs
    execute if score #n {V} matches 0 run return 0
    execute store result score #near {V} if entity @e[type=#wl:diggers,distance=..{U.DAY['near']}]
    execute if score #near {V} matches {U.DAY['most']}.. run return 0
    execute store result score #n {V} run random value {U.DAY['size'][0]}..{U.DAY['size'][1]}
    scoreboard players set #far {V} {U.DAY['distance']}
    scoreboard players set #calm {V} 1
    function wl:horde/gather
    scoreboard players set #calm {V} 0
    """)
    fn("horde/call", f"scoreboard players set #far {V} 16\nfunction wl:horde/gather")
    fn("horde/gather", f"""
    # no more than {LIMIT['near']} zombies around one player and {LIMIT['all']} in the world, or a server would crawl
    scoreboard players set #room {V} {LIMIT['near']}
    execute store result score #near {V} if entity @e[type=#wl:diggers,distance=..64]
    scoreboard players operation #room {V} -= #near {V}
    scoreboard players operation #n {V} < #room {V}
    scoreboard players set #room {V} {LIMIT['all']}
    execute store result score #near {V} if entity @e[type=#wl:diggers]
    scoreboard players operation #room {V} -= #near {V}
    scoreboard players operation #n {V} < #room {V}
    execute if score #n {V} matches ..0 run return 0
    tag @s add wl.hunted
    execute store result storage wl:mob h.yaw int 1 run random value 0..359
    execute store result storage wl:mob h.far int 1 run scoreboard players get #far {V}
    function wl:horde/spot with storage wl:mob h
    tag @s remove wl.hunted
    """)
    fn("horde/spot", f"""
    $execute rotated $(yaw) 0 positioned ^ ^ ^$(far) run function wl:horde/fill
    execute as @e[type=minecraft:zombie,tag=wl.fresh] at @s run function wl:horde/come
    """)
    fn("horde/fill", f"""
    execute if score #n {V} matches ..0 run return run function wl:horde/spread
    scoreboard players remove #n {V} 1
    summon minecraft:zombie ~ ~ ~ {{Tags:["wl.fresh","wl.horde"],IsBaby:0b}}
    function wl:horde/fill
    """)
    fn("horde/spread", f"""
    execute store success score #ok {V} run spreadplayers ~ ~ 1 7 false @e[type=minecraft:zombie,tag=wl.fresh]
    execute if score #ok {V} matches 0 run tp @e[type=minecraft:zombie,tag=wl.fresh] ~ -600 ~
    execute if score #ok {V} matches 0 run kill @e[type=minecraft:zombie,tag=wl.fresh]
    """)
    fn("horde/come", f"execute if score #calm {V} matches 1 run tag @s remove wl.horde\nexecute if score #calm {V} matches 1 run return run tag @s remove wl.fresh\nfunction wl:horde/hunt\nscoreboard players set @s wl.chase {U.CHASE * 2}")
    fn("horde/hunt", f"""
    tag @s remove wl.fresh
    tag @s add wl.far
    attribute @s minecraft:follow_range base set 64
    scoreboard players set @s wl.chase {U.CHASE * 3}
    damage @s 0.01 wl:nudge by @a[tag=wl.hunted,limit=1]
    """)

    # ------------------------------------------------------------ barricades, traps and turrets: a real block under a model
    fall = lambda k: f"summon minecraft:item ~ ~ ~ {{PickupDelay:5,Item:{J(stack('steel', 3) if k in nuclear.FIXED else stack(k))}}}"      # nobody takes a gas pump home
    fn("dev/place", "kill @s\nscoreboard players set #put " + V + " 0\n" + "\n".join(f"execute if entity @s[tag=wl.k_{k}] run function wl:dev/put_{k}" for k in DEVICES))
    for k, d in DEVICES.items():
        ground = f"execute if block ~ ~-1 ~ #minecraft:replaceable run return run {fall(k)}\n" if d["floor"] else ""
        model = f'summon minecraft:item_display ~ ~.5 ~ {{Tags:["wl.dev","wl.d_{k}","wl.new"],item:{{id:"minecraft:music_disc_5",count:1,components:{{"minecraft:item_model":"wl:{k}"}}}},item_display:"none",transformation:{{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,{".004" if d["floor"] else "0"}f,0f],scale:[1.004f,1.004f,1.004f]}}}}'
        if k == "turret": model = model.replace("wl:turret", "wl:empty")          # light can't reach inside a barrel, so its casing is a model of its own, hung from above
        fn(f"dev/put_{k}", f"execute unless block ~ ~ ~ #minecraft:replaceable run return run {fall(k)}\nexecute if block ~ ~ ~ minecraft:light positioned ~ ~.5 ~ if entity @e[type=minecraft:item_display,tag=wl.dev,distance=..0.4] run return run {fall(k)}\n{ground}setblock ~ ~ ~ minecraft:{d['java']}" + ('{CustomName:"Auto Turret: NO POWER, needs 20 W"}' if k == "turret" else "") + f"\n{model}\nscoreboard players set @e[type=minecraft:item_display,tag=wl.new,distance=..1] wl.hp {d['hp']}\nscoreboard players set @e[type=minecraft:item_display,tag=wl.new,distance=..1] wl.pw 0\n" + (f"execute as @e[type=minecraft:item_display,tag=wl.new,distance=..1] at @s run function wl:power/new_{k}\n" if "power" in d else "") + "tag @e[type=minecraft:item_display,tag=wl.new,distance=..1] remove wl.new\n"
            + ('title @p[distance=..8] actionbar ' + T("It needs power: run a cable to it. Then open it and put Pistol Ammo in", "yellow") + '\nsummon minecraft:item_display ~ ~1.5 ~ {Rotation:[0f,30f],Tags:["wl.head"],teleport_duration:3,item:{id:"minecraft:music_disc_5",count:1,components:{"minecraft:item_model":"wl:turret_head"}},item_display:"none"}\nsummon minecraft:item_display ~ ~1.05 ~ {Tags:["wl.head","wl.shell"],item:{id:"minecraft:music_disc_5",count:1,components:{"minecraft:item_model":"wl:turret"}},item_display:"none",transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,-.55f,0f],scale:[1.004f,1.004f,1.004f]}}\n' if k == "turret" else "") + "playsound minecraft:block.anvil.place block @a ~ ~ ~ .4 1.6")
    fn("dev/tick", "\n".join(f"execute if entity @s[tag=wl.d_{k}] unless block ~ ~ ~ minecraft:{d['java']} {'unless block ~ ~ ~ minecraft:light ' if k == 'gate' else ''}run return run function wl:dev/mined_{k}" for k, d in DEVICES.items()) + "\nscoreboard players remove @s[scores={wl.pw=1..}] wl.pw 1\nexecute if score @s wl.pw matches 1.. run return 0\n" + "\n".join(f"execute if entity @s[tag=wl.d_{k}] run function wl:dev/{k}" for k in ("spikes", "wire", "mine", "turret", "treadmill", "fence", "spotlight")))
    clean = lambda k, d: f'kill @e[type=minecraft:item,distance=..2,limit=1,sort=nearest,nbt={{Item:{{id:"minecraft:{d["java"]}"}}}}]\n' + ("execute positioned ~ ~.8 ~ run kill @e[type=minecraft:item_display,tag=wl.head,distance=..0.4]\n" if k == "turret" else "")
    for k, d in DEVICES.items():
        bye = "function wl:power/gone\n" if "power" in d or k == "turret" else ""
        # barbed wire only goes when a player takes it, or the floor under it. Fire and explosions don't get rid of it
        keep = f"""scoreboard players set #keep {V} 1
        execute if block ~ ~-1 ~ #minecraft:replaceable run scoreboard players set #keep {V} 0
        execute unless block ~ ~ ~ #minecraft:air unless block ~ ~ ~ minecraft:fire run scoreboard players set #keep {V} 0
        execute if entity @a[distance=..8,scores={{wl.dewire=1..}}] run scoreboard players set #keep {V} 0
        execute if entity @a[distance=..8,gamemode=creative] run scoreboard players set #keep {V} 0
        execute if score #keep {V} matches 1 run return run function wl:dev/keep_wire
        """ if k == "wire" else ""
        fn(f"dev/mined_{k}", keep + clean(k, d) + bye + fall(k) + "\nkill @s")
        if keep: fn("dev/keep_wire", clean(k, d) + f"setblock ~ ~ ~ minecraft:{d['java']}")
        fn(f"dev/gone_{k}", "setblock ~ ~ ~ minecraft:air destroy\n" + clean(k, d) + bye + "playsound minecraft:entity.zombie.break_wooden_door hostile @a ~ ~ ~ 1 .8\nkill @s")
        if not d["floor"]:
            me = "@e[type=minecraft:item_display,tag=wl.shell,distance=..1.1,limit=1,sort=nearest]" if k == "turret" else "@s"
            tagged = "wl.open" if k == "gate" else "wl.on"; both_looks = lambda on: "\n".join(f'execute if entity @s[tag={"" if on else "!"}{tagged}] if score #s {V} matches {i} run data modify entity @s item.components."minecraft:item_model" set value "wl:{k}{"_on" if on else ""}{f"_{i}" if i else ""}"' for i in range(4))
            if "power" in d: fn(f"dev/look_{k}", f"scoreboard players set #s {V} 0\n" + "\n".join(f"execute if score @s wl.hp matches ..{d['hp'] * f // 100} run scoreboard players set #s {V} {i}" for i, f in ((1, 75), (2, 50), (3, 25))) + "\n" + both_looks(True) + "\n" + both_looks(False)); continue
            fn(f"dev/look_{k}", f"scoreboard players set #s {V} 0\n" + "\n".join(f"execute if score @s wl.hp matches ..{d['hp'] * f // 100} run scoreboard players set #s {V} {i}" for i, f in ((1, 75), (2, 50), (3, 25))) + f'\ndata modify entity {me} item.components."minecraft:item_model" set value "wl:{k}"\n' + "\n".join(f'execute if score #s {V} matches {i} run data modify entity {me} item.components."minecraft:item_model" set value "wl:{k}_{i}"' for i in (1, 2, 3)))
    fn("dev/hurt", "\n".join(f"execute if entity @s[tag=wl.d_{k}] run return 0" for k in nuclear.SOLID) + f"\nscoreboard players operation @s wl.hp -= #pow {V}\nfunction wl:dev/check")
    fn("dev/check", "\n".join(f"execute if entity @s[tag=wl.d_{k}] if score @s wl.hp matches ..0 run return run function wl:dev/gone_{k}" for k in DEVICES) + "\n" + "\n".join(f"execute if entity @s[tag=wl.d_{k}] run function wl:dev/look_{k}" for k, d in DEVICES.items() if not d["floor"]))
    on = "positioned ~-.5 ~-.5 ~-.5"
    for k, wait in (("spikes", 2), ("wire", 4)):
        fn(f"dev/{k}", f"""
        execute {on} unless entity @e[type=#wl:hostile,tag=!wl.pet,dx=0,dy=0,dz=0] run return 0
        scoreboard players set @s wl.pw {wait}
        """ + (f"execute {on} run effect give @e[type=#wl:hostile,tag=!wl.pet,dx=0,dy=0,dz=0] minecraft:slowness 2 3 true\n" if k == "wire" else "") + f"""execute {on} as @e[type=#wl:hostile,tag=!wl.pet,dx=0,dy=0,dz=0] run damage @s {TRAP[k]} wl:trap
        """ + ("" if k == "wire" else f"scoreboard players remove @s wl.hp 1\nexecute if score @s wl.hp matches ..0 run function wl:dev/gone_{k}"))
    fn("dev/mine", f"""
    execute {on} unless entity @e[type=#wl:hostile,tag=!wl.pet,dx=0,dy=0,dz=0] run return 0
    particle minecraft:explosion_emitter ~ ~.5 ~
    playsound minecraft:entity.generic.explode block @a ~ ~ ~ 3 1.1
    execute as @e[type=#wl:hostile,tag=!wl.pet,distance=..3.5] run damage @s {TRAP['mine']} wl:blast
    execute as @a[distance=..2.5,{ALIVE}] run damage @s {BLAST['far']} wl:blast
    function wl:dev/gone_mine
    """)
    # turret: takes one Pistol Ammo out of its barrel per shot, and does nothing without power
    ammo = pred("ammo_pistol")
    fn("dev/turret", f"""
    execute unless entity @s[tag=wl.on] run return 0
    execute unless items block ~ ~ ~ container.* {ammo} run return 0
    scoreboard players set #shot {V} 0
    execute positioned ~ ~.85 ~ as @e[type=#wl:hostile,tag=!wl.pet,tag=!wl.tread,distance=..{TURRET['range']},sort=nearest,limit=6] facing entity @s eyes run function wl:dev/aim_turret
    execute if score #shot {V} matches 0 run return 0
    scoreboard players set @s wl.pw 1
    function wl:dev/take_round
    execute as @e[type=minecraft:item_display,tag=wl.head,tag=!wl.shell,distance=..1.1,limit=1,sort=nearest] at @s run rotate @s facing entity @e[tag=wl.tgt,limit=1] eyes
    execute positioned ~ ~.85 ~ facing entity @e[tag=wl.tgt,limit=1] eyes run particle minecraft:smoke ^ ^ ^1 .03 .03 .03 .01 3
    playsound wl:turret block @a ~ ~ ~ 2
    execute as @e[tag=wl.tgt,limit=1] at @s run particle minecraft:damage_indicator ~ ~1.2 ~ .1 .1 .1 .1 2
    damage @e[tag=wl.tgt,limit=1] {TURRET['damage']} wl:bullet
    tag @e[tag=wl.tgt] remove wl.tgt
    """)
    fn("dev/aim_turret", f"""
    execute if score #shot {V} matches 1 run return 0
    execute unless data entity @s {{DeathTime:0s}} run return 0
    scoreboard players set #blocked {V} 0
    execute if entity @s[tag=wl.riot] run function wl:mob/shield_gun
    execute if score #blocked {V} matches 1 run return 0
    scoreboard players set #left {V} {TURRET['range'] * 2 + 2}
    function wl:dev/los
    """)
    fn("dev/los", f"""
    execute unless block ~ ~ ~ #wl:bullet_pass run return 0
    execute {box} {inside} run return run function wl:dev/found
    scoreboard players remove #left {V} 1
    execute if score #left {V} matches 1.. positioned ^ ^ ^.5 run function wl:dev/los
    """)
    fn("dev/found", f"scoreboard players set #shot {V} 1\ntag @s add wl.tgt")
    both("dev/take_round", lambda key: "\n".join(f'execute if items block ~ ~ ~ container.{i} {ammo} run return run item modify block ~ ~ ~ container.{i} {{"{key}":"minecraft:set_count","count":-1,"add":true}}' for i in range(27)) + "\n")

    # repair kit: hold right-click while looking at a damaged one
    w(DP, "data/wl/advancement/repair.json", {"criteria": {"use": {"trigger": "minecraft:consume_item", "conditions": {"item": {"predicates": {"minecraft:custom_data": {"wl": "repair_kit"}}}}}}, "rewards": {"function": "wl:dev/repair"}})
    fn("dev/repair", f"""
    advancement revoke @s only wl:repair
    scoreboard players set #left {V} 50
    scoreboard players set #fixed {V} 0
    execute at @s anchored eyes positioned ^ ^ ^ run function wl:dev/repair_ray
    execute if score #fixed {V} matches 1 run function wl:skill/repair
    execute if score #fixed {V} matches 1 run return run title @s actionbar {T("Repaired", "green")}
    give @s {B['arg']('repair_kit')}
    title @s actionbar {T("Aim at a damaged barricade, machine or car", "yellow")}
    """)
    solid = [k for k, d in DEVICES.items() if not d["floor"]]
    fn("dev/repair_ray", f"""
    execute unless block ~ ~ ~ #wl:walk_through align xyz positioned ~.5 ~.5 ~.5 run return run execute as @e[type=minecraft:item_display,tag=wl.dev,distance=..0.4,limit=1] at @s run function wl:dev/fix
    scoreboard players remove #left {V} 1
    execute if score #left {V} matches 1.. positioned ^ ^ ^.1 run function wl:dev/repair_ray
    """)
    fn("dev/fix", "\n".join(f"execute if entity @s[tag=wl.d_{k}] if score @s wl.hp matches ..{DEVICES[k]['hp'] - 1} run scoreboard players set #fixed {V} 1\nexecute if entity @s[tag=wl.d_{k}] run scoreboard players set @s wl.hp {DEVICES[k]['hp']}" for k in solid) + f"\nfunction wl:dev/check\nexecute if score #fixed {V} matches 1 run playsound minecraft:block.anvil.use block @a ~ ~ ~ .6 1.3")
    fn("kit_defense", "# testing: barricades, traps and turrets\n" + "\n".join(f"give @s {B['arg'](k)} {n}" for k, n in dict(barricade_wood=32, barricade_steel=32, spikes=16, wire=16, mine=16, turret=4, repair_kit=8, ammo_pistol=64, bandage=8, medkit=4).items()))

    # ------------------------------------------------------------ loot, damage and lists
    for k in SPECIAL:
        for root in ("", OV + "/"): w(DP, f"{root}data/wl/loot_table/entities/{k}.json", {"type": "minecraft:entity", "pools": [B["pool"](*x, bool(root)) for x in MOBS[k]["loot"]]})
    for t in ("nudge", "acid", "rock", "blast", "trap"): w(DP, f"data/wl/damage_type/{t}.json", {"message_id": f"wl.{t}", "scaling": "never", "exhaustion": 0.1})
    tag = lambda reg, name, vals: w(DP, f"data/wl/tags/{reg}/{name}.json", {"values": vals})
    for t, more in (("bypasses_cooldown", ["nudge", "blast", "stab"]), ("no_knockback", ["nudge", "acid", "trap", "stab"])):
        p = os.path.join(DP, f"data/minecraft/tags/damage_type/{t}.json"); d = json.load(open(p)); d["values"] += ["wl:" + x for x in more]; w(DP, f"data/minecraft/tags/damage_type/{t}.json", d)
    m = lambda s: ["minecraft:" + x for x in s.split()]
    tag("entity_type", "diggers", m("zombie husk zombie_villager drowned"))
    tag("entity_type", "hostile", m("zombie husk zombie_villager drowned skeleton stray bogged wither_skeleton creeper spider cave_spider witch pillager vindicator evoker ravager vex phantom wolf slime magma_cube silverfish endermite blaze guardian breeze"))
    tag("block", "walk_through", ["#minecraft:replaceable", "#minecraft:flowers", "#minecraft:saplings", "#minecraft:crops", "#minecraft:climbable", "#minecraft:all_signs", "#minecraft:rails", "#minecraft:buttons", "#minecraft:pressure_plates", "#minecraft:wool_carpets", "#minecraft:banners", "#minecraft:flower_pots"]
        + m("torch wall_torch redstone_torch redstone_wall_torch soul_torch soul_wall_torch redstone_wire tripwire tripwire_hook cobweb lever sugar_cane brown_mushroom red_mushroom lily_pad"))
    tag("block", "unbreakable", m("obsidian bedrock barrier command_block chain_command_block repeating_command_block structure_block jigsaw end_portal_frame end_portal nether_portal end_gateway light moving_piston reinforced_deepslate"))
    tag("block", "soft", ["#minecraft:leaves", "#minecraft:wool", "#minecraft:beds", "#minecraft:impermeable", "#minecraft:ice", "#minecraft:candles", "#minecraft:snow"] + m("glass_pane iron_bars hay_block scaffolding sponge wet_sponge bamboo cactus melon pumpkin carved_pumpkin jack_o_lantern slime_block honey_block glowstone sea_lantern") + [f"minecraft:{c}_stained_glass_pane" for c in "white orange magenta light_blue yellow lime pink gray light_gray cyan purple blue brown green red black".split()])
    tag("block", "wood", ["#minecraft:mineable/axe", "#minecraft:mineable/shovel"])
    tag("block", "hard", ["#minecraft:needs_iron_tool", "#minecraft:needs_diamond_tool", "#minecraft:anvil", "#minecraft:deepslate_ore_replaceables"] + m("iron_block iron_door iron_trapdoor deepslate_bricks deepslate_tiles polished_deepslate cobbled_deepslate copper_block"))
    # zombies walk around in daylight here
    for ver, root in (("26.2", ""), ("26.4.1", OV + "/")):
        with zipfile.ZipFile(os.path.join(B["VERSIONS"], ver, ver + ".jar")) as z: v = json.loads(z.read("data/minecraft/tags/entity_type/burn_in_daylight.json"))["values"]
        w(DP, f"{root}data/minecraft/tags/entity_type/burn_in_daylight.json", {"replace": True, "values": [x for x in v if x not in m("zombie zombie_villager drowned")]})

    # ------------------------------------------------------------ resource pack
    for k in SPECIAL:
        for layer in ("humanoid", "humanoid_leggings"): w(RP, f"assets/wl/textures/entity/equipment/{layer}/{k}.png", U.skin(k))
        w(RP, f"assets/wl/equipment/{k}.json", {"layers": {l: [{"texture": f"wl:{k}"}] for l in ("humanoid", "humanoid_leggings")}})
    for k, im in U.textures().items(): w(RP, f"assets/wl/textures/block/{k}.png", im)
    for i in range(10): w(RP, f"assets/wl/textures/block/crack_{i}.png", U.crack(i))
    def model(boxes, stage=0, shift=(0, 0, 0)):
        tex = list(dict.fromkeys(b[2] for b in boxes)); els = []
        for a, b, t in boxes:
            s = [b[i] - a[i] for i in range(3)]; uv = lambda x, y: [0, 0, min(16, max(1, x)), min(16, max(1, y))]
            els.append({"from": [round(a[i] + shift[i], 3) for i in range(3)], "to": [round(b[i] + shift[i], 3) for i in range(3)], "faces": {f: {"texture": "#" + t, "uv": uv(*q)} for f, q in dict(north=(s[0], s[1]), south=(s[0], s[1]), east=(s[2], s[1]), west=(s[2], s[1]), up=(s[0], s[2]), down=(s[0], s[2])).items()}})
        if stage: els.append({"from": [-.05] * 3, "to": [16.05] * 3, "faces": {f: {"texture": "#crack", "uv": [0, 0, 16, 16]} for f in ("north", "south", "east", "west", "up", "down")}})
        return {"parent": "minecraft:block/block", "textures": {"particle": f"wl:block/{tex[0]}", **{t: f"wl:block/{t}" for t in tex}, **({"crack": f"wl:block/crack_{(0, 3, 5, 8)[stage]}"} if stage else {})}, "elements": els}
    def put(n, mod): w(RP, f"assets/wl/models/block/{n}.json", mod); w(RP, f"assets/wl/items/{n}.json", {"model": {"type": "minecraft:model", "model": f"wl:block/{n}"}})
    B["MODEL"], B["PUT"] = model, put
    for k, d in DEVICES.items():
        put(k, model(U.SHAPES[k]))
        if not d["floor"]:
            for i in (1, 2, 3): put(f"{k}_{i}", model(U.SHAPES[k], i))
    w(RP, "assets/wl/items/empty.json", {"model": {"type": "minecraft:empty"}})
    put("turret_head", model(U.TURRET_HEAD))
    # held in an outstretched arm it stands upright in front of the whole zombie
    shield = model(U.RIOT_SHIELD); shield["display"] = {f"thirdperson_{h}hand": {"rotation": [0, 0, 0], "translation": [-6, 0, 3], "scale": [1, 1, 1]} for h in ("right", "left")}; shield["gui_light"] = "front"; put("riot_shield", shield)
    put("turret_item", {**model([((3, 0, 3), (13, 6, 13), "crate")] + [((a[0], a[1] + 6, a[2]), (b[0], b[1] + 6, b[2]), t) for a, b, t in U.TURRET_HEAD])})
    for i in range(10): put(f"crack_{i}", {"parent": "minecraft:block/block", "textures": {"particle": f"wl:block/crack_{i}", "c": f"wl:block/crack_{i}"}, "elements": [{"from": [-.06] * 3, "to": [16.06] * 3, "faces": {f: {"texture": "#c", "uv": [0, 0, 16, 16]} for f in ("north", "south", "east", "west", "up", "down")}}]})
    pass
    guns.write_sounds(os.path.join(RP, "assets/wl/sounds"), U.sounds())
    label = dict(scream="Screamer screams", roar="Tank roars", horde="Horde howls", turret="Turret fires", alarm="Alarm rings")
    p = os.path.join(RP, "assets/wl/sounds.json"); s = json.load(open(p)); s.update({k: {"subtitle": f"subtitles.wl.{k}", "sounds": [f"wl:{k}"]} for k in label}); w(RP, "assets/wl/sounds.json", s)
    p = os.path.join(RP, "assets/wl/lang/en_us.json"); s = json.load(open(p)); s.update({f"subtitles.wl.{k}": v for k, v in label.items()})
    for t, v in dict(nudge="died", acid="was melted by acid", rock="was hit by a rock", blast="was blown up", trap="died in a trap").items(): s[f"death.attack.wl.{t}"] = f"%1$s {v}"; s[f"death.attack.wl.{t}.player"] = f"%1$s {v} fighting %2$s"
    w(RP, "assets/wl/lang/en_us.json", s)
    import java_rope; java_rope.build(B)
