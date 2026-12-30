"""Java side of the belts in power.py: conveyors carry whatever stands on them, elevators whatever stands in them. Every tick, as each belt."""
import power as P
def build(B):
    w, fn, T, J, DP, RP = (B[k] for k in ("w", "fn", "T", "J", "DP", "RP")); pred = B["pred"]
    V = "wl.v"; free = "#wl:walk_through"; b = P.BELT; WHO = "@a[tag=wl.who,limit=1]"; SLAB = "minecraft:petrified_oak_slab"
    ME = "@e[type=minecraft:item_display,tag=wl.d_{},distance=..0.1,limit=1]"; mid = "execute align xyz positioned ~.5 ~.5 ~.5"
    bar = lambda text, col: f"title @a[tag=wl.who] actionbar {T(text, col)}"
    lines = lambda f, l: "\n".join(f(x) for x in l)
    w(DP, "data/wl/tags/entity_type/no_belt.json", {"values": ["minecraft:" + x for x in "marker interaction item_display block_display text_display armor_stand area_effect_cloud lightning_bolt fishing_bobber painting item_frame glow_item_frame leash_knot experience_orb ender_dragon arrow spectral_arrow trident".split()]})
    # the slab under a conveyor is only there to stand on
    w(RP, "assets/wl/models/block/nothing.json", {"textures": {"particle": "wl:block/belt"}, "elements": []})
    w(RP, "assets/minecraft/blockstates/petrified_oak_slab.json", {"variants": {f"type={t}": {"model": "wl:block/nothing"} for t in ("bottom", "top", "double")}})
    for n in P.ANIM:
        w(RP, f"assets/wl/textures/block/{n}.png", P.strip(n)); w(RP, f"assets/wl/textures/block/{n}.png.mcmeta", {"animation": {"frametime": 1}})

    fn("belt/load", "scoreboard objectives add wl.bt dummy\nscoreboard objectives add wl.face dummy\nscoreboard objectives add wl.ls dummy\n" + f"scoreboard players set #1000 {V} 1000\nscoreboard players set #aim {V} 0\nscoreboard players set #4 {V} 4\nscoreboard players set #20 {V} 20\nfunction wl:sort/load")
    fn("belt/tick", f"""
    scoreboard players add #beat {V} 1
    execute as @e[type=minecraft:item_display,tag=wl.belt] at @s run function wl:belt/run
    scoreboard players operation #q {V} = #beat {V}
    scoreboard players operation #q {V} %= #4 {V}
    execute if score #q {V} matches 0 run function wl:sort/tick
    execute as @a[tag=wl.inlift] unless score @s wl.bt = #beat {V} run function wl:belt/out
    """)
    fn("belt/run", f"""
    execute if entity @s[tag=wl.d_conveyor] positioned ~-.5 ~-.5 ~-.5 as @e[type=!#wl:no_belt,tag=!wl.car,dx=0,dy=0,dz=0] at @s run function wl:belt/touch
    execute if entity @s[tag=wl.d_elevator] positioned ~-.5 ~-.5 ~-.5 as @e[type=!#wl:no_belt,tag=!wl.car,dx=0,dy=0,dz=0] at @s run function wl:belt/touch
    """)
    # whoever touches two belts is moved by the one under the middle of them, once
    fn("belt/touch", f"""
    execute if score @s wl.bt = #beat {V} run return 0
    execute if entity @s[gamemode=spectator] run return 0
    {mid} rotated as {ME.format("conveyor")} positioned as @s run return run function wl:belt/ride
    {mid} rotated as {ME.format("elevator")} positioned as @s run function wl:belt/lift
    """)
    face = lambda k: f"{mid} store result score #d {V} run scoreboard players get {ME.format(k)} wl.face"
    fn("belt/ride", f"""
    scoreboard players operation @s wl.bt = #beat {V}
    execute if entity @s[type=minecraft:player] run return run function wl:belt/walk
    {face("conveyor")}
    data modify storage wl:belt m set value [0d,0d,0d]
    execute if entity @s[type=minecraft:item] run function wl:belt/queue
    execute unless entity @s[tag=wl.stuck] run function wl:belt/ahead
    execute if score #d {V} matches 0 run function wl:belt/mid_x
    execute if score #d {V} matches 2 run function wl:belt/mid_x
    execute if score #d {V} matches 1 run function wl:belt/mid_z
    execute if score #d {V} matches 3 run function wl:belt/mid_z
    data modify entity @s Motion set from storage wl:belt m
    """)
    # nothing gets on at the end: what comes next waits behind it, and nothing on a belt that stands still rots away
    fn("belt/queue", f"""
    tag @s remove wl.stuck
    tag @s remove wl.jam
    execute unless block ^ ^ ^.25 {free} unless block ^ ^ ^.25 {SLAB} run tag @s add wl.jam
    execute if entity @s[tag=!wl.jam] positioned ^ ^ ^.35 if entity @e[type=minecraft:item,tag=wl.jam,distance=..0.25] run tag @s add wl.stuck
    execute if entity @s[tag=wl.stuck] run tag @s add wl.jam
    execute if entity @s[tag=wl.jam] run data modify entity @s Age set value 0s
    """)
    # 0 south, 1 west, 2 north, 3 east
    fn("belt/ahead", lines(lambda q: f"execute if score #d {V} matches {q[0]} run data modify storage wl:belt m[{q[1]}] set value {q[2] * b['speed']}d", ((0, 2, 1), (1, 0, -1), (2, 2, -1), (3, 0, 1))))
    for a, i in (("x", 0), ("z", 2)):
        fn(f"belt/mid_{a}", f"""
        execute store result score #f {V} run data get entity @s Pos[{i}] 1000
        scoreboard players operation #f {V} %= #1000 {V}
        scoreboard players remove #f {V} 500
        execute store result storage wl:belt m[{i}] double -0.0003 run scoreboard players get #f {V}
        """)
    # players keep their own steps. Next to a wall they are pushed off it a little
    s = b["speed"]; fn("belt/walk", f"""
    execute unless block ^ ^.6 ^.5 {free} run return 0
    execute unless block ^ ^1.4 ^.5 {free} run return 0
    execute unless block ^ ^.1 ^.5 {free} unless block ^ ^.1 ^.5 {SLAB} run return 0
    execute unless block ^.35 ^.6 ^ {free} run return run tp @s ^-.06 ^ ^{s}
    execute unless block ^-.35 ^.6 ^ {free} run return run tp @s ^.06 ^ ^{s}
    tp @s ^ ^ ^{s}
    """)

    # ------------------------------------------------------------ elevators: up, or down for players who look down or sneak. At the top they push you out the way they face
    up = b["lift"]; ahead = f"if block ^ ^1 ^.6 {free} if block ^ ^.02 ^.6"
    fn("belt/lift", f"""
    scoreboard players operation @s wl.bt = #beat {V}
    scoreboard players set #go {V} 1
    execute align xyz positioned ~.5 ~.5 ~.5 if entity @e[type=minecraft:item_display,tag=wl.d_elevator,distance=..0.1,scores={{wl.mode=1}}] run scoreboard players set #go {V} 0
    scoreboard players set #top {V} 1
    execute align xyz positioned ~.5 ~1.5 ~.5 if entity {ME.format("elevator")} run scoreboard players set #top {V} 0
    scoreboard players set #low {V} 1
    execute align xyz positioned ~.5 ~-.5 ~.5 if entity {ME.format("elevator")} run scoreboard players set #low {V} 0
    execute store result score #y {V} run data get entity @s Pos[1] 1000
    scoreboard players operation #y {V} %= #1000 {V}
    # is there room to step out
    scoreboard players set #exit {V} 0
    execute {ahead} {free} run scoreboard players set #exit {V} 1
    execute if score #y {V} matches 480.. {ahead} {SLAB} run scoreboard players set #exit {V} 1
    execute if entity @s[type=minecraft:player] run return run function wl:belt/lift_me
    data modify storage wl:belt m set value [0d,0d,0d]
    function wl:belt/mid_x
    function wl:belt/mid_z
    execute if score #go {V} matches 1 if score #top {V} matches 0 run data modify storage wl:belt m[1] set value {up + .03:.2f}d
    execute if score #go {V} matches 1 if score #top {V} matches 1 if score #y {V} matches ..560 run data modify storage wl:belt m[1] set value {up + .03:.2f}d
    execute if score #go {V} matches 1 if score #top {V} matches 1 if score #y {V} matches 561.. run data modify storage wl:belt m[1] set value .04d
    execute if score #go {V} matches 0 if score #low {V} matches 0 run data modify storage wl:belt m[1] set value -{up}d
    execute if score #go {V} matches 0 if score #low {V} matches 1 run data modify storage wl:belt m[1] set value -.04d
    {face("elevator")}
    execute if score #go {V} matches 1 if score #top {V} matches 1 if score #exit {V} matches 1 if score #y {V} matches 200.. run function wl:belt/ahead
    execute if score #go {V} matches 0 if score #low {V} matches 1 if score #exit {V} matches 1 run function wl:belt/ahead
    data modify entity @s Motion set from storage wl:belt m
    data modify entity @s fall_distance set value 0d
    """)
    fn("belt/lift_me", f"""
    execute if entity @s[x_rotation={b['look']}..90] run scoreboard players set #go {V} 0
    execute if entity @s[x_rotation=-90..-{b['look']}] run scoreboard players set #go {V} 1
    execute if predicate wl:sneaking run scoreboard players set #go {V} 0
    execute if entity @s[tag=!wl.inlift] run scoreboard players set @s wl.ls 0
    tag @s add wl.inlift
    scoreboard players set #want {V} 1
    execute if score #go {V} matches 0 run scoreboard players set #want {V} 2
    execute if score #go {V} matches 1 if score #top {V} matches 1 if score #y {V} matches 600.. run scoreboard players set #want {V} 3
    execute if score #go {V} matches 1 if score #top {V} matches 1 if score #exit {V} matches 1 if score #y {V} matches 50.. run scoreboard players set #want {V} 3
    execute unless score @s wl.ls = #want {V} run function wl:belt/change
    execute if score #want {V} matches 3 if score #exit {V} matches 1 run return run tp @s ^ ^ ^{s}
    # a gentle pull to the middle, weak enough to walk out on any floor
    execute align xz positioned ~.5 ~ ~.5 if entity @s[distance=.12..] facing entity @s feet positioned as @s run tp @s ^ ^ ^-.07
    """)
    fn("belt/change", f"""
    scoreboard players operation @s wl.ls = #want {V}
    effect clear @s minecraft:levitation
    effect clear @s minecraft:slow_falling
    execute if score #want {V} matches 1 run effect give @s minecraft:levitation infinite {round(up / .05) - 1} true
    execute if score #want {V} matches 2 run effect give @s minecraft:slow_falling infinite 0 true
    """)
    fn("belt/out", "tag @s remove wl.inlift\nscoreboard players reset @s wl.ls\neffect clear @s minecraft:levitation\neffect clear @s minecraft:slow_falling")

    # ------------------------------------------------------------ placing more, and tapping
    fn("belt/new", f"""
    tag @s add wl.belt
    scoreboard players operation @s wl.face = #rot {V}
    execute if entity @s[tag=wl.d_conveyor] if score #aim {V} matches 1.. run function wl:belt/aimed
    scoreboard players set #aim {V} 0
    execute if entity @s[tag=wl.d_elevator] positioned ~ ~-1 ~ if entity {ME.format("elevator")} run function wl:belt/same
    """)
    turned = lines(lambda i: f"execute if score @s wl.face matches {i} run rotate @s {i * 90} 0", range(4))
    fn("belt/aimed", f"scoreboard players operation @s wl.face = #aim {V}\nscoreboard players remove @s wl.face 1\n{turned}")
    fn("belt/same", f"scoreboard players operation @s wl.face = {ME.format('elevator')} wl.face\nscoreboard players operation @s wl.mode = {ME.format('elevator')} wl.mode\nexecute if score @s wl.mode matches 1 run tag @s add wl.on\n{turned}\nexecute at @s run function wl:dev/look_elevator")
    fn("belt/turn", f"""
    scoreboard players add @s wl.face 1
    execute if score @s wl.face matches 4.. run scoreboard players set @s wl.face 0
    {turned}
    playsound minecraft:block.lever.click block @a ~ ~ ~ .6 1.4
    {bar("Turned the belt", "green")}
    """)
    # the next piece of a conveyor goes on at its end
    fn("belt/extend", f"scoreboard players operation #aim {V} = @s wl.face\nscoreboard players add #aim {V} 1\nscoreboard players set #left {V} 32\nexecute rotated as @s positioned ^ ^ ^1 run function wl:belt/next")
    fn("belt/next", f"""
    scoreboard players remove #left {V} 1
    execute if score #left {V} matches 1.. if entity {ME.format("conveyor").replace("0.1", "0.4")} positioned ^ ^ ^1 run return run function wl:belt/next
    execute unless block ~ ~ ~ #minecraft:replaceable run return run {bar("Something is in the way", "yellow")}
    clear @a[tag=wl.who,gamemode=!creative] {B['BENCH_ID']}[minecraft:custom_data~{{{B['NS']}:"conveyor"}}] 1
    execute positioned ~ ~-.4 ~ run summon minecraft:marker ~ ~ ~ {{Tags:["wl.put","wl.k_conveyor"]}}
    """)
    # all of a shaft goes the same way
    fn("belt/flip", f"""
    scoreboard players set #to {V} 1
    execute if score @s wl.mode matches 1 run scoreboard players set #to {V} 0
    function wl:belt/flip_up
    execute positioned ~ ~-1 ~ as {ME.format("elevator")} at @s run function wl:belt/flip_down
    playsound minecraft:block.lever.click block @a ~ ~ ~ .6 1
    execute if score #to {V} matches 0 run {bar("The elevator goes up", "green")}
    execute if score #to {V} matches 1 run {bar("The elevator goes down", "green")}
    """)
    one = f"scoreboard players operation @s wl.mode = #to {V}\nexecute if score #to {V} matches 1 run tag @s add wl.on\nexecute if score #to {V} matches 0 run tag @s remove wl.on\nfunction wl:dev/look_elevator\n"
    for n, y in (("up", 1), ("down", -1)): fn(f"belt/flip_{n}", one + f"execute positioned ~ ~{y} ~ as {ME.format('elevator')} at @s run function wl:belt/flip_{n}")
