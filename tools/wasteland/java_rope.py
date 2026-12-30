"""Java: the Roper's rope, and how everything undead swims. Called by java_undead.py."""
from undead import ROPE, SWIM, MOBS

def build(B):
    fn, w, T, DP, RP, OV = (B[k] for k in ("fn", "w", "T", "DP", "RP", "OV"))
    V = "wl.v"; ALIVE = "gamemode=!creative,gamemode=!spectator,tag=!wl.safe"; PREY = "@a[tag=wl.prey,limit=1]"
    free = "#wl:walk_through"
    for root, key in (("", "condition"), (OV + "/", "type")): w(DP, f"{root}data/wl/predicate/wet.json", {key: "minecraft:location_check", "predicate": {"fluid": {"fluids": "#minecraft:water"}}})
    fn("rope/load", "\n".join(f"scoreboard objectives add wl.{o} dummy" for o in ("rope", "held", "len")))
    fn("rope/all", f"""
    execute as @e[type=minecraft:zombie,tag=wl.roping] run function wl:rope/hold
    execute as @a[tag=wl.roped] run function wl:rope/hold
    execute as @e[type=minecraft:item_display,tag=wl.rope] at @s run function wl:rope/tick
    """)
    # both ends forget the rope three ticks after it was last there
    fn("rope/hold", "scoreboard players remove @s wl.held 1\nexecute if score @s wl.held matches 1.. run return 0\ntag @s remove wl.roped\nexecute if entity @s[tag=wl.roping] run function wl:rope/idle")
    fn("rope/idle", "tag @s remove wl.roping\nattribute @s minecraft:movement_speed modifier remove wl:rope")
    # ------------------------------------------------------------ the throw. Runs as the zombie, twice a second, only while it is after somebody
    fair = f"""execute unless entity @a[tag=wl.prey,tag=!wl.roped,distance={ROPE['low']}..{ROPE['high']}] run return 0
    scoreboard players set #sight {V} 0
    execute as {PREY} on vehicle run scoreboard players set #sight {V} 2
    execute if score #sight {V} matches 2 run return 0
    scoreboard players set #left {V} {ROPE['high'] * 2}
    execute anchored eyes positioned ^ ^ ^ facing entity {PREY} eyes run function wl:mob/sight
    execute if score #sight {V} matches 0 run return 0"""
    fn("mob/roper", f"""
    execute if entity @s[tag=wl.roping] run return 0
    execute if entity @s[tag=wl.swing] run return run function wl:rope/throw
    execute if score @s wl.pw matches 1.. run return 0
    {fair}
    # half a second to get behind something
    tag @s add wl.swing
    playsound minecraft:entity.fishing_bobber.throw hostile @a ~ ~ ~ 1.5 .5
    particle minecraft:sweep_attack ~ ~2.2 ~ .2 0 .2 0 2
    """)
    fn("rope/throw", f"""
    tag @s remove wl.swing
    scoreboard players set @s wl.pw 2
    {fair}
    scoreboard players set @s wl.pw {ROPE['wait']}
    scoreboard players add #rope {V} 1
    scoreboard players operation @s wl.rope = #rope {V}
    scoreboard players operation {PREY} wl.rope = #rope {V}
    scoreboard players set @s wl.held 3
    scoreboard players set {PREY} wl.held 3
    tag @s add wl.roping
    tag {PREY} add wl.roped
    attribute @s minecraft:movement_speed modifier remove wl:rope
    attribute @s minecraft:movement_speed modifier add wl:rope -1 add_multiplied_total
    playsound minecraft:entity.fishing_bobber.retrieve hostile @a ~ ~ ~ 1.5 .6
    execute at {PREY} run playsound minecraft:item.lead.tied hostile @a ~ ~ ~ 1 .8
    title {PREY} actionbar {T("Roped! Shoot the Roper, or get behind something", "red")}
    summon minecraft:item_display ~ ~ ~ {{Tags:["wl.rope","wl.new"],item:{{id:"minecraft:music_disc_5",count:1,components:{{"minecraft:item_model":"wl:rope_line"}}}},item_display:"none",view_range:2f}}
    execute as @e[type=minecraft:item_display,tag=wl.rope,tag=wl.new,distance=..1,limit=1] run function wl:rope/new
    """)
    fn("rope/new", f"""
    tag @s remove wl.new
    scoreboard players operation @s wl.rope = #rope {V}
    scoreboard players set @s wl.age {ROPE['hold']}
    scoreboard players set @s wl.hp 0
    scoreboard players set @s wl.pw 0
    scoreboard players set @s wl.len {(ROPE['high'] + 1) * 1000}
    """ + "\n".join(f"execute at @s if entity @a[tag=wl.prey,distance=..{n}] run scoreboard players set @s wl.len {n * 1000}" for n in range(ROPE["high"], 1, -1)))
    # ------------------------------------------------------------ every tick, as the rope: it gets shorter, and whoever is further away than that gets pulled
    fn("rope/tick", f"""
    scoreboard players operation #id {V} = @s wl.rope
    execute as @e[type=minecraft:zombie,tag=wl.roping,distance=..{ROPE['far']}] if score @s wl.rope = #id {V} run tag @s add wl.rz
    execute as @a[tag=wl.roped,distance=..{ROPE['far']},{ALIVE}] if score @s wl.rope = #id {V} run tag @s add wl.rp
    scoreboard players set #ok {V} 0
    scoreboard players remove @s wl.age 1
    execute if score @s wl.age matches 1.. if entity @e[type=minecraft:zombie,tag=wl.rz,limit=1] if entity @a[tag=wl.rp,limit=1] run scoreboard players set #ok {V} 1
    # a shock, a car, or too close to pull any more
    execute if score #ok {V} matches 1 as @e[type=minecraft:zombie,tag=wl.rz,limit=1] if data entity @s active_effects[{{id:"minecraft:slowness"}}] run scoreboard players set #ok {V} 0
    execute if score #ok {V} matches 1 as @a[tag=wl.rp,limit=1] on vehicle run scoreboard players set #ok {V} 0
    execute if score #ok {V} matches 1 at @e[type=minecraft:zombie,tag=wl.rz,limit=1] if entity @a[tag=wl.rp,distance=..{ROPE['near']}] run scoreboard players set #ok {V} 0
    # four times a second: can it still see them?
    scoreboard players add @s wl.pw 1
    execute if score #ok {V} matches 1 if score @s wl.pw matches 5.. run function wl:rope/look
    execute if score #ok {V} matches 1 if score @s wl.hp matches {ROPE['lost'] // 5}.. run scoreboard players set #ok {V} 0
    execute if score #ok {V} matches 1 run function wl:rope/pull
    execute if score #ok {V} matches 0 run function wl:rope/cut
    tag @e[type=minecraft:zombie,tag=wl.rz] remove wl.rz
    tag @a[tag=wl.rp] remove wl.rp
    """)
    fn("rope/look", f"""
    scoreboard players set @s wl.pw 0
    tag @a[tag=wl.prey] remove wl.prey
    tag @a[tag=wl.rp] add wl.prey
    scoreboard players set #sight {V} 0
    scoreboard players set #left {V} {ROPE['far'] * 2}
    execute at @e[type=minecraft:zombie,tag=wl.rz,limit=1] positioned ~ ~1.6 ~ facing entity {PREY} eyes run function wl:mob/sight
    tag @a[tag=wl.prey] remove wl.prey
    execute if score #sight {V} matches 0 run scoreboard players add @s wl.hp 1
    execute if score #sight {V} matches 1 run scoreboard players set @s wl.hp 0
    execute as @a[tag=wl.rp] at @s run playsound minecraft:block.wool.step hostile @s ~ ~ ~ .5 .5
    """)
    fn("rope/cut", f"""
    execute as @a[tag=wl.rp] run title @s actionbar {T("The rope is off", "green")}
    execute at @a[tag=wl.rp] run playsound minecraft:item.lead.untied hostile @a ~ ~ ~ 1 1
    tag @a[tag=wl.rp] remove wl.roped
    execute as @e[type=minecraft:zombie,tag=wl.rz] run function wl:rope/idle
    kill @s
    """)
    fn("rope/pull", f"""
    scoreboard players set @a[tag=wl.rp] wl.held 3
    scoreboard players set @e[type=minecraft:zombie,tag=wl.rz] wl.held 3
    scoreboard players remove @s wl.len {round(ROPE['reel'] * 1000)}
    execute if score @s wl.len matches ..{round(ROPE['near'] * 1000)} run scoreboard players set @s wl.len {round(ROPE['near'] * 1000)}
    execute store result storage wl:mob r.a double .001 run scoreboard players get @s wl.len
    scoreboard players operation #q {V} = @s wl.len
    scoreboard players add #q {V} 1500
    execute store result storage wl:mob r.b double .001 run scoreboard players get #q {V}
    function wl:rope/reach with storage wl:mob r
    execute as @e[type=minecraft:zombie,tag=wl.rz,limit=1] at @s facing entity @a[tag=wl.rp,limit=1] feet run rotate @s ~ ~
    # the rope itself: one long box, stretched from the zombie's hand to the player's hip
    execute as @e[type=minecraft:zombie,tag=wl.rz,limit=1] run function wl:rope/from
    execute as @a[tag=wl.rp,limit=1] run function wl:rope/to
    execute at @e[type=minecraft:zombie,tag=wl.rz,limit=1] run tp @s ~ ~1.2 ~ 0 0
    function wl:rope/line with storage wl:mob l
    """)
    pos = (("x", 0), ("y", 1), ("z", 2))
    fn("rope/from", "\n".join(f"execute store result score #r{a} {V} run data get entity @s Pos[{i}] 1000" for a, i in pos))
    fn("rope/to", "\n".join(f"execute store result score #s{a} {V} run data get entity @s Pos[{i}] 1000\nscoreboard players operation #s{a} {V} -= #r{a} {V}" for a, i in pos)
        + f"\nscoreboard players remove #sy {V} 300\n" + "\n".join(f"execute store result storage wl:mob l.{a} double .001 run scoreboard players get #s{a} {V}\nexecute store result storage wl:mob l.{a}m double .0005 run scoreboard players get #s{a} {V}" for a, _ in pos)
        # the box may not lie along its own thickness, and may not be turned inside out
        + f"\nscoreboard players operation #o {V} = #sx {V}\nscoreboard players operation #o {V} *= #o {V}\nscoreboard players operation #p {V} = #sz {V}\nscoreboard players operation #p {V} *= #p {V}"
        + "".join(f"\nexecute if score #o {V} {'<=' if a else '>'} #p {V} if score #s{q} {V} matches {r} run data modify storage wl:mob l merge value {{a:{a},b:{b}}}" for q, r, a, b in (("z", "0..", 1, 0), ("z", "..-1", -1, 0), ("x", "..-1", 0, 1), ("x", "0..", 0, -1))))
    fn("rope/line", '$data modify entity @s transformation set value [$(a)f,0f,$(x)f,$(xm)f,0f,1f,$(y)f,$(ym)f,$(b)f,0f,$(z)f,$(zm)f,0f,0f,0f,1f]')
    fn("rope/reach", "$execute at @e[type=minecraft:zombie,tag=wl.rz,limit=1] as @a[tag=wl.rp,distance=$(a)..$(b)] at @s facing entity @e[type=minecraft:zombie,tag=wl.rz,limit=1] feet run function wl:rope/drag\n"
        "$execute at @e[type=minecraft:zombie,tag=wl.rz,limit=1] as @a[tag=wl.rp,distance=$(b)..] at @s facing entity @e[type=minecraft:zombie,tag=wl.rz,limit=1] feet run function wl:rope/drag_hard")
    wet = "if predicate wl:wet positioned ~ ~1.2 ~ if predicate wl:wet"
    for n, by in (("drag", ROPE["pull"]), ("drag_hard", ROPE["hard"])): fn(f"rope/{n}", f"""
    execute {wet} positioned ~ ~-1.2 ~ if block ^ ^ ^{by + .3:.2f} {free} positioned ~ ~1 ~ if block ^ ^ ^{by + .3:.2f} {free} positioned ~ ~-1 ~ run return run tp @s ^ ^ ^{by}
    execute rotated ~ 0 if block ^ ^ ^{by + .3:.2f} {free} if block ^ ^1 ^{by + .3:.2f} {free} run return run tp @s ^ ^ ^{by}
    # up a step, never through a wall
    execute rotated ~ 0 if block ^ ^1 ^{by + .3:.2f} {free} if block ^ ^2 ^{by + .3:.2f} {free} if block ~ ~2 ~ {free} run tp @s ^ ^1.02 ^{by}
    """)

    # ------------------------------------------------------------ swimming: straight at the player, up or down. Only where the water is deep enough to swim in
    fn("mob/water", f"""
    execute unless predicate wl:wet run return run tag @s remove wl.wet
    scoreboard players set #deep {V} 0
    execute positioned ~ ~1.2 ~ if predicate wl:wet run scoreboard players set #deep {V} 1
    execute positioned ~ ~-.7 ~ if predicate wl:wet run scoreboard players set #deep {V} 1
    scoreboard players set #to {V} 0
    execute on target if entity @s[type=minecraft:player,{ALIVE}] run function wl:mob/wade
    execute if score #to {V} matches 0 run return 0
    execute unless entity @a[tag=wl.wade,distance=1.3..] run return run tag @a[tag=wl.wade] remove wl.wade
    execute facing entity @a[tag=wl.wade,limit=1] feet run function wl:mob/swim
    tag @a[tag=wl.wade] remove wl.wade
    """)
    fn("mob/wade", f"tag @s add wl.wade\nscoreboard players set #to {V} 1")
    names = {"runner": "fast", "tank": "slow", "riot": "slow"}
    fn("mob/swim", "# a zombie that drowns would turn into something else\ndata merge entity @s {Motion:[0d,0d,0d],InWaterTime:0}\n" + f"execute if score #deep {V} matches 0 run return run function wl:mob/wading\n" + "\n".join(f"execute if entity @s[tag=wl.{k}] run return run function wl:mob/swim_{v}" for k, v in names.items()) + "\nfunction wl:mob/swim_speed")
    v = SWIM["wade"]; fn("mob/wading", f"execute rotated ~ 0 if block ^ ^ ^{v + .35:.3f} {free} if block ^ ^1 ^{v + .35:.3f} {free} run return run tp @s ^ ^ ^{v}\nexecute rotated ~ 0 if block ^ ^1 ^{v + .35:.3f} {free} if block ^ ^2 ^{v + .35:.3f} {free} if block ~ ~2 ~ {free} run tp @s ^ ^1.02 ^{v + .2:.3f}")
    for n, v in SWIM.items(): fn(f"mob/swim_{n}", f"""
    # under water, or level with the surface
    execute if block ^ ^ ^{v + .35:.3f} {free} if block ^ ^1 ^{v + .35:.3f} {free} positioned ^ ^ ^{v} if predicate wl:wet run return run tp @s ~ ~ ~
    execute rotated ~ 0 if block ^ ^ ^{v + .35:.3f} {free} if block ^ ^1 ^{v + .35:.3f} {free} run return run tp @s ^ ^ ^{v}
    # out of the water over an edge
    execute rotated ~ 0 if block ^ ^1 ^{v + .35:.3f} {free} if block ^ ^2 ^{v + .35:.3f} {free} if block ~ ~2 ~ {free} run return run tp @s ^ ^1.02 ^{v + .2:.3f}
    # or up along a wall
    execute if block ~ ~2 ~ {free} positioned ~ ~{v} ~ if predicate wl:wet run tp @s ~ ~ ~
    """)
    B["PUT"]("rope_line", B["MODEL"]([(a, b, "rope") for a, b, _ in __import__("power").CABLE]))
