"""Java cars. Called by build_java.py, which passes its helpers.
A car is an invisible pig (the game moves it: walls, steps, falling, water) with the model, seats, trunks and a click box placed around it every tick."""
import json, math, os
import cars as C
from cars import AIR, CARS, FIX, FLY as F, HITS, LAND, UPGRADES as UPS, SPOTS
from java_skills import TAIL, scale
from skills import XP
from world import LUCKY
from data import name

def build(B):
    w, fn, T, J, DP, RP, OV, pred, stack, arg = (B[k] for k in ("w", "fn", "T", "J", "DP", "RP", "OV", "pred", "stack", "arg"))
    V = "wl.v"; HULL = "@e[type=minecraft:pig,tag=wl.car"; ME = "tag=wl.me"; FUEL = 1000                  # fuel is counted in 1/1000 blocks
    lines = lambda f, it: "\n".join(f(*x) if isinstance(x, tuple) else f(x) for x in it)
    kinds = list(CARS.items())
    for k in ("forward", "backward", "left", "right", "jump", "sprint"):
        p = {"entity": "this", "predicate": {"minecraft:type_specific/player": {"input": {k: True}}}}
        w(DP, f"data/wl/predicate/key_{k}.json", {"condition": "minecraft:entity_properties", **p}); w(DP, f"{OV}/data/wl/predicate/key_{k}.json", {"type": "minecraft:entity_properties", **p})
    sines = ",".join(str(round(1000 * math.sin(math.radians(i / 10)))) for i in range(3600))
    fn("car/load", lines(lambda o: f"scoreboard objectives add wl.{o} dummy", ("id", "spd", "yaw", "fuel", "px", "pz", "far", "snd", "trip", "vy", "hs", "pit", "rol", "hint", "acc", "rate", "str", "rounds", "nit", "fwd", "again", "bore", "bit")) + f"""
    scoreboard objectives add wl.quit minecraft.custom:minecraft.leave_game
    team add wl.car
    team modify wl.car collisionRule never
    data modify storage wl:car sin set value [I;{sines}]
    scoreboard players add #cars {V} 0
    """ + f"scoreboard players set #{F['mild']} {V} {F['mild']}\nscoreboard players set #tilt {V} {F['tilt']}\nscoreboard players set #slope {V} {F['slope']}\nscoreboard players set #dive {V} {F['dive']}\nscoreboard players set #hug {V} {F['hug']}\nscoreboard players set #rise {V} {F['rise']}\nscoreboard players set #flare {V} {F['flare']}\n" + lines(lambda n: f"scoreboard players set #{n} {V} {n}", sorted({-1, 2, 3, 4, 5, 6, 8, 20, 60, 72, 93, 100, 400, 573, 900, 1000, 3600, C.ROLL, C.GRIP, 55})))
    fn("car/tick", f"""
    execute as @e[type=minecraft:marker,tag=wl.put_car] at @s run function wl:car/place
    execute as @e[type=minecraft:interaction,tag=wl.carbox] at @s run function wl:car/box
    execute as {HULL},tag=wl.awake] at @s run function wl:car/drive
    execute as @a[scores={{wl.quit=1..}}] run function wl:car/rejoin
    execute as @a[tag=wl.ride] at @s run function wl:car/rider
    execute as @a[tag=wl.chute,nbt={{OnGround:1b}}] run function wl:car/landed
    execute if score #tick {V} matches 3 run function wl:car/half
    execute if score #tick {V} matches 13 run function wl:car/half
    """)
    # every part of a car carries its number
    fn("car/mine", f"execute as @e[tag=wl.carpart,distance=..8] if score @s wl.id = #id {V} run tag @s add wl.me\nexecute if entity @s[type=minecraft:pig] unless entity @e[tag=wl.me,tag=wl.body,distance=..8] run function wl:car/fetch")
    fn("car/fetch", f"execute as @e[tag=wl.carpart,tag=!wl.car,tag=!wl.trunk] if score @s wl.id = #id {V} run tp @s ~ ~ ~\nexecute as @e[tag=wl.carpart,distance=..8] if score @s wl.id = #id {V} run tag @s add wl.me")
    DONE = f"tag @e[tag=wl.me,distance=..12] remove wl.me"

    # ------------------------------------------------------------ placing
    fn("car/place", "\n".join(f"execute if entity @s[tag=wl.k_{k}] run function wl:car/{k}" for k in LUCKY) + "\n" + "\n".join(f"execute if entity @s[tag=wl.k_{k}] run function wl:car/put_{k}" for k in CARS) + "\nkill @s")
    # a rare find, or what stands there otherwise
    for k, (what, chance, other) in LUCKY.items(): fn(f"car/{k}", f"""
        execute store result score #r {V} run random value 1..100
        execute if score #r {V} matches {chance + 1}.. run {f"return run function wl:car/put_{other}" if other else "return 0"}
        {f"data merge entity @s {{data:{{hp:{int(CARS[what]['hp'] * C.BROKEN['hp'])},fuel:0,broken:1b}}}}" if what in C.ELECTRIC else ""}
        function wl:car/put_{what}
        """)
    part = lambda kind, tags, extra="": f'summon minecraft:{kind} ~ ~ ~ {{Tags:["wl.carpart","wl.new",{",".join(chr(34) + t + chr(34) for t in tags)}]{extra}}}'
    def seat_make(i): return part("item_display", ["wl.seat", f"wl.seat{i}"], ",teleport_duration:2")
    own = f"scoreboard players operation @e[tag=wl.new,distance=..3] wl.id = #id {V}\nteam join wl.car @e[tag=wl.new,distance=..3]\ntag @e[tag=wl.new,distance=..3] add wl.me\ntag @e[tag=wl.new,distance=..3] remove wl.new\n"
    roofs = [k for k in LAND if k in SPOTS]
    def roof_part(k): return part("item_display", ["wl.roof"], f',teleport_duration:2,item:{{id:"minecraft:music_disc_5",count:1,components:{{"minecraft:item_model":"wl:{k}_gun"}}}},item_display:"none",transformation:{{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,{CARS[k]["grow"] / 2}f,0f],scale:[{CARS[k]["grow"]}f,{CARS[k]["grow"]}f,{CARS[k]["grow"]}f]}}')
    def fitted(k): return "" if k in AIR else lines(lambda u: f"execute if data entity @s data.ups.{u} run tag @e[type=minecraft:pig,tag=wl.new,distance=..1] add wl.u_{u}", UPS) + "\nexecute store result score @e[type=minecraft:pig,tag=wl.new,distance=..1,limit=1] wl.rounds run data get entity @s data.rounds\nscoreboard players set @e[type=minecraft:pig,tag=wl.new,distance=..1] wl.nit 0\n" + (f"execute if data entity @s data.ups.roof_gun run {roof_part(k)}\n" if k in roofs else "")
    for k, d in kinds:
        att = {"max_health": 40, "movement_speed": 0, "step_height": 1.1, "knockback_resistance": 1, "jump_strength": 0, "scale": d["hull"]}
        fn(f"car/put_{k}", f"""
        scoreboard players add #cars {V} 1
        scoreboard players operation #id {V} = #cars {V}
        summon minecraft:pig ~ ~ ~ {{Tags:["wl.car","wl.carpart","wl.new","wl.t_{k}","wl.awake"{',"wl.ev"' if k in C.ELECTRIC else ""}{',"wl.drill"' if k in C.DRILLS else ""}{"" if k in LAND else f',"wl.air","wl.{d["kind"]}"'}],Silent:1b,Invulnerable:1b,PersistenceRequired:1b,DeathLootTable:"minecraft:empty",active_effects:[{{id:"minecraft:invisibility",amplifier:0,duration:-1,show_particles:0b}}],attributes:[{",".join(f'{{id:"minecraft:{a}",base:{b}}}' for a, b in att.items())}]}}
        execute store result score @e[type=minecraft:pig,tag=wl.new,distance=..1,limit=1] wl.hp run data get entity @s data.hp
        execute store result score @e[type=minecraft:pig,tag=wl.new,distance=..1,limit=1] wl.fuel run data get entity @s data.fuel
        execute if data entity @s data.broken run tag @e[type=minecraft:pig,tag=wl.new,distance=..1] add wl.broken
        scoreboard players set #yaw {V} 0
        execute store result score #yaw {V} run data get entity @p[distance=..12] Rotation[0] 10
        scoreboard players operation #yaw {V} %= #3600 {V}
        scoreboard players operation @e[type=minecraft:pig,tag=wl.new,distance=..1] wl.yaw = #yaw {V}
        scoreboard players set @e[type=minecraft:pig,tag=wl.new,distance=..1] wl.spd 0
        scoreboard players set @e[type=minecraft:pig,tag=wl.new,distance=..1] wl.far 0
        scoreboard players set @e[type=minecraft:pig,tag=wl.new,distance=..1] wl.snd 0
        scoreboard players set @e[type=minecraft:pig,tag=wl.new,distance=..1] wl.vy 0
        scoreboard players set @e[type=minecraft:pig,tag=wl.new,distance=..1] wl.hs 0
        scoreboard players set @e[type=minecraft:pig,tag=wl.new,distance=..1] wl.pit 0
        scoreboard players set @e[type=minecraft:pig,tag=wl.new,distance=..1] wl.rol 0
        {part("item_display", ["wl.body"], f',teleport_duration:2,item:{{id:"minecraft:music_disc_5",count:1,components:{{"minecraft:item_model":"wl:{k}"}}}},item_display:"none"{"" if k in LAND else ",view_range:3f"},transformation:{{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,{d["grow"] / 2}f,0f],scale:[{d["grow"]}f,{d["grow"]}f,{d["grow"]}f]}}')}
        {part("interaction", ["wl.carbox"], f",width:{d['box'][0]}f,height:{d['box'][1]}f,response:true")}
        """ + lines(seat_make, range(len(d["seats"]))) + "\n" + lines(lambda i: part("item_display", [f"wl.hold{i}"], ",teleport_duration:2") + "\n" + part("chest_minecart", ["wl.trunk", f"wl.trunk{i}"], ',NoGravity:1b,Invulnerable:1b,CustomName:"Trunk",DisplayState:{Name:"minecraft:barrier",id:"minecraft:barrier"},CustomDisplayTile:1b'), range(len(d["trunks"]))) + f"""
        """ + fitted(k) + own + ("" if k in AIR else f"execute as @e[type=minecraft:pig,{ME},distance=..1,limit=1] at @s run function wl:car/dress\n") + lines(lambda i: f"execute as @e[{ME},tag=wl.trunk{i},distance=..3,limit=1] run ride @s mount @e[{ME},tag=wl.hold{i},distance=..3,limit=1]", range(len(d["trunks"]))) + f"""
        playsound minecraft:block.anvil.place block @a ~ ~ ~ .6 .8
        {DONE}""")
        # lines the parts up with the pig. Seats are moved through their data: a teleport would reset the camera of whoever sits in them
        sync = [f"execute as @e[{ME},tag=wl.carbox,distance=..12] run tp @s ~ ~ ~", f"$execute as @e[{ME},tag=wl.body,distance=..12] run tp @s ~ ~ ~ $(yaw) $(pit)", 'summon minecraft:marker ~ ~ ~ {Tags:["wl.mk"]}']
        for t, x, y, z in [(f"seat{i}", *q) for i, q in enumerate(d["seats"])] + [(f"hold{i}", *q) for i, q in enumerate(d["trunks"])]: sync += [f"$execute rotated $(yaw) $(pit) positioned ^{x} ^{y} ^{z} run tp @e[type=minecraft:marker,tag=wl.mk,distance=..4,limit=1] ~ ~ ~", f"execute as @e[{ME},tag=wl.{t},distance=..12] run data modify entity @s Pos set from entity @e[type=minecraft:marker,tag=wl.mk,distance=..6,limit=1] Pos"]
        if k in roofs:
            top, z = SPOTS[k][3]; spot = f"$execute rotated $(yaw) $(pit) positioned ^ ^{round((top + 1) / 16, 3)} ^{round(-z / 16, 3)} run tp @e[{ME},tag=wl.roof"
            sync += [f"{spot},tag=!wl.aimed,distance=..12] ~ ~ ~ $(yaw) 0", f"{spot},tag=wl.aimed,distance=..12] ~ ~ ~"]
        sync.append("kill @e[type=minecraft:marker,tag=wl.mk,distance=..6]")
        # a trunk is a chest minecart inside the body. It rides along on a holder, so it can't fall behind
        for i in range(len(d["trunks"])): sync.append(f"$execute as @e[{ME},tag=wl.trunk{i},distance=..12] run rotate @s $(yaw) 0" + (f"\nexecute as @e[{ME},tag=wl.trunk{i},distance=..12] run rotate @s ~{d['trunk_turn']} 0" if d["trunk_turn"] else ""))
        fn(f"car/sync_{k}", "\n".join(sync))
    fn("car/sync", f"execute store result storage wl:car y.yaw float .1 run scoreboard players get @s wl.yaw\nexecute store result storage wl:car y.pit float .1 run scoreboard players get @s wl.pit\n" + lines(lambda k: f"execute if entity @s[tag=wl.t_{k}] run function wl:car/sync_{k} with storage wl:car y", CARS))

    # moves #v towards #to. The change #r builds up by #j a tick to at most #by, and fades out before it gets there. The same sums as ease() in scripts/cars.js
    fn("car/ease", f"""
    scoreboard players operation #d {V} = #to {V}
    scoreboard players operation #d {V} -= #v {V}
    scoreboard players operation #w {V} = #d {V}
    scoreboard players operation #w {V} /= #k {V}
    execute if score #d {V} matches 1.. if score #w {V} matches ..0 run scoreboard players set #w {V} 1
    scoreboard players operation #w {V} < #by {V}
    scoreboard players operation #by {V} *= #-1 {V}
    scoreboard players operation #w {V} > #by {V}
    scoreboard players operation #w {V} -= #r {V}
    scoreboard players operation #w {V} < #j {V}
    scoreboard players operation #j {V} *= #-1 {V}
    scoreboard players operation #w {V} > #j {V}
    scoreboard players operation #r {V} += #w {V}
    execute if score #d {V} matches 0.. run scoreboard players operation #r {V} < #d {V}
    execute if score #d {V} matches ..0 run scoreboard players operation #r {V} > #d {V}
    scoreboard players operation #v {V} += #r {V}
    """)
    def ease(o, rate, by, jerk, near):                       # towards #to. by and jerk are numbers or names of scores
        put = lambda n, x: f"scoreboard players set #{n} {V} {x}" if isinstance(x, int) else f"scoreboard players operation #{n} {V} = {x} {V}"
        return f"scoreboard players operation #v {V} = @s {o}\nscoreboard players operation #r {V} = @s {rate}\n{put('by', by)}\n{put('j', jerk)}\nscoreboard players set #k {V} {near}\nfunction wl:car/ease\nscoreboard players operation @s {o} = #v {V}\nscoreboard players operation @s {rate} = #r {V}"

    # ------------------------------------------------------------ driving, every tick for a car that is in use
    fn("car/drive", f"""
    scoreboard players operation #id {V} = @s wl.id
    function wl:car/mine
    # cars from before 0.2.3 don't have these yet
    scoreboard players add @s wl.acc 0
    scoreboard players add @s wl.rate 0
    scoreboard players add @s wl.str 0
    scoreboard players set #gas {V} 0
    scoreboard players set #turn {V} 0
    scoreboard players set #driver {V} 0
    scoreboard players set #climb {V} 0
    scoreboard players set #lookp {V} 0
    scoreboard players set #nitro {V} 0
    execute as @e[{ME},tag=wl.seat0,distance=..12,limit=1] on passengers if entity @s[type=minecraft:player] run function wl:car/keys
    execute unless score @s wl.hp matches 1.. run scoreboard players set #gas {V} 0
    execute unless score @s wl.fuel matches 1.. run scoreboard players set #gas {V} 0
    """ + lines(lambda k: f"execute if entity @s[tag=wl.t_{k}] run function wl:car/stats_{k}", CARS) + f"""
    # the driver's skill
    scoreboard players set #lv {V} 0
    execute as @a[tag=wl.driver,limit=1] run scoreboard players operation #lv {V} = @s wl.driving
    {scale("#max", "speed", 1, "#lv " + V)}
    execute if score @s wl.hp matches ..0 run scoreboard players set #max {V} 0
    execute if score @s wl.hp <= #weak {V} run function wl:car/limp
    execute if entity @s[tag=!wl.air] run function wl:car/land
    execute if entity @s[tag=wl.air] run function wl:car/fly
    execute if score @s wl.spd matches {C.RAM_FROM}.. run function wl:car/ram_front
    execute if score @s wl.spd matches ..-{C.RAM_FROM} run function wl:car/ram_back
    execute if score #driver {V} matches 1 if score @s wl.hp matches 1.. if score @s wl.fuel matches 1.. run function wl:car/engine
    execute if score #driver {V} matches 1 run function wl:car/hud
    function wl:car/sync
    execute if score #driver {V} matches 0 if score @s wl.spd matches 0 if entity @s[nbt={{OnGround:1b}}] run function wl:car/sleep
    tag @a[tag=wl.driver] remove wl.driver
    {DONE}
    """)
    # nitro: jump, or let go of forward and push it again right away
    N = C.NITRO
    fn("car/nitro", f"""
    scoreboard players set #fw {V} 0
    execute if score #gas {V} matches 1 run scoreboard players set #fw {V} 1
    scoreboard players set #go {V} 0
    execute if score #climb {V} matches 1 run scoreboard players set #go {V} 1
    execute if score @s wl.fwd matches 0 if score @s wl.again matches 1.. run scoreboard players set #go {V} 1
    execute if score #go {V} matches 1 if score #fw {V} matches 1 if score @s wl.nit matches 0 run function wl:car/nitro_go
    execute if score @s wl.again matches 1.. run scoreboard players remove @s wl.again 1
    execute if score #fw {V} matches 0 if score @s wl.fwd matches 1 run scoreboard players set @s wl.again {N['twice']}
    scoreboard players operation @s wl.fwd = #fw {V}
    execute if score @s wl.nit matches ..-1 run scoreboard players add @s wl.nit 1
    execute if score @s wl.nit matches 1.. run function wl:car/nitro_on
    """)
    fn("car/nitro_go", f"scoreboard players set @s wl.nit {N['last']}\nscoreboard players set @s wl.again 0\nplaysound wl:crash block @a ~ ~ ~ .5 2\nplaysound minecraft:entity.blaze.shoot block @a ~ ~ ~ .7 .7")
    fn("car/nitro_on", f"""
    scoreboard players set #nitro {V} 1
    scoreboard players set #k {V} {round(N['top'] * 10)}
    scoreboard players operation #max {V} *= #k {V}
    scoreboard players set #k {V} 10
    scoreboard players operation #max {V} /= #k {V}
    scoreboard players set #k {V} {N['push']}
    scoreboard players operation #accel {V} *= #k {V}
    scoreboard players operation #jerk {V} *= #k {V}
    execute store result storage wl:car y.yaw float .1 run scoreboard players get @s wl.yaw
    function wl:car/flames with storage wl:car y
    scoreboard players remove @s wl.nit 1
    execute if score @s wl.nit matches 0 run scoreboard players set @s wl.nit -{N['rest']}
    """)
    fn("car/flames", "\n".join(f"$execute if entity @s[tag=wl.t_{k}] rotated $(yaw) 0 positioned ^ ^.6 ^-{CARS[k]['nose'] + .4:g} run particle minecraft:flame ~ ~ ~ .3 .1 .3 .02 4" for k in LAND))
    fn("car/land", f"""
    execute if entity @s[tag=wl.u_nitro] run function wl:car/nitro
    execute if block ~ ~.3 ~ minecraft:water if score #max {V} matches 151.. run scoreboard players set #max {V} 150
    execute if block ~ ~-.2 ~ minecraft:water if score #max {V} matches 151.. run scoreboard players set #max {V} 150
    execute if entity @s[tag=wl.went] run function wl:car/bump
    execute if entity @s[tag=wl.drill] run function wl:car/drill
    execute if score @s wl.spd matches 1.. run function wl:car/nose
    # slows down for a sharp turn
    execute if score #gas {V} matches 1 if score #turn {V} matches 0 if score @s wl.spd matches {C.CORNER + 1}.. run function wl:car/corner
    execute if score #gas {V} matches 1 run function wl:car/gas
    execute if score #gas {V} matches -1 run function wl:car/reverse
    execute if score #gas {V} matches 0 run function wl:car/roll
    execute if score @s wl.spd > #max {V} run scoreboard players remove @s wl.spd {C.SOFTEN}
    execute if score @s wl.spd matches 0 run scoreboard players set @s wl.str 0
    execute unless score @s wl.spd matches 0 run function wl:car/steer
    function wl:car/push
    """)
    # ------------------------------------------------------------ the Drill Rig: everything in front of it, layer by layer. Straight on, or a block up or down where the driver looks
    Q = C.DRILL; far = CARS["miner"]["nose"]
    fn("car/drill", f"""
    execute if score @s wl.dig matches 1.. run scoreboard players remove @s wl.dig 1
    execute if score @s wl.dig matches 1.. run return run function wl:car/drilling
    execute unless score #gas {V} matches 1 run return 0
    execute unless score @s wl.hp matches 1.. run return 0
    execute if entity @a[tag=wl.driver,tag=wl.safe] run return 0
    scoreboard players set #dug {V} 0
    scoreboard players set #hard {V} 0
    execute store result storage wl:car y.yaw float .1 run scoreboard players get @s wl.yaw
    data modify storage wl:car y.x set from entity @s Pos[0]
    data modify storage wl:car y.y set from entity @s Pos[1]
    data modify storage wl:car y.z set from entity @s Pos[2]
    execute if score #lookp {V} matches {Q['steep'] * 10}.. run function wl:car/drill_down with storage wl:car y
    execute if score #lookp {V} matches ..-{Q['steep'] * 10} run function wl:car/drill_up with storage wl:car y
    execute if score #lookp {V} matches -{Q['steep'] * 10 - 1}..{Q['steep'] * 10 - 1} run function wl:car/drill_on with storage wl:car y
    execute if score #dug {V} matches 0 run return run scoreboard players set @s wl.dig 0
    execute as @e[type=minecraft:item,distance=..4,tag=!wl.dugup] run function wl:car/hand_over
    scoreboard players set @s wl.dig {Q['every']}
    execute if score #hard {V} matches 1.. run scoreboard players set @s wl.dig {Q['hard']}
    execute if score #hard {V} matches 1.. run tag @s add wl.slow
    execute if score #hard {V} matches 0 run tag @s remove wl.slow
    # what it costs
    scoreboard players operation #a {V} = #dug {V}
    scoreboard players set #k {V} {round(Q['fuel'] * FUEL)}
    scoreboard players operation #a {V} *= #k {V}
    scoreboard players operation @s wl.fuel -= #a {V}
    execute if score @s wl.fuel matches ..-1 run scoreboard players set @s wl.fuel 0
    scoreboard players operation @s wl.bore += #dug {V}
    scoreboard players operation #a {V} = @s wl.bore
    scoreboard players set #k {V} {Q['wear']}
    scoreboard players operation #a {V} /= #k {V}
    scoreboard players operation @s wl.bore %= #k {V}
    scoreboard players operation @s wl.hp -= #a {V}
    execute if score @s wl.hp matches ..0 run playsound wl:crash block @a ~ ~ ~ 1.5 .7
    playsound minecraft:block.grindstone.use block @a ~ ~ ~ .7 .6
    playsound minecraft:block.deepslate.break block @a ~ ~ ~ 1 .7
    function wl:car/drilling
    """)
    fn("car/drilling", f"execute if entity @s[tag=wl.slow] if score #max {V} matches {Q['slow'] + 1}.. run scoreboard players set #max {V} {Q['slow']}\nexecute if score #max {V} matches {Q['speed'] + 1}.. run scoreboard players set #max {V} {Q['speed']}\nexecute if score @s wl.spd > #max {V} run scoreboard players operation @s wl.spd = #max {V}\nscoreboard players add @s wl.bit 1\nexecute if score @s wl.bit matches 8.. run scoreboard players set @s wl.bit 0\n"
        + "\n".join(f"execute if score @s wl.bit matches {i * 2} as @e[{ME},tag=wl.body,distance=..12] run data modify entity @s item.components.\"minecraft:item_model\" set value \"wl:miner{f'_d{i}' if i else ''}\"" for i in range(4)))
    side = [round(-Q["wide"] + i * Q["wide"] / 2, 3) for i in range(5)]
    for n, rows in (("on", (.1, 1.1, 2.1)), ("down", (2.1, 1.1, .1, -.9)), ("up", (1.1, 2.1, 3.1))): fn(f"car/drill_{n}", "\n".join(f"$execute rotated $(yaw) 0 positioned ^{x} ^{y} ^{round(far + z, 2)} if block ~ ~ ~ #wl:drill run function wl:car/bore {{x:$(x),y:$(y),z:$(z)}}" for z in (.1, Q["to"] * .55, Q["to"]) for y in rows for x in side))
    fn("car/bore", f"scoreboard players add #dug {V} 1\nexecute if block ~ ~ ~ #wl:hard run scoreboard players add #hard {V} 1\n$loot spawn $(x) $(y) $(z) mine ~ ~ ~ minecraft:diamond_pickaxe\nparticle minecraft:campfire_cosy_smoke ~ ~ ~ .3 .3 .3 .01 1\nsetblock ~ ~ ~ minecraft:air")
    fn("car/hand_over", "tag @s add wl.dugup\ndata merge entity @s {PickupDelay:0s,Motion:[0d,0d,0d]}\nexecute on origin run return 0\ntp @s @a[tag=wl.driver,limit=1]")
    natural = ["#minecraft:" + t for t in "base_stone_overworld base_stone_nether dirt sand terracotta ice snow coal_ores iron_ores copper_ores gold_ores redstone_ores lapis_ores diamond_ores emerald_ores leaves mineable/shovel".split()] + ["minecraft:" + t for t in "stone cobblestone mossy_cobblestone deepslate cobbled_deepslate tuff granite diorite andesite calcite dripstone_block pointed_dripstone sandstone red_sandstone gravel clay basalt smooth_basalt blackstone netherrack end_stone magma_block obsidian amethyst_block budding_amethyst raw_iron_block raw_copper_block raw_gold_block ancient_debris nether_quartz_ore infested_stone infested_deepslate".split() if t != "obsidian"]
    w(DP, "data/wl/tags/block/drill.json", {"values": [{"id": x, "required": False} for x in natural]})
    fn("car/sleep", "tag @s remove wl.awake\ntag @s remove wl.went\ndata modify entity @s Motion set value [0d,0d,0d]")
    fn("car/keys", f"""
    tag @s add wl.driver
    scoreboard players set #driver {V} 1
    execute if predicate wl:key_forward run scoreboard players set #gas {V} 1
    execute if predicate wl:key_backward run scoreboard players set #gas {V} -1
    execute if predicate wl:key_left run scoreboard players remove #turn {V} 1
    execute if predicate wl:key_right run scoreboard players add #turn {V} 1
    execute if predicate wl:key_jump run scoreboard players set #climb {V} 1
    execute if predicate wl:key_sprint run scoreboard players set #climb {V} -1
    execute store result score #look {V} run data get entity @s Rotation[0] 10
    execute store result score #lookp {V} run data get entity @s Rotation[1] 10
    """)
    for k, d in kinds: fn(f"car/stats_{k}", lines(lambda n, v: f"scoreboard players set #{n} {V} {v}", dict(max=d["max"], accel=d["accel"], jerk=d["jerk"], brake=d["brake"], rate=int(d["turn"] * (F["bend"] if d["kind"] == "plane" else 1)), swing=max(1, d["turn"] // 15) if d["kind"] == "plane" else max(2, d["turn"] // 6), ram=d["ram"], full=d["hp"], weak=d["hp"] // 4, tank=d["can"] * d["cans"] * FUEL, can=d["can"] * FUEL, soft=C.BUMP["per"] if k in LAND else F["hurt"], hurts=C.BUMP["hurts"] if k in LAND else 300, free=C.BUMP["free"] if k in LAND else 200,
        **({} if k in LAND else dict(up=d.get("climb", 0), lift=d.get("lift", 0), ends=d.get("lift", 0) * 4 // 3, pull=d.get("pull", 0), stall=d.get("stall", 0), bank=(200 if d["kind"] == "heli" else 350) * 100 // d["turn"]))).items()) + ("" if k in AIR else "\nexecute if entity @s[tag=wl.u_armor_plates] run function wl:car/plated\nexecute if entity @s[tag=wl.u_spiked_ram] run function wl:car/rammer"))
    fn("car/stats", lines(lambda k: f"execute if entity @s[tag=wl.t_{k}] run function wl:car/stats_{k}", CARS))
    times = lambda n, f: f"scoreboard players set #k {V} {round(f * 100)}\nscoreboard players operation {n} {V} *= #k {V}\nscoreboard players operation {n} {V} /= #100 {V}\n"
    fn("car/plated", times("#full", 1 + C.PLATES) + times("#weak", 1 + C.PLATES))
    fn("car/rammer", times("#ram", C.RAMMER["damage"]))
    fn("car/limp", f"scoreboard players operation #max {V} *= #60 {V}\nscoreboard players operation #max {V} /= #100 {V}\nparticle minecraft:large_smoke ~ ~1.3 ~ .3 .2 .3 .01 1")
    # the pedals: forward and back speed up gently, against the way it rolls they brake, and without them it rolls out
    fn("car/gas", f"""
    execute if score @s wl.spd matches ..-1 run return run function wl:car/brake
    execute if score @s wl.spd > #max {V} run return run scoreboard players set @s wl.acc 0
    scoreboard players operation #to {V} = #max {V}
    {ease('wl.spd', 'wl.acc', '#accel', '#jerk', C.NEAR)}
    """)
    fn("car/reverse", f"""
    execute if score @s wl.spd matches 1.. run return run function wl:car/brake
    scoreboard players set #to {V} -{C.REVERSE}
    {ease('wl.spd', 'wl.acc', '#accel', '#jerk', C.NEAR)}
    """)
    fn("car/brake", f"scoreboard players operation #a {V} = #brake {V}\nfunction wl:car/slower")
    fn("car/roll", f"""
    execute if score @s wl.spd matches 0 run return run scoreboard players set @s wl.acc 0
    scoreboard players operation #a {V} = @s wl.spd
    execute if score #a {V} matches ..-1 run scoreboard players operation #a {V} *= #-1 {V}
    scoreboard players operation #a {V} /= #{C.ROLL} {V}
    scoreboard players add #a {V} {C.DRAG}
    function wl:car/slower
    """)
    # #a slower, whichever way it goes
    fn("car/slower", f"""
    scoreboard players set @s wl.acc 0
    scoreboard players set #w {V} 0
    execute if score @s wl.spd matches 1.. run scoreboard players set #w {V} 1
    execute if score #w {V} matches 1 run scoreboard players operation @s wl.spd -= #a {V}
    execute if score #w {V} matches 1 if score @s wl.spd matches ..-1 run scoreboard players set @s wl.spd 0
    execute if score #w {V} matches 0 run scoreboard players operation @s wl.spd += #a {V}
    execute if score #w {V} matches 0 if score @s wl.spd matches 1.. run scoreboard players set @s wl.spd 0
    """)
    # A and D turn the car and the driver's view together. Without them the nose follows where the driver looks, unless they look back over their shoulder
    fn("car/corner", f"""
    function wl:car/look
    execute if score #to {V} matches -300..300 run return 0
    scoreboard players operation #a {V} = #max {V}
    scoreboard players operation #a {V} *= #55 {V}
    scoreboard players operation #a {V} /= #100 {V}
    execute if score #a {V} matches ..{C.CORNER} run scoreboard players set #a {V} {C.CORNER}
    scoreboard players operation #max {V} < #a {V}
    """)
    # hardly turns when it crawls, and wider when it is fast
    soften = lambda n, gap: f"scoreboard players set #t {V} 0\nexecute if score {n} {V} matches {gap + 1}.. run scoreboard players set #t {V} -{gap}\nexecute if score {n} {V} matches ..-{gap + 1} run scoreboard players set #t {V} {gap}\nexecute if score #t {V} matches 0 run scoreboard players set {n} {V} 0\nscoreboard players operation {n} {V} += #t {V}"
    fn("car/steer", f"""
    scoreboard players operation #a {V} = @s wl.spd
    execute if score #a {V} matches ..-1 run scoreboard players operation #a {V} *= #-1 {V}
    execute if score #a {V} matches {C.GRIP + 1}.. run scoreboard players operation #rate {V} *= #{C.GRIP} {V}
    execute if score #a {V} matches {C.GRIP + 1}.. run scoreboard players operation #rate {V} /= #a {V}
    scoreboard players operation #a {V} /= #6 {V}
    scoreboard players operation #rate {V} < #a {V}
    scoreboard players set #to {V} 0
    execute if score #turn {V} matches 0 unless score #gas {V} matches 0 run function wl:car/look
    function wl:car/wheel
    """)
    # how far the driver looks to the side. Back over the shoulder doesn't count
    fn("car/look", f"""
    scoreboard players operation #to {V} = #look {V}
    scoreboard players operation #to {V} -= @s wl.yaw
    scoreboard players operation #to {V} %= #3600 {V}
    execute if score #to {V} matches 1800.. run scoreboard players operation #to {V} -= #3600 {V}
    execute unless score #to {V} matches -1000..1000 run scoreboard players set #to {V} 0
    execute if entity @s[tag=wl.plane] run function wl:car/calm
    """)
    # a plane flies straight on while its pilot looks a little to the side
    fn("car/calm", soften("#to", F["calm"]))
    # turns by #to at most, or to the side of #turn. The turn builds up and fades out like everything else
    fn("car/wheel", f"""
    execute unless score #turn {V} matches 0 run scoreboard players operation #to {V} = #turn {V}
    execute unless score #turn {V} matches 0 run scoreboard players operation #to {V} *= #1000 {V}
    execute unless score #turn {V} matches 0 if score @s wl.spd matches ..-1 if entity @s[tag=!wl.up] run scoreboard players operation #to {V} *= #-1 {V}
    scoreboard players set #v {V} 0
    scoreboard players operation #r {V} = @s wl.str
    scoreboard players operation #by {V} = #rate {V}
    scoreboard players operation #j {V} = #swing {V}
    scoreboard players set #k {V} 6
    execute if entity @s[tag=wl.plane] run scoreboard players set #k {V} {F['ease_in']}
    function wl:car/ease
    scoreboard players operation @s wl.str = #r {V}
    scoreboard players operation #by {V} = #v {V}
    scoreboard players operation @s wl.yaw += #by {V}
    scoreboard players operation @s wl.yaw %= #3600 {V}
    execute if score #turn {V} matches 0 run return 0
    execute store result storage wl:car t.by float .1 run scoreboard players get #by {V}
    execute as @a[tag=wl.driver,limit=1] at @s run function wl:car/view with storage wl:car t
    """)
    fn("car/view", "$rotate @s ~$(by) ~")
    fn("car/push", f"""
    execute store result score @s wl.px run data get entity @s Pos[0] 1000
    execute store result score @s wl.pz run data get entity @s Pos[2] 1000
    execute if score @s wl.spd matches 0 unless entity @s[tag=wl.went] run return 0
    tag @s remove wl.went
    scoreboard players operation @s wl.hs = @s wl.spd
    function wl:car/aim
    data modify storage wl:car m[1] set from entity @s Motion[1]
    data modify entity @s Motion set from storage wl:car m
    execute if score @s wl.spd matches 0 run return 0
    tag @s add wl.went
    scoreboard players operation #a {V} = @s wl.spd
    execute if score #a {V} matches ..-1 run scoreboard players operation #a {V} *= #-1 {V}
    scoreboard players operation #b {V} = #a {V}
    function wl:car/burn
    """)
    # fuel (#b) and wear (#a)
    fn("car/burn", f"""
    # fuel and wear
    {scale("#b", "fuel", -1, "#lv " + V)}
    execute if score #nitro {V} matches 1 run scoreboard players operation #b {V} *= #{N['burn']} {V}
    execute unless score #gas {V} matches 0 run scoreboard players operation @s wl.fuel -= #b {V}
    execute if score #driver {V} matches 1 run scoreboard players operation @s wl.trip += #a {V}
    execute if score @s wl.trip matches {XP['trip'] * 1000}.. run function wl:car/trip
    execute if score @s wl.fuel matches ..-1 run scoreboard players set @s wl.fuel 0
    scoreboard players operation @s wl.far += #a {V}
    execute if score @s wl.far matches {C.WEAR * 1000}.. run scoreboard players remove @s wl.hp 1
    execute if score @s wl.far matches {C.WEAR * 1000}.. run scoreboard players set @s wl.far 0
    """)
    # where a speed of wl.hs along the ground takes it
    fn("car/aim", f"""
    execute store result storage wl:car a.s int 1 run scoreboard players get @s wl.yaw
    scoreboard players operation #cos {V} = @s wl.yaw
    scoreboard players operation #cos {V} += #900 {V}
    scoreboard players operation #cos {V} %= #3600 {V}
    execute store result storage wl:car a.c int 1 run scoreboard players get #cos {V}
    function wl:car/sincos with storage wl:car a
    scoreboard players operation #sin {V} *= @s wl.hs
    scoreboard players operation #cos {V} *= @s wl.hs
    data modify storage wl:car m set value [0d,0d,0d]
    execute store result storage wl:car m[0] double -.000001 run scoreboard players get #sin {V}
    execute store result storage wl:car m[2] double .000001 run scoreboard players get #cos {V}
    """)
    fn("car/trip", f"scoreboard players remove @s wl.trip {XP['trip'] * 1000}\nexecute as @a[tag=wl.driver,limit=1] run function wl:skill/drive")
    fn("car/sincos", f"$execute store result score #sin {V} run data get storage wl:car sin[$(s)]\n$execute store result score #cos {V} run data get storage wl:car sin[$(c)]")
    # did it get as far as it should have since the last tick? Then nothing was in the way
    fn("car/bump", f"""
    execute unless score @s wl.hs matches 60.. unless score @s wl.hs matches ..-60 run return 0
    execute store result score #x {V} run data get entity @s Pos[0] 1000
    execute store result score #z {V} run data get entity @s Pos[2] 1000
    scoreboard players operation #x {V} -= @s wl.px
    scoreboard players operation #z {V} -= @s wl.pz
    scoreboard players operation #x {V} *= #x {V}
    scoreboard players operation #z {V} *= #z {V}
    scoreboard players operation #x {V} += #z {V}
    # not moved at all: it waits for land that is still loading. (Walls are seen by car/nose before it touches them)
    execute if score #x {V} matches 0 if entity @s[tag=wl.air] run return 0
    scoreboard players operation #z {V} = @s wl.hs
    scoreboard players operation #z {V} *= #z {V}
    scoreboard players operation #z {V} /= #5 {V}
    execute if score #x {V} < #z {V} run return run function wl:car/crash
    scoreboard players operation #z {V} *= #3 {V}
    execute if score #x {V} < #z {V} run function wl:car/scrape
    """)
    fn("car/scrape", f"scoreboard players operation @s wl.spd *= #93 {V}\nscoreboard players operation @s wl.spd /= #100 {V}\nplaysound minecraft:entity.iron_golem.step block @a ~ ~ ~ .5 .6")
    fn("car/crash", f"""
    scoreboard players operation #a {V} = @s wl.spd
    execute if score #a {V} matches ..-1 run scoreboard players operation #a {V} *= #-1 {V}
    scoreboard players set @s wl.spd 0
    scoreboard players set @s wl.hs 0
    execute if score #a {V} < #hurts {V} run return 0
    scoreboard players operation #a {V} -= #free {V}
    scoreboard players operation #a {V} /= #soft {V}
    {scale("#a", "crash", -1, "#lv " + V)}
    scoreboard players operation @s wl.hp -= #a {V}
    playsound wl:crash block @a ~ ~ ~ 1.5
    particle minecraft:crit ~ ~1 ~ .8 .4 .8 .3 20
    execute if entity @s[tag=wl.up] if score @s wl.hp matches ..0 run function wl:car/boom
    """)
    fn("car/nose", f"execute store result storage wl:car y.yaw float .1 run scoreboard players get @s wl.yaw\ndata modify storage wl:car y.pit set value 0f\nexecute if entity @s[tag=wl.plane] store result storage wl:car y.pit float .1 run scoreboard players get @s wl.pit\n# coming in to land the nose may point down: how hard it touches the ground is up to car/touch\nexecute if entity @s[tag=wl.plane] if score @s wl.pit matches 51.. run data modify storage wl:car y.pit set value 5f\n" + lines(lambda k: f"execute if entity @s[tag=wl.t_{k}] run scoreboard players set #a {V} {round(CARS[k]['nose'] * 1000)}", CARS) + f"\nscoreboard players operation #a {V} += @s wl.spd\nexecute store result storage wl:car y.far double .001 run scoreboard players get #a {V}\n" + lines(lambda k: f"execute if entity @s[tag=wl.t_{k}] run function wl:car/nose_{k} with storage wl:car y", CARS))
    for k, d in kinds:                                       # the nose sticks out of the pig: stop at anything too high to climb
        fn(f"car/nose_{k}", f"scoreboard players set #wall {V} 0\n" + lines(lambda x: f"$execute rotated $(yaw) $(pit) positioned ^{x} ^1.3 ^$(far) unless block ~ ~ ~ #wl:walk_through run scoreboard players set #wall {V} 1", (-.6, 0, .6)) + f"\nexecute if score #wall {V} matches 1 run function wl:car/crash")

    # ------------------------------------------------------------ flying. wl.spd = speed, wl.hs = how much of it goes along the ground, wl.vy = up, wl.pit and wl.rol = how the body leans, tag wl.up = in the air
    toward = lambda o, to, by: f"scoreboard players operation #d {V} = {to} {V}\nscoreboard players operation #d {V} -= @s {o}\nexecute if score #d {V} matches {by}.. run scoreboard players set #d {V} {by}\nexecute if score #d {V} matches ..-{by} run scoreboard players set #d {V} -{by}\nscoreboard players operation @s {o} += #d {V}"
    fn("car/fly", f"""
    scoreboard players set #ok {V} 0
    execute if score #driver {V} matches 1 if score @s wl.hp matches 1.. if score @s wl.fuel matches 1.. run scoreboard players set #ok {V} 1
    scoreboard players set #gnd {V} 0
    execute if entity @s[nbt={{OnGround:1b}}] run scoreboard players set #gnd {V} 1
    execute if entity @s[tag=wl.went] run function wl:car/ahead
    execute if score @s wl.spd matches 1.. run function wl:car/nose
    execute if score #gnd {V} matches 1 if entity @s[tag=wl.up] run function wl:car/touch
    execute if score #gnd {V} matches 0 run tag @s add wl.up
    scoreboard players set #by {V} 0
    execute if entity @s[tag=wl.heli] run function wl:car/heli
    execute if entity @s[tag=wl.plane] run function wl:car/plane
    execute store result score #y {V} run data get entity @s Pos[1]
    execute if score #y {V} matches {F['top']}.. if score @s wl.vy matches 1.. run scoreboard players set @s wl.vy 0
    # lean into turns
    scoreboard players operation #by {V} *= #bank {V}
    scoreboard players operation #by {V} /= #100 {V}
    execute if score #gnd {V} matches 1 run scoreboard players set #by {V} 0
    {toward('wl.rol', '#by', 40)}
    execute unless score #d {V} matches 0 store result storage wl:car y.rol float .0017453 run scoreboard players get @s wl.rol
    execute unless score #d {V} matches 0 run function wl:car/lean with storage wl:car y
    execute if score #ok {V} matches 1 if entity @s[tag=!wl.on] run function wl:car/spin_on
    execute if score #ok {V} matches 0 if entity @s[tag=wl.on] run function wl:car/spin_off
    function wl:car/push_air
    """)
    # bumping into land that is still loading is no crash
    fn("car/ahead", f"scoreboard players set #wait {V} 0\nexecute store result storage wl:car y.yaw float .1 run scoreboard players get @s wl.yaw\nfunction wl:car/ahead_look with storage wl:car y\nexecute if score #wait {V} matches 0 run function wl:car/bump")
    fn("car/ahead_look", f"$execute rotated $(yaw) 0 positioned ^ ^ ^5 unless loaded ~ ~ ~ run scoreboard players set #wait {V} 1")
    fn("car/lean", f"$data merge entity @e[{ME},tag=wl.body,distance=..12,limit=1] {{start_interpolation:0,interpolation_duration:2,transformation:{{left_rotation:{{axis:[0f,0f,1f],angle:$(rol)f}}}}}}")
    for n, tag, e in (("on", "add", "_on"), ("off", "remove", "")): fn(f"car/spin_{n}", f"tag @s {tag} wl.on\n" + lines(lambda k: f"execute if entity @s[tag=wl.t_{k}] as @e[{ME},tag=wl.body,distance=..12] run data modify entity @s item.components.\"minecraft:item_model\" set value \"wl:{k}{e}\"", AIR))
    fn("car/touch", f"""
    tag @s remove wl.up
    scoreboard players operation #a {V} = @s wl.vy
    scoreboard players set @s wl.vy -80
    execute unless score #a {V} matches ..-{F['hard']} if score @s wl.hp matches 1.. run return run playsound minecraft:entity.iron_golem.step block @a ~ ~ ~ 1 .6
    scoreboard players operation #a {V} *= #-1 {V}
    scoreboard players remove #a {V} {F['soft']}
    scoreboard players operation #a {V} /= #{F['land']} {V}
    {scale("#a", "crash", -1, "#lv " + V)}
    execute if score #a {V} matches 1.. run scoreboard players operation @s wl.hp -= #a {V}
    playsound wl:crash block @a ~ ~ ~ 1.5
    scoreboard players operation @s wl.spd /= #2 {V}
    execute if score @s wl.hp matches ..0 run function wl:car/boom
    """)
    fn("car/boom", f"""
    execute if entity @s[tag=wl.boomed] run return run scoreboard players set @s wl.hp 0
    tag @s add wl.boomed
    tag @s add wl.dead
    scoreboard players set @s wl.hp 0
    scoreboard players set @s wl.spd 0
    playsound wl:boom block @a ~ ~ ~ 4
    particle minecraft:explosion_emitter ~ ~1 ~ 1 .5 1 0 3
    particle minecraft:large_smoke ~ ~1 ~ 1.5 1 1.5 .05 60
    execute as @e[{ME},tag=wl.seat,distance=..12] on passengers run damage @s {F['boom']} wl:wreck
    """)
    # the nose comes around to where the pilot looks. A and D turn nose and view together
    fn("car/turn", f"""
    scoreboard players set #to {V} 0
    execute if score #turn {V} matches 0 if score #driver {V} matches 1 run function wl:car/look
    function wl:car/wheel
    """)
    fn("car/heli", f"""
    execute if score #gnd {V} matches 1 if score #max {V} matches {F['taxi']}.. run scoreboard players set #max {V} {F['taxi']}
    execute if score #gas {V} matches -1 if score #lookp {V} matches {F['steep']}.. run scoreboard players set #climb {V} -1
    execute if score #gas {V} matches -1 if score #lookp {V} matches {F['steep']}.. run scoreboard players set #gas {V} 0
    execute if score #gas {V} matches 1 run function wl:car/gas
    execute if score #gas {V} matches -1 run function wl:car/reverse
    scoreboard players set #to {V} 0
    execute if score #gas {V} matches 0 run function wl:car/float
    execute if score @s wl.spd > #max {V} run scoreboard players remove @s wl.spd {C.SOFTEN}
    # up and down: Space and Ctrl, or by looking up or down while flying on
    scoreboard players set #to {V} 0
    scoreboard players operation #a {V} = #lookp {V}
    execute if score #a {V} matches 1.. run scoreboard players remove #a {V} {F['flat']}
    execute if score #lookp {V} matches ..-1 run scoreboard players add #a {V} {F['flat']}
    execute if score #lookp {V} matches -{F['flat']}..{F['flat']} run scoreboard players set #a {V} 0
    scoreboard players operation #a {V} *= #up {V}
    scoreboard players operation #a {V} /= #400 {V}
    execute if score #gas {V} matches 1 run scoreboard players operation #to {V} -= #a {V}
    execute if score #climb {V} matches 1 run scoreboard players operation #to {V} = #up {V}
    scoreboard players operation #a {V} = #up {V}
    scoreboard players operation #a {V} *= #-1 {V}
    execute if score #climb {V} matches -1 run scoreboard players operation #to {V} = #a {V}
    execute if score #to {V} > #up {V} run scoreboard players operation #to {V} = #up {V}
    execute if score #to {V} < #a {V} run scoreboard players operation #to {V} = #a {V}
    execute if score #to {V} matches ..-{F['soft_down']} run scoreboard players set #to {V} -{F['soft_down']}
    # nobody flying it: it comes down by itself
    execute if score #driver {V} matches 0 run scoreboard players set #to {V} -{F['sink']}
    execute if score @s wl.fuel matches ..0 run scoreboard players set #to {V} -{F['dead']}
    execute if score @s wl.hp matches ..0 run scoreboard players set #to {V} -{F['wreck']}
    scoreboard players set #falls {V} 0
    execute if score @s wl.fuel matches ..0 run scoreboard players set #falls {V} 1
    execute if score @s wl.hp matches ..0 run scoreboard players set #falls {V} 1
    # close to the ground it slows down by itself
    execute if score #gnd {V} matches 0 if score #falls {V} matches 0 if score #to {V} matches ..-1 run function wl:car/hug
    execute if score #falls {V} matches 0 if score #to {V} matches 1.. run function wl:car/lift_off
    execute if score #gnd {V} matches 1 run function wl:car/skids
    execute unless score #gnd {V} matches 1 run function wl:car/rise
    execute if score #gnd {V} matches 1 if score #to {V} matches 1.. run function wl:car/rise
    execute if score #gnd {V} matches 0 run function wl:car/turn
    scoreboard players operation @s wl.hs = @s wl.spd
    scoreboard players operation @s wl.pit = @s wl.spd
    scoreboard players operation @s wl.pit *= #tilt {V}
    scoreboard players operation @s wl.pit /= #1000 {V}
    execute if score #gnd {V} matches 1 run scoreboard players set @s wl.pit 0
    """)
    fn("car/float", f"scoreboard players set @s wl.acc 0\n" + toward('wl.spd', '#to', 16))
    fn("car/above", f"scoreboard players set #h {V} 7\n" + lines(lambda h: f"execute unless block ~ ~-{h} ~ #wl:walk_through run scoreboard players set #h {V} {h}", range(6, 0, -1)))
    fn("car/hug", f"""
    function wl:car/above
    scoreboard players add #h {V} 1
    scoreboard players operation #h {V} *= #hug {V}
    scoreboard players operation #h {V} *= #-1 {V}
    scoreboard players operation #to {V} > #h {V}
    """)
    # it takes off slowly
    fn("car/lift_off", f"""
    function wl:car/above
    execute if score #h {V} matches 7.. run return 0
    scoreboard players operation #h {V} *= #rise {V}
    scoreboard players add #h {V} 10
    scoreboard players operation #to {V} < #h {V}
    """)
    fn("car/skids", f"scoreboard players set @s wl.rate 0\nexecute if score #to {V} matches ..0 run return run scoreboard players set @s wl.vy -80\nexecute if score @s wl.vy matches ..-1 run scoreboard players set @s wl.vy 0")
    fn("car/rise", f"""
    execute if score #falls {V} matches 1 run return run function wl:car/rise_fall
    execute if score @s wl.vy matches ..-1 if score #to {V} > @s wl.vy run return run function wl:car/rise_save
    # slower than now: it stops a little quicker than it got going
    scoreboard players operation #n {V} = #to {V}
    execute if score #n {V} matches ..-1 run scoreboard players operation #n {V} *= #-1 {V}
    scoreboard players operation #m {V} = @s wl.vy
    execute if score #m {V} matches ..-1 run scoreboard players operation #m {V} *= #-1 {V}
    execute if score #n {V} < #m {V} run return run function wl:car/rise_stop
    {ease('wl.vy', 'wl.rate', '#lift', F['jerk'], F['near'])}
    """)
    fn("car/rise_fall", ease('wl.vy', 'wl.rate', F['fall'], F['stop'], F['near']))
    # catching a fall is quicker
    fn("car/rise_save", ease('wl.vy', 'wl.rate', F['save'], F['save_jerk'], F['settle']))
    fn("car/rise_stop", ease('wl.vy', 'wl.rate', '#ends', F['stop'], F['settle']))
    fn("car/plane", f"""
    execute if score #gnd {V} matches 1 run function wl:car/taxi
    execute if score #gnd {V} matches 0 run function wl:car/wings
    # split the speed into along and up
    scoreboard players operation #p {V} = @s wl.pit
    scoreboard players operation #p {V} %= #3600 {V}
    execute store result storage wl:car a.s int 1 run scoreboard players get #p {V}
    scoreboard players operation #p {V} += #900 {V}
    scoreboard players operation #p {V} %= #3600 {V}
    execute store result storage wl:car a.c int 1 run scoreboard players get #p {V}
    function wl:car/sincos with storage wl:car a
    scoreboard players operation #cos {V} *= @s wl.spd
    scoreboard players operation #cos {V} /= #1000 {V}
    scoreboard players operation @s wl.hs = #cos {V}
    execute if score #gnd {V} matches 1 if score #off {V} matches 0 run return run scoreboard players set @s wl.vy -80
    execute if score #gnd {V} matches 1 if score @s wl.vy matches ..19 run scoreboard players set @s wl.vy 20
    scoreboard players operation #sin {V} *= @s wl.spd
    scoreboard players operation #sin {V} /= #1000 {V}
    scoreboard players set #to {V} 0
    scoreboard players operation #to {V} -= #sin {V}
    execute if score @s wl.spd < #stall {V} run scoreboard players operation #to {V} += @s wl.spd
    execute if score @s wl.spd < #stall {V} run scoreboard players operation #to {V} -= #stall {V}
    # the plane follows its nose a little later
    scoreboard players operation #d {V} = #to {V}
    scoreboard players operation #d {V} -= @s wl.vy
    execute if score #d {V} matches 1..5 run scoreboard players set #d {V} 6
    scoreboard players operation #d {V} /= #6 {V}
    execute if score #d {V} matches {F['heave']}.. run scoreboard players set #d {V} {F['heave']}
    execute if score #d {V} matches ..-{F['heave']} run scoreboard players set #d {V} -{F['heave']}
    scoreboard players operation @s wl.vy += #d {V}
    """)
    fn("car/taxi", f"""
    execute if score #gas {V} matches 1 run function wl:car/gas
    execute if score #gas {V} matches -1 run function wl:car/reverse
    execute if score #gas {V} matches 0 run function wl:car/roll
    execute if score @s wl.spd > #max {V} run scoreboard players remove @s wl.spd {C.SOFTEN}
    execute unless score @s wl.spd matches 0 run function wl:car/steer
    # taking off: the nose comes up first, then the wheels
    execute if score @s wl.pit matches 51.. run scoreboard players set @s wl.pit 50
    scoreboard players set #to {V} 0
    execute if score #climb {V} matches 1 run scoreboard players set #to {V} -80
    # only with W, or a landing while looking up would bounce
    execute if score #climb {V} matches 0 if score #gas {V} matches 1 if score #lookp {V} matches ..-50 run scoreboard players set #to {V} -80
    execute if score #ok {V} matches 0 run scoreboard players set #to {V} 0
    execute if score @s wl.spd < #stall {V} run scoreboard players set #to {V} 0
    function wl:car/agility
    scoreboard players set #m {V} 1
    execute if score #to {V} matches 0 run scoreboard players set #n {V} 15
    execute if score #to {V} matches 0 run scoreboard players set #m {V} 2
    scoreboard players set #off {V} 0
    execute if score #to {V} matches -80 run scoreboard players set #off {V} 1
    {ease('wl.pit', 'wl.rate', '#n', '#m', F['settle'])}
    execute unless score @s wl.pit matches ..-{F['rotate']} run scoreboard players set #off {V} 0
    """)
    # how fast the nose can turn: the faster it flies, the better it answers
    fn("car/agility", f"""
    scoreboard players operation #n {V} = @s wl.spd
    scoreboard players operation #n {V} *= #pull {V}
    scoreboard players operation #n {V} /= #1000 {V}
    execute if score #n {V} matches ..{F['slowest'] - 1} run scoreboard players set #n {V} {F['slowest']}
    """)
    # out of a dive is quicker
    fn("car/save", f"scoreboard players operation #n {V} *= #3 {V}\nscoreboard players operation #n {V} /= #2 {V}\nscoreboard players set #m {V} 2")
    fn("car/flare", f"""
    function wl:car/above
    scoreboard players operation #h {V} *= #flare {V}
    scoreboard players add #h {V} 40
    scoreboard players operation #to {V} < #h {V}
    """)
    fn("car/wings", f"""
    execute if score #gas {V} matches 1 if score @s wl.spd < #max {V} run scoreboard players operation @s wl.spd += #accel {V}
    execute if score #gas {V} matches -1 run scoreboard players remove @s wl.spd {F['airbrake']}
    execute if score #gas {V} matches 0 run scoreboard players remove @s wl.spd {F['glide']}
    execute if score @s wl.spd > #max {V} run scoreboard players remove @s wl.spd 4
    scoreboard players operation #to {V} = #lookp {V}
    {soften('#to', F['level'])}
    scoreboard players operation #to {V} *= #{F['mild']} {V}
    scoreboard players operation #to {V} /= #100 {V}
    execute if score #climb {V} matches 1 run scoreboard players set #to {V} -{F['jump']}
    execute if score #climb {V} matches -1 run scoreboard players set #to {V} {F['ease']}
    execute if score #to {V} matches ..-{F['up']} run scoreboard players set #to {V} -{F['up']}
    execute if score #to {V} matches {F['down']}.. run scoreboard players set #to {V} {F['down']}
    execute if score #driver {V} matches 0 run scoreboard players set #to {V} 100
    execute if score @s wl.spd < #stall {V} if score #to {V} matches ..{F['drop']} run scoreboard players set #to {V} {F['drop']}
    execute if score @s wl.hp matches ..0 run scoreboard players set #to {V} {F['down']}
    # close to the ground it levels out by itself
    execute if score #ok {V} matches 1 if score #to {V} matches 1..{F['ease']} run function wl:car/flare
    function wl:car/agility
    scoreboard players set #m {V} 1
    execute if score @s wl.pit matches 1.. if score #to {V} < @s wl.pit run function wl:car/save
    {ease('wl.pit', 'wl.rate', '#n', '#m', F['ease_in'])}
    # downhill it gains speed, uphill it loses some
    scoreboard players operation #a {V} = @s wl.pit
    scoreboard players operation #a {V} *= #slope {V}
    scoreboard players operation #a {V} /= #573 {V}
    scoreboard players operation @s wl.spd += #a {V}
    scoreboard players operation #a {V} = #max {V}
    execute if score @s wl.hp matches ..0 run scoreboard players set #a {V} 1000
    scoreboard players operation #a {V} *= #dive {V}
    scoreboard players operation #a {V} /= #100 {V}
    execute if score @s wl.spd > #a {V} run scoreboard players operation @s wl.spd = #a {V}
    execute if score @s wl.spd matches ..0 run scoreboard players set @s wl.spd 0
    function wl:car/turn
    """)
    fn("car/push_air", f"""
    execute store result score @s wl.px run data get entity @s Pos[0] 1000
    execute store result score @s wl.pz run data get entity @s Pos[2] 1000
    tag @s remove wl.went
    function wl:car/aim
    execute store result storage wl:car m[1] double .001 run scoreboard players get @s wl.vy
    data modify entity @s Motion set from storage wl:car m
    execute unless score @s wl.hs matches 0 run tag @s add wl.went
    # in the air the engine burns fuel even when it hangs still
    scoreboard players operation #a {V} = @s wl.spd
    execute if score #a {V} matches ..-1 run scoreboard players operation #a {V} *= #-1 {V}
    scoreboard players operation #b {V} = #a {V}
    execute if score #gnd {V} matches 0 if score #b {V} matches ..{F['idle']} run scoreboard players set #b {V} {F['idle']}
    execute if entity @s[tag=wl.plane] if score #gas {V} matches 0 run scoreboard players set #b {V} 0
    execute if score #ok {V} matches 1 if score #gnd {V} matches 0 run scoreboard players set #gas {V} 1
    execute if score #ok {V} matches 0 run scoreboard players set #gas {V} 0
    function wl:car/burn
    """)

    # ------------------------------------------------------------ running things over
    fn("car/ram_front", "execute store result storage wl:car y.yaw float .1 run scoreboard players get @s wl.yaw\nfunction wl:car/ram_at with storage wl:car y")
    fn("car/ram_back", "execute store result storage wl:car y.yaw float .1 run scoreboard players get @s wl.yaw\nfunction wl:car/ram_behind with storage wl:car y")
    for n, z in (("at", 1.3), ("behind", -1.3)):
        fn(f"car/ram_{n}", f"""
        $execute rotated $(yaw) 0 positioned ^ ^.3 ^{z} unless entity @e[type=#wl:hostile,tag=!wl.pet,distance=..2] run return 0
        scoreboard players operation #a {V} = @s wl.spd
        execute if score #a {V} matches ..-1 run scoreboard players operation #a {V} *= #-1 {V}
        scoreboard players operation #a {V} *= #ram {V}
        execute store result storage wl:car r.n int .001 run scoreboard players get #a {V}
        data modify storage wl:car r.v set from storage wl:car m
        data modify storage wl:car r.v[1] set value .45d
        scoreboard players set #cost {V} 0
        scoreboard players set #slow {V} 100
        $execute rotated $(yaw) 0 positioned ^ ^.3 ^{z} as @e[type=#wl:hostile,tag=!wl.pet,distance=..2] at @s run function wl:car/hit with storage wl:car r
        execute if score #cost {V} matches 1.. as @a[tag=wl.driver,limit=1] run function wl:skill/ram
        execute if entity @s[tag=wl.u_spiked_ram] run function wl:car/spare
        scoreboard players operation @s wl.hp -= #cost {V}
        scoreboard players operation @s wl.spd *= #slow {V}
        scoreboard players operation @s wl.spd /= #100 {V}
        """)
    fn("car/spare", f"""
    scoreboard players set #k {V} {C.RAMMER['spare']}
    scoreboard players operation #cost {V} /= #k {V}
    scoreboard players remove #slow {V} 100
    scoreboard players operation #slow {V} /= #k {V}
    scoreboard players add #slow {V} 100
    """)
    fn("car/hit", f"""
    scoreboard players set #ok {V} 0
    $execute if entity @a[tag=wl.driver] store success score #ok {V} run damage @s $(n) wl:ram by @a[tag=wl.driver,limit=1]
    $execute unless entity @a[tag=wl.driver] store success score #ok {V} run damage @s $(n) wl:ram
    execute if score #ok {V} matches 0 run return 0
    playsound wl:ram block @a ~ ~ ~ 1.2
    particle minecraft:damage_indicator ~ ~1 ~ .3 .3 .3 .2 4
    execute if entity @s[tag=wl.tank] run scoreboard players set #slow {V} 45
    execute if entity @s[tag=wl.tank] run return run scoreboard players add #cost {V} {HITS['ram_tank']}
    data modify entity @s Motion set from storage wl:car r.v
    scoreboard players add #cost {V} {HITS['ram']}
    execute if score #slow {V} matches 50.. run scoreboard players remove #slow {V} 6
    """)

    # ------------------------------------------------------------ engine sound and dashboard
    fn("car/engine", f"""
    scoreboard players operation #a {V} = @s wl.spd
    execute if score #a {V} matches ..-1 run scoreboard players operation #a {V} *= #-1 {V}
    scoreboard players operation #a {V} += #900 {V}
    scoreboard players operation @s wl.snd -= #a {V}
    execute if score @s wl.snd matches 1.. run return 0
    scoreboard players set @s wl.snd {int(900 * (C.LOOP - .1) * 20 / .75)}
    execute store result storage wl:car e.p float .00083 run scoreboard players get #a {V}
    data modify storage wl:car e.s set value "engine"
    execute if entity @s[tag=wl.ev] run data modify storage wl:car e.s set value "whine"
    execute if entity @s[tag=wl.heli] run data modify storage wl:car e merge value {{s:"heli",p:1f}}
    execute if entity @s[tag=wl.plane] run data modify storage wl:car e.s set value "prop"
    function wl:car/engine_play with storage wl:car e
    """)
    fn("car/engine_play", "$playsound wl:$(s) neutral @a ~ ~ ~ .7 $(p)")
    fn("car/hud", f"""
    execute as @a[tag=wl.driver,limit=1] if items entity @s weapon.mainhand *[minecraft:custom_data~{{gun:{{}}}}] run return 0
    # what the keys do stays up for a moment
    execute as @a[tag=wl.driver,limit=1] if score @s wl.hint matches 1.. run return run scoreboard players remove @s wl.hint 1
    scoreboard players operation #a {V} = @s wl.spd
    execute if score #a {V} matches ..-1 run scoreboard players operation #a {V} *= #-1 {V}
    scoreboard players operation #a {V} *= #72 {V}
    execute store result storage wl:car h.v int .001 run scoreboard players get #a {V}
    scoreboard players operation #a {V} = #tank {V}
    scoreboard players operation #a {V} /= #100 {V}
    scoreboard players operation #f {V} = @s wl.fuel
    scoreboard players operation #f {V} /= #a {V}
    execute store result storage wl:car h.f int 1 run scoreboard players get #f {V}
    scoreboard players operation #h {V} = @s wl.hp
    execute if score #h {V} matches ..-1 run scoreboard players set #h {V} 0
    scoreboard players operation #h {V} *= #100 {V}
    scoreboard players operation #h {V} /= #full {V}
    execute store result storage wl:car h.h int 1 run scoreboard players get #h {V}
    data modify storage wl:car h.fc set value "white"
    execute if score #f {V} matches ..15 run data modify storage wl:car h.fc set value "red"
    data modify storage wl:car h.hc set value "white"
    execute if score #h {V} matches ..25 run data modify storage wl:car h.hc set value "red"
    execute if score @s wl.hp matches ..0 run return run title @a[tag=wl.driver] actionbar {T("Broken down. Fix it with a Repair Kit, steel or scrap", "red")}
    execute if score @s wl.fuel matches ..0 if entity @s[tag=wl.ev] run return run title @a[tag=wl.driver] actionbar {T("The battery is empty. Park it at a Charging Station, or use a Car Battery on it", "red")}
    execute if score @s wl.fuel matches ..0 run return run title @a[tag=wl.driver] actionbar {T("Out of fuel. Get out and use a Fuel Can on it", "red")}
    execute as @a[tag=wl.driver,limit=1] run function wl:skill/tail
    function wl:car/what_fuel
    data modify storage wl:car h.n set value ""
    data modify storage wl:car h.nc set value "aqua"
    execute if entity @s[tag=wl.u_nitro] run data modify storage wl:car h.n set value "    Nitro"
    execute unless score @s wl.nit matches 0 run data modify storage wl:car h.nc set value "dark_gray"
    function wl:car/gun_text
    execute if entity @s[tag=!wl.air] run return run function wl:car/hud_show with storage wl:car h
    execute store result storage wl:car h.y int 1 run data get entity @s Pos[1]
    data modify storage wl:car h.sc set value "yellow"
    execute if entity @s[tag=wl.plane,tag=wl.up] if score @s wl.spd < #stall {V} run data modify storage wl:car h.sc set value "red"
    function wl:car/hud_air with storage wl:car h
    """)
    fn("car/hud_air", '$title @a[tag=wl.driver] actionbar [{text:"$(v) km/h",color:"$(sc)"},{text:"    Height ",color:"gray"},{text:"$(y)",color:"white"},{text:"    Fuel ",color:"gray"},{text:"$(f)%",color:"$(fc)"},{text:"    Body ",color:"gray"},{text:"$(h)%",color:"$(hc)"},' + TAIL + ']')
    fn("car/hud_show", '$title @a[tag=wl.driver] actionbar [{text:"$(v) km/h",color:"yellow"},{text:"    $(ft) ",color:"gray"},{text:"$(f)%",color:"$(fc)"},{text:"    Car ",color:"gray"},{text:"$(h)%",color:"$(hc)"},{text:"$(gt)",color:"gray"},{text:"$(gn)",color:"$(gc)"},{text:"$(n)",color:"$(nc)"},' + TAIL + ']')

    fn("car/what_fuel", 'data modify storage wl:car h.ft set value "Fuel"\nexecute if entity @s[tag=wl.ev] run data modify storage wl:car h.ft set value "Battery"')
    fn("car/gun_text", """
    data modify storage wl:car h.gt set value ""
    data modify storage wl:car h.gn set value ""
    data modify storage wl:car h.gc set value "white"
    execute if entity @s[tag=!wl.u_roof_gun] run return 0
    data modify storage wl:car h.gt set value "    Gun "
    execute store result storage wl:car h.gn int 1 run scoreboard players get @s wl.rounds
    execute unless score @s wl.rounds matches 1.. run data modify storage wl:car h.gc set value "red"
    """)
    # ------------------------------------------------------------ clicking the car
    fn("car/box", f"""
    execute if data entity @s interaction run function wl:car/clicked
    execute if data entity @s attack run function wl:car/punched
    """)
    who = lambda rel: f"scoreboard players operation #id {V} = @s wl.id\nexecute on {rel} run tag @s add wl.who\nfunction wl:car/mine\n"
    done = f"\ntag @a[tag=wl.who] remove wl.who\n{DONE}"
    fn("car/clicked", who("target") + f"data remove entity @s interaction\nexecute unless entity @a[tag=wl.who,tag=wl.ride] as {HULL},{ME},distance=..6,limit=1] at @s run function wl:car/use" + done)
    held = lambda k: f"items entity @a[tag=wl.who,limit=1] weapon.mainhand {pred(k)}"
    fn("car/use", lines(lambda k: f"execute if entity @s[tag=wl.t_{k}] run function wl:car/stats_{k}", CARS) + f"""
    execute if entity @s[tag=wl.broken] run return run function wl:car/revive
    execute if {held('battery')} if entity @s[tag=wl.ev] run return run function wl:car/battery
    execute if {held('fuel_can')} run return run function wl:car/fill
    """ + lines(lambda k: f"execute if {held(k)} run return run function wl:car/fix_{k}", FIX) + "\n" + lines(lambda u: f"execute if {held(u)} run return run function wl:car/fit_{u}", UPS) + f"""
    execute if entity @s[tag=wl.u_roof_gun] if {held('ammo_rifle')} run return run function wl:car/load_gun
    scoreboard players set #sat {V} 0
    """ + lines(lambda i: f"execute if score #sat {V} matches 0 as @e[{ME},tag=wl.seat{i},distance=..6,limit=1] run function wl:car/sit", range(6)) + f"""
    execute if score #sat {V} matches 0 run return run title @a[tag=wl.who] actionbar {T("Every seat is taken", "yellow")}
    tag @s add wl.awake
    playsound minecraft:block.iron_door.close block @a ~ ~ ~ .6 1.2
    """)
    fn("car/sit", f"""
    scoreboard players set #taken {V} 0
    execute on passengers run scoreboard players set #taken {V} 1
    execute if score #taken {V} matches 1 run return 0
    execute store success score #sat {V} run ride @a[tag=wl.who,limit=1] mount @s
    execute if score #sat {V} matches 1 run tag @a[tag=wl.who] add wl.ride
    execute if score #sat {V} matches 1 if entity @e[type=minecraft:pig,{ME},tag=wl.ev,distance=..8] run tag @a[tag=wl.who] add wl.hush
    execute if score #sat {V} matches 1 if entity @s[tag=wl.seat0] run function wl:car/hint
    execute if score #sat {V} matches 1 run scoreboard players set @a[tag=wl.who] wl.hint 50
    execute if score #sat {V} matches 1 run function wl:car/zoom
    """)
    # the view from behind starts outside of the body
    fn("car/zoom", f"attribute @a[tag=wl.who,limit=1] minecraft:camera_distance modifier remove wl:ride\n" + lines(lambda k: f"execute if entity @e[type=minecraft:pig,{ME},tag=wl.t_{k},distance=..8] run attribute @a[tag=wl.who,limit=1] minecraft:camera_distance modifier add wl:ride {CARS[k]['zoom']} add_value", [k for k in CARS if "zoom" in CARS[k]]))
    fn("car/hint", f"""
    execute if entity @e[type=minecraft:pig,{ME},tag=wl.heli,distance=..8] run return run title @a[tag=wl.who] actionbar {T("Space up, Ctrl down, W to fly where you look, S back, sneak to jump out", "yellow")}
    execute if entity @e[type=minecraft:pig,{ME},tag=wl.plane,distance=..8] run return run title @a[tag=wl.who] actionbar {T("Hold W, then Space to take off. Space up, Ctrl down, it flies where you look, S slows down", "yellow")}
    title @a[tag=wl.who] actionbar {T("W and S to drive, steer by looking or with A and D, sneak to get out", "yellow")}
    """)
    # the electric ones: found broken, repaired with one tap by whoever has everything
    want = lambda k: ", ".join(f"{n}x {name(i)}" for i, n in C.NEEDS[k].items())
    fn("car/revive", lines(lambda k: f"execute if entity @s[tag=wl.t_{k}] run function wl:car/revive_{k}", C.ELECTRIC))
    for k in C.ELECTRIC: fn(f"car/revive_{k}", f"""
        scoreboard players set #ok {V} 1
        """ + lines(lambda i, n: f"execute store result score #n {V} run clear @a[tag=wl.who,limit=1] {pred(i)} 0\nexecute if score #n {V} matches ..{n - 1} run scoreboard players set #ok {V} 0", C.NEEDS[k].items()) + f"""
        execute if entity @a[tag=wl.who,gamemode=creative] run scoreboard players set #ok {V} 1
        execute if score #ok {V} matches 0 run return run title @a[tag=wl.who] actionbar {T(f"Broken. To repair it, bring {want(k)}, then tap it", "yellow")}
        """ + lines(lambda i, n: f"clear @a[tag=wl.who,gamemode=!creative] {pred(i)} {n}", C.NEEDS[k].items()) + f"""
        tag @s remove wl.broken
        scoreboard players set @s wl.hp {int(CARS[k]['hp'] * C.BROKEN['after'])}
        scoreboard players set @s wl.fuel {int(CARS[k]['can'] * C.BROKEN['charge'] * FUEL)}
        scoreboard players set #xp {V} {C.BROKEN['xp']}
        execute as @a[tag=wl.who,limit=1] run function wl:skill/gain_mechanics
        particle minecraft:electric_spark ~ ~1 ~ .6 .4 .6 .1 20
        playsound minecraft:block.anvil.use block @a ~ ~ ~ .8 1.1
        playsound minecraft:block.beacon.activate block @a ~ ~ ~ .7 1.6
        title @a[tag=wl.who] actionbar {T("It runs again! Tap it to get in", "green")}
        """)
    fn("car/battery", f"""
    scoreboard players operation #a {V} = #tank {V}
    scoreboard players set #k {V} {round(1 / C.CHARGE)}
    scoreboard players operation #a {V} /= #k {V}
    scoreboard players operation #b {V} = #tank {V}
    scoreboard players operation #b {V} -= #a {V}
    execute if score @s wl.fuel > #b {V} run return run title @a[tag=wl.who] actionbar {T("The battery is full", "yellow")}
    scoreboard players operation @s wl.fuel += #a {V}
    clear @a[tag=wl.who,gamemode=!creative] {pred('battery')} 1
    playsound minecraft:block.beacon.activate block @a ~ ~ ~ .6 1.8
    function wl:car/tell
    """)
    fn("car/fill", f"""
    execute if entity @s[tag=wl.ev] run return run title @a[tag=wl.who] actionbar {T("It runs on electricity. Park it at a Charging Station", "yellow")}
    scoreboard players operation #a {V} = #tank {V}
    scoreboard players operation #a {V} -= @s wl.fuel
    scoreboard players operation #a {V} += #a {V}
    execute if score #a {V} < #can {V} run return run title @a[tag=wl.who] actionbar {T("The tank is full", "yellow")}
    scoreboard players operation @s wl.fuel += #can {V}
    execute if score @s wl.fuel > #tank {V} run scoreboard players operation @s wl.fuel = #tank {V}
    clear @a[tag=wl.who,gamemode=!creative] {pred('fuel_can')} 1
    execute as @a[tag=wl.who,gamemode=!creative] at @s run give @s {arg('empty_can')}
    playsound minecraft:item.bucket.empty block @a ~ ~ ~ 1 .8
    function wl:car/tell
    """)
    for k, n in FIX.items():
        fn(f"car/fix_{k}", f"""
        execute if score @s wl.hp >= #full {V} run return run title @a[tag=wl.who] actionbar {T("Nothing to repair", "yellow")}
        execute if score @s wl.hp matches ..0 run scoreboard players set @s wl.hp 0
        scoreboard players operation #was {V} = @s wl.hp
        scoreboard players set #n {V} {n}
        scoreboard players set #lv {V} 0
        execute as @a[tag=wl.who,limit=1] run scoreboard players operation #lv {V} = @s wl.mechanics
        {scale("#n", "fix", 1, "#lv " + V)}
        scoreboard players operation @s wl.hp += #n {V}
        execute if score @s wl.hp > #full {V} run scoreboard players operation @s wl.hp = #full {V}
        clear @a[tag=wl.who,gamemode=!creative] {pred(k)} 1
        scoreboard players operation #xp {V} = @s wl.hp
        scoreboard players operation #xp {V} -= #was {V}
        scoreboard players operation #xp {V} /= #{XP['fix']} {V}
        execute as @a[tag=wl.who,limit=1] run function wl:skill/gain_mechanics
        playsound minecraft:block.anvil.use block @a ~ ~ ~ .6 1.3
        function wl:car/tell
        """)
    # ------------------------------------------------------------ upgrades
    shout = lambda text, col="yellow": f"title @a[tag=wl.who] actionbar {T(text, col)}"
    for u, q in UPS.items():
        fn(f"car/fit_{u}", lines(lambda k: f"execute if entity @s[tag=wl.t_{k}] run return run {shout(q['name'] + ' does not fit the ' + CARS[k]['name'])}", [k for k in CARS if k not in q["fits"]]) + f"""
        execute if entity @s[tag=wl.u_{u}] run return run {shout("It already has that")}
        tag @s add wl.u_{u}
        clear @a[tag=wl.who,gamemode=!creative] {pred(u)} 1
        {dict(armor_plates="function wl:car/plate_up", nitro="scoreboard players set @s wl.nit 0", roof_gun="function wl:car/gun_up").get(u, "")}
        function wl:car/dress
        tag @s add wl.awake
        playsound minecraft:block.anvil.use block @a ~ ~ ~ .8 .9
        {shout(q['name'] + " fitted", "green")}
        """)
    fn("car/plate_up", f"{times('#full', C.PLATES)}execute if score @s wl.hp matches ..-1 run scoreboard players set @s wl.hp 0\nscoreboard players operation @s wl.hp += #full {V}")
    fn("car/gun_up", "scoreboard players set @s wl.rounds 0\n" + lines(lambda k: f"execute if entity @s[tag=wl.t_{k}] run {roof_part(k)}", roofs) + "\n" + own)
    # what everybody sees: the body has a switch for each upgrade
    fn("car/dress", "data modify storage wl:car u set value [0b,0b,0b,0b]\n" + lines(lambda i, u: f"execute if entity @s[tag=wl.u_{u}] run data modify storage wl:car u[{i}] set value 1b", list(enumerate(UPS))) + f"""
    data modify entity @e[{ME},tag=wl.body,distance=..12,limit=1] item.components."minecraft:custom_model_data" set value {{flags:[0b,0b,0b,0b]}}
    data modify entity @e[{ME},tag=wl.body,distance=..12,limit=1] item.components."minecraft:custom_model_data".flags set from storage wl:car u
    """)
    fn("car/load_gun", f"""
    scoreboard players add @s wl.rounds 0
    execute store result score #n {V} run clear @a[tag=wl.who,limit=1] {pred('ammo_rifle')} 0
    scoreboard players set #a {V} {C.ROOF['rounds']}
    scoreboard players operation #a {V} -= @s wl.rounds
    scoreboard players operation #n {V} < #a {V}
    scoreboard players set #a {V} 64
    scoreboard players operation #n {V} < #a {V}
    execute if score #n {V} matches ..0 run return run {shout("The gun is full")}
    execute store result storage wl:car g.n int 1 run scoreboard players get #n {V}
    function wl:car/load_take with storage wl:car g
    scoreboard players operation @s wl.rounds += #n {V}
    playsound wl:reload_end block @a ~ ~ ~
    function wl:car/tell
    """)
    fn("car/load_take", f"$clear @a[tag=wl.who,limit=1] {pred('ammo_rifle')} $(n)")
    # the gun on the roof picks its own targets, like a turret
    fn("car/gun", f"""
    scoreboard players set #shot {V} 0
    execute if score #in {V} matches 1.. if score @s wl.hp matches 1.. if score @s wl.rounds matches 1.. at @e[{ME},tag=wl.roof,distance=..12,limit=1] positioned ~ ~.35 ~ as @e[type=#wl:hostile,tag=!wl.pet,tag=!wl.tread,distance=..{C.ROOF['range']},sort=nearest,limit=6] facing entity @s eyes run function wl:car/gun_aim
    execute if score #shot {V} matches 0 run return run tag @e[{ME},tag=wl.roof,distance=..12] remove wl.aimed
    scoreboard players remove @s wl.rounds 1
    tag @e[{ME},tag=wl.roof,distance=..12] add wl.aimed
    execute as @e[{ME},tag=wl.roof,distance=..12,limit=1] at @s run rotate @s facing entity @e[tag=wl.tgt,limit=1] eyes
    playsound wl:turret block @a ~ ~ ~ 2
    execute as @e[tag=wl.tgt,limit=1] at @s run particle minecraft:damage_indicator ~ ~1.2 ~ .1 .1 .1 .1 2
    damage @e[tag=wl.tgt,limit=1] {C.ROOF['damage']} wl:bullet
    tag @e[tag=wl.tgt] remove wl.tgt
    """)
    fn("car/gun_aim", f"execute if score #shot {V} matches 1 run return 0\nexecute unless data entity @s {{DeathTime:0s}} run return 0\nscoreboard players set #blocked {V} 0\nexecute if entity @s[tag=wl.riot] run function wl:mob/shield_gun\nexecute if score #blocked {V} matches 1 run return 0\nscoreboard players set #left {V} {C.ROOF['range'] * 2 + 2}\nfunction wl:dev/los")
    fn("car/tell", f"""
    scoreboard players operation #a {V} = #tank {V}
    scoreboard players operation #a {V} /= #100 {V}
    scoreboard players operation #f {V} = @s wl.fuel
    scoreboard players operation #f {V} /= #a {V}
    execute store result storage wl:car h.f int 1 run scoreboard players get #f {V}
    scoreboard players operation #h {V} = @s wl.hp
    scoreboard players operation #h {V} *= #100 {V}
    scoreboard players operation #h {V} /= #full {V}
    execute store result storage wl:car h.h int 1 run scoreboard players get #h {V}
    function wl:car/what_fuel
    function wl:car/gun_text
    function wl:car/tell_show with storage wl:car h
    """)
    fn("car/tell_show", '$title @a[tag=wl.who] actionbar [{text:"$(ft) ",color:"gray"},{text:"$(f)%",color:"white"},{text:"    Health ",color:"gray"},{text:"$(h)%",color:"white"},{text:"$(gt)",color:"gray"},{text:"$(gn)",color:"$(gc)"}]')
    # sneak and punch: back into the bag, with its fuel and damage
    fn("car/punched", who("attacker") + f"data remove entity @s attack\nexecute if entity @a[tag=wl.who,tag=!wl.ride] as {HULL},{ME},distance=..6,limit=1] at @s run function wl:car/pack" + done)
    fn("car/pack", f"""
    execute unless entity @a[tag=wl.who,predicate=wl:sneaking] run return run title @a[tag=wl.who] actionbar {T("Sneak and punch to pick it up", "yellow")}
    scoreboard players set #taken {V} 0
    execute as @e[{ME},tag=wl.seat,distance=..4] on passengers run scoreboard players set #taken {V} 1
    execute if score #taken {V} matches 1 run return run title @a[tag=wl.who] actionbar {T("Someone is still in it", "yellow")}
    execute as @e[{ME},tag=wl.trunk,distance=..4] if data entity @s Items[0] run scoreboard players set #taken {V} 1
    execute if score #taken {V} matches 1 run return run title @a[tag=wl.who] actionbar {T("Empty the trunk first", "yellow")}
    """ + lines(lambda k: f"execute if entity @s[tag=wl.t_{k}] run summon minecraft:item ~ ~.6 ~ {{Tags:[\"wl.packed\"],PickupDelay:5,Item:{J(stack(k))}}}", CARS) + f"""
    execute if score @s wl.hp matches ..0 run scoreboard players set @s wl.hp 0
    execute store result entity @e[type=minecraft:item,tag=wl.packed,distance=..2,limit=1] Item.components."minecraft:entity_data".data.hp int 1 run scoreboard players get @s wl.hp
    execute store result entity @e[type=minecraft:item,tag=wl.packed,distance=..2,limit=1] Item.components."minecraft:entity_data".data.fuel int 1 run scoreboard players get @s wl.fuel
    execute if entity @s[tag=wl.broken] run data modify entity @e[type=minecraft:item,tag=wl.packed,distance=..2,limit=1] Item.components."minecraft:entity_data".data.broken set value 1b
    execute if entity @s[tag=wl.broken] run data modify entity @e[type=minecraft:item,tag=wl.packed,distance=..2,limit=1] Item.components."minecraft:lore" append value {J({'text': 'Broken', 'color': 'red', 'italic': False})}
    """ + lines(lambda u, q: f"execute if entity @s[tag=wl.u_{u}] run data modify entity @e[type=minecraft:item,tag=wl.packed,distance=..2,limit=1] Item.components.\"minecraft:entity_data\".data.ups.{u} set value 1b\nexecute if entity @s[tag=wl.u_{u}] run data modify entity @e[type=minecraft:item,tag=wl.packed,distance=..2,limit=1] Item.components.\"minecraft:lore\" append value {J({'text': q['name'], 'color': 'aqua', 'italic': False})}", list(UPS.items())) + f"""
    execute if entity @s[tag=wl.u_roof_gun] store result entity @e[type=minecraft:item,tag=wl.packed,distance=..2,limit=1] Item.components."minecraft:entity_data".data.rounds int 1 run scoreboard players get @s wl.rounds
    tag @e[type=minecraft:item,tag=wl.packed,distance=..2] remove wl.packed
    playsound minecraft:block.anvil.break block @a ~ ~ ~ .5 1.2
    kill @e[{ME},tag=!wl.car,distance=..12]
    # a dying pig takes a second to go, so it does that out of sight
    tag @s remove wl.me
    tag @s remove wl.carpart
    tag @s remove wl.awake
    tag @s remove wl.car
    tp @s ~ -1000 ~
    kill @s
    """)

    # ------------------------------------------------------------ riders
    fn("car/rider", f"""
    scoreboard players set #in {V} 0
    execute on vehicle if entity @s[tag=wl.seat] run scoreboard players set #in {V} 1
    execute if score #in {V} matches 0 run function wl:car/left
    """)
    fn("car/left", f"tag @s remove wl.ride\ntag @s remove wl.hush\nattribute @s minecraft:camera_distance modifier remove wl:ride\nexecute if entity @s[gamemode=spectator] run return 0\nscoreboard players set #out {V} 0\ntag @s add wl.who\nexecute at @e[type=minecraft:item_display,tag=wl.body,distance=..5,limit=1,sort=nearest] run function wl:car/way_out\nexecute if score #out {V} matches 0 if entity @e[type=minecraft:pig,tag=wl.up,distance=..7] run function wl:car/chute\ntag @s remove wl.who")
    fn("car/chute", f"tag @s add wl.chute\neffect give @s minecraft:slow_falling {F['chute'] // 20} 0 true\nplaysound minecraft:item.armor.equip_elytra player @a ~ ~ ~ 1 .8\ntitle @s actionbar {T('Parachute out', 'yellow')}")
    fn("car/landed", "tag @s remove wl.chute\neffect clear @s minecraft:slow_falling")
    spots = [(x, y, z) for x, z in ((1.8, .2), (-1.8, .2), (1.8, -1.2), (-1.8, -1.2), (0, -2.9), (0, 2.9)) for y in (.1, 1.1, -.9)]
    fn("car/way_out", lines(lambda x, y, z: f"execute if score #out {V} matches 0 positioned ^{x} ^{y} ^{z} if block ~ ~ ~ #wl:walk_through if block ~ ~1 ~ #wl:walk_through unless block ~ ~-1 ~ #wl:walk_through run function wl:car/step_out", spots))
    fn("car/step_out", f"scoreboard players set #out {V} 1\ntp @s ~ ~ ~")
    fn("car/rejoin", "# whoever left the game in a car took their seat with them. The car has a new one by now\nscoreboard players set @s wl.quit 0\nscoreboard players set #up " + V + " 0\nexecute on vehicle if entity @s[tag=wl.seat] run scoreboard players set #up " + V + " 1\nexecute on vehicle if entity @s[tag=wl.seat] run kill @s\nride @s dismount\nattribute @s minecraft:camera_distance modifier remove wl:ride\ntag @s remove wl.ride\ntag @s remove wl.hush\n# up in the air? Then with a parachute\nexecute if score #up " + V + " matches 1 unless entity @s[gamemode=spectator] at @s if block ~ ~-1 ~ #wl:walk_through if block ~ ~-2 ~ #wl:walk_through if block ~ ~-3 ~ #wl:walk_through run function wl:car/chute")

    # ------------------------------------------------------------ twice a second, every car near a player
    fn("car/half", f"execute as {HULL}] at @s if entity @a[distance=..32] run function wl:car/check")
    fn("car/check", f"""
    # only the electric ones are found broken. Before 0.9.1 armored trucks were too, and nothing could repair them
    tag @s[tag=wl.broken,tag=!wl.ev] remove wl.broken
    scoreboard players operation #id {V} = @s wl.id
    function wl:car/mine
    # the click box is only there while someone stands outside, so riders can shoot past it
    scoreboard players set #out {V} 0
    execute if entity @a[distance=..8,tag=!wl.ride] run scoreboard players set #out {V} 1
    execute if score #out {V} matches 0 as @e[{ME},tag=wl.carbox,distance=..12] unless data entity @s {{height:0f}} run data merge entity @s {{width:0f,height:0f}}
    """ + lines(lambda k, d: f"execute if score #out {V} matches 1 if entity @s[tag=wl.t_{k}] as @e[{ME},tag=wl.carbox,distance=..12] if data entity @s {{height:0f}} run data merge entity @s {{width:{d['box'][0]}f,height:{d['box'][1]}f}}", kinds) + f"""
    execute unless entity @e[{ME},tag=wl.body,distance=..0.1] run tag @s add wl.awake
    # zombies pull a car with people in it apart, unless it is on the move
    scoreboard players set #in {V} 0
    execute as @e[{ME},tag=wl.seat,distance=..12] on passengers run scoreboard players add #in {V} 1
    execute if score #in {V} matches 1.. run effect give @a[tag=wl.ride,distance=..4] minecraft:resistance 2 1 true
    execute if score #in {V} matches 1.. if score @s wl.spd matches -199..199 if score @s wl.hp matches 1.. run function wl:car/mobbed
    execute if entity @s[tag=wl.u_roof_gun] run function wl:car/gun
    execute if score @s wl.hp matches ..0 unless entity @s[tag=wl.dead] run function wl:car/break
    execute if score @s wl.hp matches 1.. run tag @s remove wl.dead
    execute if score @s wl.hp matches 1.. run tag @s remove wl.boomed
    execute if entity @s[tag=wl.broken] run particle minecraft:smoke ~ ~1 ~ .4 .2 .4 .01 3
    execute if score @s wl.hp matches ..0 run particle minecraft:campfire_cosy_smoke ~ ~1.2 ~ .3 .1 .3 .01 1
    """ + lines(lambda k, d: f"execute if entity @s[tag=wl.t_{k}] run function wl:car/seats_{k}", kinds) + "\n" + DONE)
    fn("car/mobbed", f"""
    scoreboard players set #a {V} 0
    execute as @e[type=#wl:diggers,distance=..2.6] run scoreboard players operation #a {V} += @s wl.dig
    execute if score #a {V} matches 0 run return 0
    scoreboard players operation @s wl.hp -= #a {V}
    playsound minecraft:entity.zombie.attack_iron_door hostile @a ~ ~ ~ .6 1
    """)
    fn("car/break", "tag @s add wl.dead\nscoreboard players set @s wl.hp 0\nplaysound wl:crash block @a ~ ~ ~ 1.5 .7\nparticle minecraft:explosion ~ ~1 ~ .6 .3 .6 0 4")
    for k, d in kinds:
        fn(f"car/seats_{k}", f"scoreboard players set #miss {V} 0\n" + lines(lambda i: f"execute unless entity @e[{ME},tag=wl.seat{i},distance=..12] run scoreboard players set #miss {V} 1", range(len(d["seats"]))) + f"\nexecute if score #miss {V} matches 0 run return run scoreboard players set @s wl.age 0\nscoreboard players add @s wl.age 1\nexecute if score @s wl.age matches ..3 run return 0\n"
            + lines(lambda i: f"execute unless entity @e[{ME},tag=wl.seat{i},distance=..12] run {seat_make(i)}", range(len(d["seats"]))) + "\n" + own + "tag @s add wl.awake")
    fn("kit_cars", "# testing: every car, fuel and repairs\n" + lines(lambda k, n: f"give @s {arg(k)} {n}", {**{k: 1 for k in LAND}, **C.KIT}.items()))
    fn("kit_upgrades", "# testing: car upgrades, enough for every car\n" + lines(lambda k, n: f"give @s {arg(k)} {n}", C.KIT_UP.items()))
    fn("kit_air", "# testing: every aircraft, fuel and repairs\n" + lines(lambda k, n: f"give @s {arg(k)} {n}", {**{k: 1 for k in AIR}, **C.KIT}.items()))
    w(DP, "data/wl/damage_type/wreck.json", {"message_id": "wl.wreck", "scaling": "never", "exhaustion": 0.1})
    w(DP, "data/wl/damage_type/ram.json", {"message_id": "wl.ram", "scaling": "never", "exhaustion": 0.1})

    # ------------------------------------------------------------ resource pack: half size models, shown at double size, because a model can't be longer than 3 blocks
    w(RP, "assets/wl/textures/block/blades.png", C.spinning()); w(RP, "assets/wl/textures/block/propeller.png", C.spinning(True))
    for n in ("blades", "propeller"): w(RP, f"assets/wl/textures/block/{n}.png.mcmeta", {"animation": {"frametime": 1}})
    for k, d in kinds:
        im, at = C.paint(k); w(RP, f"assets/wl/textures/block/{k}.png", im); els = []; g = d["grow"]; sheet = C.SHEET[k]; spot = lambda p: [round(p[0] / g + 8, 3), round(p[1] / g, 3), round(p[2] / g + 8, 3)]
        for (a, b, _), uv in zip(C.ALL[k], at): els.append({"from": spot(a), "to": spot(b), "faces": {f: {"texture": "#t", "uv": [round(q * 16 / sheet, 4) for q in (u, v, u + ww, v + h)]} for f, (u, v, ww, h) in uv.items()}})
        size = max(max(e["to"][i] for e in els) - min(e["from"][i] for e in els) for i in range(3)); gs = round(.46 * min(1, 34 / size), 3)
        show = {"gui": {"rotation": [25, 135, 0], "scale": [gs] * 3, "translation": [0, 1, 0]}, "ground": {"scale": [.4] * 3}, "fixed": {"scale": [.6] * 3}, **{h + "_" + s: {"rotation": [15, 135, 0], "scale": [.16] * 3, "translation": [0, 2.5, 0]} for h in ("firstperson", "thirdperson") for s in ("righthand", "lefthand")}}
        todo = {k: els}
        if k in AIR:                                         # with the engine on, the blades are a picture that turns
            disc = []
            for axis, m, n, _ in C.BLADES[k]:
                a, b = [[m[i] + (0 if "xyz"[i] == axis else s * n) for i in range(3)] for s in (-1, 1)]
                disc.append({"from": spot(a), "to": spot(b), "faces": {f: {"texture": "#p" if axis == "z" else "#b", "uv": [0, 0, 16, 16]} for f in dict(x=("east", "west"), y=("up", "down"), z=("north", "south"))[axis]}})
            todo[k + "_on"] = els[:-sum(1 if b[0] == "z" else 2 for b in C.BLADES[k])] + disc
        for n, e in todo.items():
            assert all(-16 <= q <= 32 for x in e for q in x["from"] + x["to"]), n
            w(RP, f"assets/wl/models/block/{n}.json", {"parent": "minecraft:block/block", "textures": {"particle": f"wl:block/{k}", "t": f"wl:block/{k}", **({"b": "wl:block/blades", "p": "wl:block/propeller"} if n != k else {})}, "display": show, "elements": e}); w(RP, f"assets/wl/items/{n}.json", {"model": {"type": "minecraft:model", "model": f"wl:block/{n}"}})
        if k in LAND:                                        # upgrades: parts of the same model that are switched on by the item
            im, at = C.paint(k, C.MORE[k]); w(RP, f"assets/wl/textures/block/{k}_more.png", im); at = iter(at); parts = {}
            for part_, m, boxes in C.extras(k):
                move = lambda p: spot([p[i] - m[i] for i in range(3)])
                parts[part_] = [{"from": move(a), "to": move(b), "faces": {f: {"texture": "#t", "uv": [round(q * 16 / sheet, 4) for q in (u, v, u + ww, v + h)]} for f, (u, v, ww, h) in next(at).items()}} for a, b, _ in boxes]
            for n, e in parts.items():
                assert all(-16 <= q <= 32 for x in e for q in x["from"] + x["to"]), (k, n)
                w(RP, f"assets/wl/models/block/{k}_{n}.json", {"textures": {"particle": f"wl:block/{k}_more", "t": f"wl:block/{k}_more"}, "elements": e})
            if "gun" in parts: w(RP, f"assets/wl/items/{k}_gun.json", {"model": {"type": "minecraft:model", "model": f"wl:block/{k}_gun"}})
            w(RP, f"assets/wl/items/{k}.json", {"model": {"type": "minecraft:composite", "models": [{"type": "minecraft:model", "model": f"wl:block/{k}"}] + [{"type": "minecraft:condition", "property": "minecraft:custom_model_data", "index": i, "on_true": {"type": "minecraft:model", "model": f"wl:block/{k}_{n}"}, "on_false": {"type": "minecraft:empty"}} for i, n in enumerate(("ram", "plates", "nitro", "mount")) if n in parts]}})
            if k in C.DRILLS:                                # the drill at rest is part of the car, and three more pictures of it turn it
                c = len(C.cone(*C.CONE)); mid = [round(q, 3) for q in spot((0, *C.CONE))]; j = json.load(open(os.path.join(RP, f"assets/wl/items/{k}.json")))
                for i in (1, 2, 3):
                    e = els[:-c] + [{**x, "rotation": {"origin": mid, "axis": "z", "angle": (22.5, 45, -22.5)[i - 1]}} for x in els[-c:]]
                    w(RP, f"assets/wl/models/block/{k}_d{i}.json", {"parent": "minecraft:block/block", "textures": {"particle": f"wl:block/{k}", "t": f"wl:block/{k}"}, "elements": e}); q = json.loads(json.dumps(j)); q["model"]["models"][0]["model"] = f"wl:block/{k}_d{i}"; w(RP, f"assets/wl/items/{k}_d{i}.json", q)
        w(RP, f"assets/wl/items/{k}_item.json", {"model": {"type": "minecraft:model", "model": f"wl:block/{k}"}})
    import guns
    guns.write_sounds(os.path.join(RP, "assets/wl/sounds"), C.sounds())
    label = dict(whine="Electric motor hums", heli="Helicopter flies", prop="Plane flies", boom="Aircraft explodes", engine="Engine runs", crash="Car crashes", ram="Car hits something")
    p = os.path.join(RP, "assets/wl/sounds.json"); s = json.load(open(p)); s.update({k: {"subtitle": f"subtitles.wl.{k}", "sounds": [f"wl:{k}"]} for k in label}); w(RP, "assets/wl/sounds.json", s)
    p = os.path.join(RP, "assets/wl/lang/en_us.json"); s = json.load(open(p)); s.update({f"subtitles.wl.{k}": v for k, v in label.items()}); s["death.attack.wl.wreck"] = s["death.attack.wl.wreck.player"] = "%1$s went down with their aircraft"; s["death.attack.wl.ram"] = "%1$s was run over"; s["death.attack.wl.ram.player"] = "%1$s was run over by %2$s"; w(RP, "assets/wl/lang/en_us.json", s)
