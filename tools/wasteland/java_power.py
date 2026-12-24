"""Java side of power.py. A machine is a real block under an item_display (like the other devices) with a click box around it. Each cable is four
stretched pieces, a marker at both ends that knows where the other end is, and markers along the way that zombies can bite."""
import power as P, undead as U
from power import MACHINES
V = "wl.v"
M = "@e[type=minecraft:item_display,tag=wl.m"            # a machine that is part of the electricity. Close the bracket after it
WHO = "@a[tag=wl.who,limit=1]"

def build(B):
    w, fn, T, J, DP, RP, arg, stack, NS = (B[k] for k in ("w", "fn", "T", "J", "DP", "RP", "arg", "stack", "NS")); pred = B["pred"]; BENCH_ID = B["BENCH_ID"]
    lines = lambda f, l: "\n".join(f(x) for x in l)
    bar = lambda text, col: f"title @a[tag=wl.who] actionbar {T(text, col)}"
    sound = lambda s, vol, pitch: f"playsound minecraft:{s} block @a ~ ~ ~ {vol} {pitch}"
    num = lambda n: f'{{score:{{name:"{n}",objective:"{V}"}},color:"white"}}'
    drop = lambda k: f"summon minecraft:item ~ ~ ~ {{PickupDelay:5,Item:{J(stack(k))}}}"
    held = lambda k: f"if items entity {WHO} weapon.mainhand " + (f'{BENCH_ID}[minecraft:custom_data~{{{NS}:"{k}"}}]' if k in MACHINES else pred(k))
    pay = lambda k: f"clear @a[tag=wl.who,gamemode=!creative] {pred(k)} 1"
    users = {k: d["power"]["use"] for k, d in MACHINES.items() if d["power"]["use"]} | {"turret": P.TURRET["use"]}
    hooks = {k: d["power"]["hook"] for k, d in MACHINES.items()} | {"turret": P.TURRET["hook"]}

    # ------------------------------------------------------------ tick
    fn("power/load", lines(lambda o: f"scoreboard objectives add wl.{o} dummy", ("id", "net", "to", "from", "tank", "store", "zap", "bites")) + f"\nscoreboard players set #dirty {V} 1\nscoreboard players set #was {V} -1\nscoreboard players set #20 {V} 20\nscoreboard players set #100 {V} 100\nscoreboard players set #60 {V} 60")
    fn("power/tick", f"""
    scoreboard players add #pw {V} 1
    execute if score #pw {V} matches 20.. run scoreboard players set #pw {V} 0
    execute if score #pw {V} matches 8 run function wl:power/look
    execute unless score #machines {V} matches 1.. run return 0
    scoreboard players operation #odd {V} = #pw {V}
    scoreboard players set #2 {V} 2
    scoreboard players operation #odd {V} %= #2 {V}
    execute if score #odd {V} matches 0 at @a as @e[type=minecraft:interaction,tag=wl.tap,distance=..7] at @s run function wl:power/click
    execute if score #pw {V} matches 8 run function wl:power/second
    execute if score #pw {V} matches 2 run function wl:power/hands
    execute if score #pw {V} matches 7 run function wl:power/hands
    execute if score #pw {V} matches 12 run function wl:power/hands
    execute if score #pw {V} matches 17 run function wl:power/hands
    """)
    fn("power/look", f"""
    # turrets count too, or nobody could connect the first one
    execute store result score #machines {V} if entity @e[type=minecraft:item_display,tag=wl.dev,tag=!wl.d_spikes,tag=!wl.d_wire,tag=!wl.d_mine,tag=!wl.d_barricade_wood,tag=!wl.d_barricade_steel]
    execute store result score #m {V} if entity {M}]
    execute unless score #m {V} = #was {V} run scoreboard players set #dirty {V} 1
    scoreboard players operation #was {V} = #m {V}
    """)
    # a turret opens like a barrel, so it only gets a click box while somebody near it holds a cable
    fn("power/hands", f"""
    execute as @a if items entity @s weapon.mainhand {pred('cable')} at @s as @e[type=minecraft:item_display,tag=wl.d_turret,distance=..8] at @s positioned ~ ~-.51 ~ unless entity @e[type=minecraft:interaction,tag=wl.tap,distance=..0.3] run summon minecraft:interaction ~ ~ ~ {{width:1.02f,height:1.6f,response:true,Tags:["wl.tap","wl.lent"]}}
    execute as @e[type=minecraft:interaction,tag=wl.lent] at @s run function wl:power/lent
    """)
    fn("power/lent", f"""
    scoreboard players set #near {V} 0
    execute as @a[distance=..9] if items entity @s weapon.mainhand {pred('cable')} run scoreboard players set #near {V} 1
    execute positioned ~ ~.5 ~ unless entity @e[type=minecraft:item_display,tag=wl.d_turret,distance=..0.4] run scoreboard players set #near {V} 0
    execute if score #near {V} matches 0 run kill @s
    """)

    # ------------------------------------------------------------ clicks. The box stands on the floor of the block, the machine is its middle
    fn("power/click", f"""
    execute if data entity @s interaction run return run function wl:power/tapped
    execute if data entity @s attack run function wl:power/punched
    """)
    machine = "execute positioned ~ ~.51 ~ as @e[type=minecraft:item_display,tag=wl.dev,distance=..0.45,limit=1,sort=nearest] at @s run function wl:power/"
    fn("power/tapped", f"""
    execute on target run tag @s add wl.who
    data remove entity @s interaction
    {machine}use
    tag @a[tag=wl.who] remove wl.who
    """)
    fn("power/punched", f"""
    execute on attacker run tag @s add wl.who
    data remove entity @s attack
    execute unless entity @s[tag=wl.lent] if entity @a[tag=wl.who,predicate=wl:sneaking] run {machine}pick
    execute unless entity @s[tag=wl.lent] unless entity @a[tag=wl.who,predicate=wl:sneaking] run {bar("Sneak and punch to pick it up", "yellow")}
    tag @a[tag=wl.who] remove wl.who
    """)
    fn("power/pick", "setblock ~ ~ ~ minecraft:air\n" + lines(lambda k: f"execute if entity @s[tag=wl.d_{k}] run return run function wl:dev/mined_{k}", MACHINES))
    fn("power/use", f"""
    execute {held('cable')} run return run function wl:power/cable
    execute if entity @s[tag=wl.d_turret] run return 0
    execute {held('repair_kit')} run return run function wl:power/repair
    execute if entity @s[tag=wl.d_pole] {held('pole')} run return run function wl:power/stack_pole
    execute if entity @s[tag=wl.d_fence] {held('fence')} run return run function wl:power/stack_fence
    execute if entity @s[tag=wl.d_generator] run function wl:power/generator
    execute if entity @s[tag=wl.d_switch] run function wl:power/toggle
    scoreboard players set #dirty {V} 1
    scoreboard players set #real {V} 0
    function wl:power/solve
    function wl:power/tell
    """)
    fn("power/repair", f"""
    scoreboard players set #fixed {V} 0
    function wl:dev/fix
    execute if score #fixed {V} matches 0 run return run {bar("This one is fine", "yellow")}
    {pay('repair_kit')}
    execute as {WHO} at @s run function wl:skill/repair
    {bar("Repaired", "green")}
    """)
    for k in ("pole", "fence"):
        fn(f"power/stack_{k}", f"scoreboard players set #left {V} 8\nexecute positioned ~ ~1 ~ run function wl:power/up_{k}")
        fn(f"power/up_{k}", f"""
        scoreboard players remove #left {V} 1
        execute if score #left {V} matches 1.. if entity @e[type=minecraft:item_display,tag=wl.d_{k},distance=..0.4] positioned ~ ~1 ~ run return run function wl:power/up_{k}
        execute unless block ~ ~ ~ minecraft:air run return run {bar("No room up there", "yellow")}
        clear @a[tag=wl.who,gamemode=!creative] {BENCH_ID}[minecraft:custom_data~{{{NS}:"{k}"}}] 1
        execute positioned ~ ~-.4 ~ run summon minecraft:marker ~ ~ ~ {{Tags:["wl.put","wl.k_{k}"]}}
        """)
    fn("power/toggle", f"""
    {sound("block.lever.click", ".6", "1")}
    execute if entity @s[tag=wl.on] run return run function wl:power/off
    function wl:power/on
    """)
    fn("power/generator", f"""
    execute {held('fuel_can')} run return run function wl:power/fill
    execute if entity @s[tag=!wl.on] unless score @s wl.tank matches 1.. run return 0
    function wl:power/toggle
    """)
    fn("power/fill", f"""
    execute if score @s wl.tank matches {P.TANK - P.CAN // 2 + 1}.. run return run {bar("The tank is full", "yellow")}
    scoreboard players add @s wl.tank {P.CAN}
    execute if score @s wl.tank matches {P.TANK}.. run scoreboard players set @s wl.tank {P.TANK}
    {pay('fuel_can')}
    execute as @a[tag=wl.who,gamemode=!creative] at @s run give @s {arg('empty_can')}
    {sound("item.bucket.empty", 1, .8)}
    """)
    # on and off is one tag: it runs, has power or holds a charge. The look follows
    looks = lines(lambda k: f"execute if entity @s[tag=wl.d_{k}] run function wl:dev/look_{k}", MACHINES)
    for state, was in (("on", "!"), ("off", "")):
        fn(f"power/{state}", f"execute unless entity @s[tag={was}wl.on] run return 0\ntag @s {'add' if state == 'on' else 'remove'} wl.on\n" + lines(lambda k: f"execute if entity @s[tag=wl.d_{k}] at @s run setblock ~ ~ ~ minecraft:waxed_copper_bulb[lit={'true' if state == 'on' else 'false'}]\nexecute if entity @s[tag=wl.d_{k}] run data modify entity @s brightness set value {{sky:15,block:{15 if state == 'on' else 6}}}", ("lamp", "spotlight")) + "\n" + looks)

    # ------------------------------------------------------------ a new machine, and one that is gone
    for k, d in MACHINES.items():
        q = d["power"]; turn = q["turn"]
        fn(f"power/new_{k}", f"""
        tag @s add wl.m
        scoreboard players add #next {V} 1
        scoreboard players operation @s wl.id = #next {V}
        scoreboard players operation @s wl.net = #next {V}
        scoreboard players set @s wl.tank 0
        scoreboard players set @s wl.store 0
        scoreboard players set #dirty {V} 1
        scoreboard players add #machines {V} 1
        summon minecraft:interaction ~ ~-.51 ~ {{width:{q['box'][0]}f,height:{q['box'][1]}f,response:true,Tags:["wl.tap"]}}
        """ + (f"function wl:power/face_{turn}\n" if turn else "") + ("tag @s add wl.on\n" if k in ("switch", "pole") else "") + ("execute positioned ~ ~-1 ~ as @e[type=minecraft:item_display,tag=wl.d_fence,distance=..0.4] run tag @s add wl.under\nexecute if entity @e[type=minecraft:item_display,tag=wl.under,distance=..2] run data modify entity @s Rotation set from entity @e[type=minecraft:item_display,tag=wl.under,distance=..2,limit=1] Rotation\ntag @e[type=minecraft:item_display,tag=wl.under,distance=..2] remove wl.under\n" if k == "fence" else "")
          + ("data modify entity @s brightness set value {sky:15,block:6}\n" if k in ("lamp", "spotlight") else "") + f"function wl:dev/look_{k}")
    for turn in (2, 4):
        fn(f"power/face_{turn}", f"""
        scoreboard players set #rot {V} 0
        execute store result score #rot {V} run data get entity @p[distance=..12] Rotation[0]
        scoreboard players add #rot {V} {405 + (180 if turn == 2 else 0)}
        scoreboard players set #90 {V} 90
        scoreboard players set #4 {V} 4
        scoreboard players operation #rot {V} /= #90 {V}
        scoreboard players operation #rot {V} %= #4 {V}
        """ + lines(lambda i: f"execute if score #rot {V} matches {i} run rotate @s {i * 90} 0", range(4)))
    fn("power/gone", f"""
    # run by dev/mined and dev/gone. Its cables and whole cans of fuel drop
    execute positioned ~ ~-.51 ~ run kill @e[type=minecraft:interaction,tag=wl.tap,distance=..0.3]
    execute unless entity @s[tag=wl.m] run return 0
    execute as @e[type=minecraft:marker,tag=wl.end,distance=..0.4] run function wl:power/lose
    execute if score @s wl.tank matches {P.CAN}.. run function wl:power/cans
    scoreboard players set #dirty {V} 1
    """)
    fn("power/lose", f"{drop('cable')}\nscoreboard players operation #cid {V} = @s wl.id\nfunction wl:power/cut")
    fn("power/cans", f"{drop('fuel_can')}\nscoreboard players remove @s wl.tank {P.CAN}\nexecute if score @s wl.tank matches {P.CAN}.. run function wl:power/cans")
    fn("power/cut", f"execute as @e[type=minecraft:item_display,tag=wl.cab] if score @s wl.id = #cid {V} run kill @s\nexecute as @e[type=minecraft:marker,tag=wl.cab] if score @s wl.id = #cid {V} run kill @s\nscoreboard players set #dirty {V} 1")

    # ------------------------------------------------------------ cables: tap one, tap the other. The same two again takes it down
    fn("power/cable", f"""
    execute if entity @s[tag=!wl.m] run function wl:power/join
    scoreboard players set #from {V} 0
    scoreboard players operation #from {V} = {WHO} wl.from
    execute if score #from {V} = @s wl.id run return run function wl:power/put_away
    execute as {M},distance=..64] if score @s wl.id = #from {V} run tag @s add wl.other
    execute unless entity @e[type=minecraft:item_display,tag=wl.other,distance=..64] run return run function wl:power/begin
    function wl:power/finish
    tag @e[type=minecraft:item_display,tag=wl.other] remove wl.other
    """)
    fn("power/join", f"tag @s add wl.m\nscoreboard players add #next {V} 1\nscoreboard players operation @s wl.id = #next {V}\nscoreboard players operation @s wl.net = #next {V}\nscoreboard players set @s wl.tank 0")
    fn("power/put_away", f"scoreboard players set @a[tag=wl.who] wl.from 0\n{bar('Put the cable away', 'gray')}")
    fn("power/begin", f"scoreboard players operation @a[tag=wl.who] wl.from = @s wl.id\n{sound('block.lever.click', '.6', '1.4')}\n{bar(f'Now tap what to connect it to. Up to {P.REACH} blocks away', 'yellow')}")
    fn("power/finish", f"""
    scoreboard players set #cid {V} 0
    execute as @e[type=minecraft:marker,tag=wl.end,distance=..0.4] if score @s wl.to = #from {V} run scoreboard players operation #cid {V} = @s wl.id
    execute if score #cid {V} matches 1.. run return run function wl:power/take_down
    execute unless entity @e[type=minecraft:item_display,tag=wl.other,distance=..{P.REACH}.01] run return run {bar(f"Too far. A cable reaches {P.REACH} blocks, use a pole", "red")}
    scoreboard players set @a[tag=wl.who] wl.from 0
    {pay('cable')}
    function wl:power/draw
    {sound("block.anvil.use", ".4", "1.8")}
    {bar("Connected", "green")}
    function wl:power/again
    """)
    fn("power/take_down", f"scoreboard players set @a[tag=wl.who] wl.from 0\nfunction wl:power/cut\nexecute as {WHO} at @s run give @s {arg('cable')}\n{bar('Cable taken down', 'yellow')}\nfunction wl:power/again")
    fn("power/again", f"scoreboard players set #dirty {V} 1\nscoreboard players set #real {V} 0\nfunction wl:power/solve")

    # Drawing. All numbers in thousandths of a block, from the floor of this machine. A piece is a matrix: its third column is the way it goes, the other two only have to stand across it
    hook = lambda name: lines(lambda k: f"execute if entity @s[tag=wl.d_{k}] run scoreboard players set {name} {V} {round(hooks[k] * 1000)}", hooks)
    n = P.PARTS; pos = ("x", "y", "z")
    fn("power/hook_a", hook("#ha")); fn("power/hook_b", hook("#hb"))
    diff = lines(lambda i: f"execute store result score #d{pos[i]} {V} run data get entity @e[type=minecraft:item_display,tag=wl.other,limit=1] Pos[{i}] 1\nexecute store result score #o {V} run data get entity @s Pos[{i}] 1\nscoreboard players operation #d{pos[i]} {V} -= #o {V}\nscoreboard players operation #d{pos[i]} {V} *= #1000 {V}\nscoreboard players operation #a{pos[i]} {V} = #d{pos[i]} {V}\nexecute if score #a{pos[i]} {V} matches ..-1 run scoreboard players operation #a{pos[i]} {V} *= #-1 {V}", range(3))
    def piece(i):
        put = lambda key, s: f"execute store result storage wl:pw p.{key} double 0.001 run scoreboard players get {s} {V}"
        def mix(out, terms):                       # out = sum of score * a / b
            r = [f"scoreboard players set {out} {V} 0"]
            for s, a, b in terms: r += [f"scoreboard players set #k {V} {a}", f"scoreboard players operation #t {V} = {s} {V}", f"scoreboard players operation #t {V} *= #k {V}", f"scoreboard players set #k {V} {b}", f"scoreboard players operation #t {V} /= #k {V}", f"scoreboard players operation {out} {V} += #t {V}"]
            return "\n".join(r)
        two = [mix("#vx", [("#dx", 1, n)]), mix("#vz", [("#dz", 1, n)]), mix("#vy", [("#dy", 1, n), ("#sag", round(P.SLOPE[i] * 1000), 1000)]),
               mix("#mx", [("#dx", 2 * i + 1, 2 * n)]), mix("#mz", [("#dz", 2 * i + 1, 2 * n)]), mix("#my", [("#dy", 2 * i + 1, 2 * n), ("#sag", -round(P.DROP[i] * 1000), 1000)]), f"scoreboard players operation #my {V} += #ha {V}"]
        out = two + [put(k, "#" + k) for k in ("vx", "vy", "vz", "mx", "my", "mz")] + ["execute positioned ~ ~-.5 ~ run function wl:power/piece with storage wl:pw p"]
        for s, side in ((-1, "a"), (1, "b")):
            out += [mix(f"#{'mx my mz'.split()[j]}{side}", [(f"#m{q}", 1, 1), (f"#v{q}", s, 4)]) for j, q in enumerate(pos)] + [put(f"b{q}", f"#m{q}{side}") for q in pos] + ["execute positioned ~ ~-.5 ~ run function wl:power/bait with storage wl:pw p"]
        return "\n".join(out)
    fn("power/draw", f"""
    scoreboard players add #cable {V} 1
    scoreboard players operation #cid {V} = #cable {V}
    scoreboard players set #1000 {V} 1000
    scoreboard players set #-1 {V} -1
    function wl:power/hook_a
    execute as @e[type=minecraft:item_display,tag=wl.other,limit=1] run function wl:power/hook_b
    {diff}
    # the middle hangs through a little, more on a wide one
    scoreboard players operation #sag {V} = #ax {V}
    scoreboard players operation #sag {V} > #az {V}
    scoreboard players operation #o {V} = #ax {V}
    scoreboard players operation #o {V} < #az {V}
    scoreboard players set #k {V} 4
    scoreboard players operation #o {V} *= #k {V}
    scoreboard players set #k {V} 10
    scoreboard players operation #o {V} /= #k {V}
    scoreboard players operation #sag {V} += #o {V}
    scoreboard players set #k {V} {round(1 / P.SAG)}
    scoreboard players operation #sag {V} /= #k {V}
    scoreboard players operation #dy {V} += #hb {V}
    scoreboard players operation #dy {V} -= #ha {V}
    data modify storage wl:pw p set value {{xx:1,xz:0,yy:1,yz:0}}
    execute if score #az {V} >= #ax {V} if score #az {V} >= #ay {V} if score #dz {V} matches ..-1 run data modify storage wl:pw p.xx set value -1
    execute if score #ax {V} > #az {V} if score #ax {V} >= #ay {V} run data modify storage wl:pw p merge value {{xx:0,xz:-1}}
    execute if score #ax {V} > #az {V} if score #ax {V} >= #ay {V} if score #dx {V} matches ..-1 run data modify storage wl:pw p.xz set value 1
    execute if score #ay {V} > #az {V} if score #ay {V} > #ax {V} run data modify storage wl:pw p merge value {{xx:1,xz:0,yy:0,yz:-1}}
    execute if score #ay {V} > #az {V} if score #ay {V} > #ax {V} if score #dy {V} matches ..-1 run data modify storage wl:pw p.yz set value 1
    """ + lines(piece, range(n)) + f"""
    # an end at both machines, each knows the way to the other
    execute as @e[type=minecraft:item_display,tag=wl.other,limit=1] run function wl:power/where
    summon minecraft:marker ~ ~ ~ {{Tags:["wl.cab","wl.end","wl.main","wl.fresh"]}}
    data modify entity @e[type=minecraft:marker,tag=wl.fresh,distance=..0.1,limit=1] data set from storage wl:pw e
    scoreboard players operation @e[type=minecraft:marker,tag=wl.fresh,distance=..0.1] wl.to = #from {V}
    function wl:power/where
    execute at @e[type=minecraft:item_display,tag=wl.other,limit=1] run summon minecraft:marker ~ ~ ~ {{Tags:["wl.cab","wl.end","wl.fresh","wl.far"]}}
    data modify entity @e[type=minecraft:marker,tag=wl.far,limit=1] data set from storage wl:pw e
    scoreboard players operation @e[type=minecraft:marker,tag=wl.far] wl.to = @s wl.id
    tag @e[type=minecraft:marker,tag=wl.far] remove wl.far
    scoreboard players set @e[type=minecraft:marker,tag=wl.main,tag=wl.fresh] wl.bites 0
    scoreboard players operation @e[type=minecraft:marker,tag=wl.fresh] wl.id = #cid {V}
    scoreboard players operation @e[type=minecraft:item_display,tag=wl.fresh] wl.id = #cid {V}
    tag @e[type=minecraft:marker,tag=wl.fresh] remove wl.fresh
    tag @e[type=minecraft:item_display,tag=wl.fresh] remove wl.fresh
    """)
    fn("power/where", lines(lambda i: f"data modify storage wl:pw e.{pos[i]} set from entity @s Pos[{i}]", range(3)))
    fn("power/piece", '$summon minecraft:item_display ~$(mx) ~$(my) ~$(mz) {Tags:["wl.cab","wl.fresh"],item:{id:"minecraft:music_disc_5",count:1,components:{"minecraft:item_model":"wl:cable_line"}},item_display:"none",transformation:[$(xx)f,0f,$(vx)f,0f,0f,$(yy)f,$(vy)f,0f,$(xz)f,$(yz)f,$(vz)f,0f,0f,0f,0f,1f]}')
    fn("power/bait", '$summon minecraft:marker ~$(bx) ~$(by) ~$(bz) {Tags:["wl.cab","wl.bite","wl.fresh"]}')

    # ------------------------------------------------------------ who is joined to whom. Only looked at again after something changed
    fn("power/map", f"""
    scoreboard players set #dirty {V} 0
    tag @e[type=minecraft:item_display,tag=wl.seen] remove wl.seen
    execute as {M}] at @s run function wl:power/start
    """)
    fn("power/start", f"execute if entity @s[tag=wl.seen] run return 0\nscoreboard players operation #net {V} = @s wl.id\nfunction wl:power/flood")
    touch = lambda k, dirs: lines(lambda d: f"execute if entity @s[tag=wl.d_{k}] positioned {d} as @e[type=minecraft:item_display,tag=wl.d_{k},tag=!wl.seen,distance=..0.4] at @s run function wl:power/flood", dirs)
    fn("power/flood", f"""
    execute if entity @s[tag=wl.seen] run return 0
    tag @s add wl.seen
    scoreboard players operation @s wl.net = #net {V}
    # an open switch belongs to the first side that finds it and lets nothing through
    execute if entity @s[tag=wl.d_switch,tag=!wl.on] run return 0
    execute as @e[type=minecraft:marker,tag=wl.end,distance=..0.4] run function wl:power/hop with entity @s data
    {touch("pole", ("~ ~1 ~", "~ ~-1 ~"))}
    {touch("fence", ("~1 ~ ~", "~-1 ~ ~", "~ ~1 ~", "~ ~-1 ~", "~ ~ ~1", "~ ~ ~-1"))}
    """)
    fn("power/hop", "$execute positioned $(x) $(y) $(z) as " + M + ",tag=!wl.seen,distance=..0.4] at @s run function wl:power/flood")

    # ------------------------------------------------------------ once a second: fuel, sun, and adding it all up
    fn("power/second", f"""
    execute unless score #m {V} matches 1.. run return 0
    scoreboard players add #beat {V} 1
    execute if score #beat {V} matches 10.. run scoreboard players set #beat {V} 0
    execute as {M},tag=wl.d_generator,tag=wl.on] at @s run function wl:power/run
    scoreboard players set #real {V} 1
    function wl:power/solve
    scoreboard players operation #odd {V} = #beat {V}
    scoreboard players operation #odd {V} %= #2 {V}
    execute if score #odd {V} matches 0 run function wl:power/chew
    """)
    fn("power/run", f"""
    scoreboard players remove @s wl.tank 1
    execute if score @s wl.tank matches ..0 run function wl:power/off
    execute if score @s wl.tank matches ..0 run return run {sound("block.fire.extinguish", ".6", 1)}
    playsound wl:engine block @a ~ ~ ~ .8 .8
    particle minecraft:smoke ~ ~.9 ~ .15 .1 .15 .01 4
    execute if score #beat {V} matches 0 if entity @a[distance=..48,gamemode=!creative,gamemode=!spectator,tag=!wl.safe] run function wl:power/noise
    """)
    fn("power/noise", f"""
    # loud: whoever hears it comes to look
    tag @p[distance=..48,gamemode=!creative,gamemode=!spectator,tag=!wl.safe] add wl.hunted
    execute as @e[type=#wl:diggers,tag=wl.z,distance=..{P.NOISE['range']},scores={{wl.chase=..0}},limit={P.NOISE['most']},sort=random] at @s run function wl:horde/hunt
    tag @a[tag=wl.hunted] remove wl.hunted
    """)
    fn("power/solve", f"""
    execute as {M},tag=wl.d_solar] at @s run function wl:power/sun
    execute if score #dirty {V} matches 1 run function wl:power/map
    tag @e[type=minecraft:item_display,tag=wl.sum] remove wl.sum
    execute as {M},tag=wl.on,tag=wl.d_generator] run function wl:power/net
    execute as {M},tag=wl.on,tag=wl.d_solar] run function wl:power/net
    execute as {M},tag=wl.d_bank] run function wl:power/net
    # whoever is on no network with anything that makes power
    execute as {M},tag=wl.on,tag=!wl.sum] if entity @s[tag=!wl.d_generator,tag=!wl.d_solar,tag=!wl.d_switch,tag=!wl.d_pole] run function wl:power/off
    """)
    fn("power/sun", f"""
    scoreboard players set #sun {V} 0
    execute if score #time {V} matches ..{U.NIGHT['dusk'] - 1} if predicate wl:overworld positioned over world_surface if entity @s[distance=..1.2] run scoreboard players set #sun {V} 1
    execute if score #sun {V} matches 1 run return run function wl:power/on
    function wl:power/off
    """)
    zero = lines(lambda s: f"scoreboard players set #{s} {V} 0", ("make", "use", "store", "banks", "dry"))
    fn("power/count", f"{zero}\nexecute as {M}] if score @s wl.net = #net {V} run function wl:power/add")
    fn("power/add", f"""
    tag @s add wl.sum
    execute if entity @s[tag=wl.d_generator,tag=wl.on] run return run scoreboard players add #make {V} {MACHINES['generator']['power']['make']}
    execute if entity @s[tag=wl.d_solar,tag=wl.on] run return run scoreboard players add #make {V} {MACHINES['solar']['power']['make']}
    execute if entity @s[tag=wl.d_bank] run return run function wl:power/add_bank
    {lines(lambda k: f"execute if entity @s[tag=wl.d_{k}] run return run scoreboard players add #use {V} {users[k]}", users)}
    """)
    fn("power/add_bank", f"scoreboard players add #banks {V} 1\nscoreboard players operation #store {V} += @s wl.store\nexecute if entity @s[tag=wl.dry] run scoreboard players set #dry {V} 1")
    fn("power/net", f"""
    execute if entity @s[tag=wl.sum] run return 0
    scoreboard players operation #net {V} = @s wl.net
    function wl:power/count
    scoreboard players set #live {V} 0
    execute if score #make {V} >= #use {V} run scoreboard players set #live {V} 1
    execute if score #banks {V} matches 1.. run function wl:power/banks
    execute as {M},tag=wl.sum] if score @s wl.net = #net {V} run function wl:power/set
    """)
    fn("power/banks", f"""
    execute if score #real {V} matches 1 run scoreboard players operation #store {V} += #make {V}
    execute if score #dry {V} matches 1 if score #live {V} matches 0 run return run function wl:power/wait
    execute if score #real {V} matches 1 run scoreboard players operation #store {V} -= #use {V}
    scoreboard players set #dry {V} 0
    execute if score #store {V} matches ..0 if score #live {V} matches 0 run scoreboard players set #dry {V} 1
    scoreboard players set #live {V} 1
    execute if score #dry {V} matches 1 run scoreboard players set #live {V} 0
    function wl:power/share
    """)
    fn("power/wait", f"# ran dry: it stays off until there is something to work with\nexecute if score #store {V} matches {P.BACK}.. run scoreboard players set #dry {V} 0\nfunction wl:power/share")
    fn("power/share", f"""
    execute if score #store {V} matches ..-1 run scoreboard players set #store {V} 0
    scoreboard players operation #each {V} = #store {V}
    scoreboard players operation #each {V} /= #banks {V}
    scoreboard players operation #rest {V} = #store {V}
    scoreboard players operation #rest {V} %= #banks {V}
    execute if score #each {V} matches {P.BANK}.. run scoreboard players set #rest {V} 0
    execute if score #each {V} matches {P.BANK}.. run scoreboard players set #each {V} {P.BANK}
    """)
    fn("power/set", f"""
    execute if entity @s[tag=wl.d_bank] run return run function wl:power/set_bank
    execute if entity @s[tag=!wl.d_turret,tag=!wl.d_lamp,tag=!wl.d_spotlight,tag=!wl.d_fence] run return 0
    execute if score #live {V} matches 1 run return run function wl:power/on
    function wl:power/off
    """)
    fn("power/set_bank", f"""
    scoreboard players operation @s wl.store = #each {V}
    execute if score #rest {V} matches 1.. run scoreboard players add @s wl.store 1
    scoreboard players remove #rest {V} 1
    tag @s remove wl.dry
    execute if score #dry {V} matches 1 run tag @s add wl.dry
    execute if score @s wl.store matches 1.. run return run function wl:power/on
    function wl:power/off
    """)
    # ------------------------------------------------------------ what a tap says
    front = {"run": f'{T("Running", "green")},{T(", ", "gray")},{num("#min")},{T(" min of fuel   ", "gray")}', "idle": f'{T("Off", "yellow")},{T(", ", "gray")},{num("#min")},{T(" min of fuel   ", "gray")}', "empty": T("No fuel   ", "red"), "closed": T("On   ", "green"), "open": T("Off   ", "red"), "none": '""'}
    def show(f, bank, dark): return f"title @a[tag=wl.who] actionbar [\"\",{front[f]},{T('Makes ', 'gray')},{num('#make')},{T(' W   needs ', 'gray')},{num('#use').replace('white', 'red') if dark else num('#use')},{T(' W', 'gray')}" + (f",{T('   stored ', 'gray')},{num('#full')},{T('%', 'white')}" if bank else "") + (f",{T('   Not enough power', 'red')}" if dark else "") + "]"
    fn("power/tell", f"""
    scoreboard players operation #net {V} = @s wl.net
    tag @e[type=minecraft:item_display,tag=wl.sum] remove wl.sum
    function wl:power/count
    scoreboard players operation #min {V} = @s wl.tank
    scoreboard players add #min {V} 59
    scoreboard players operation #min {V} /= #60 {V}
    scoreboard players operation #full {V} = #store {V}
    execute if score #banks {V} matches 1.. run scoreboard players operation #full {V} /= #banks {V}
    scoreboard players set #k {V} {P.BANK // 100}
    scoreboard players operation #full {V} /= #k {V}
    scoreboard players set #dark {V} 0
    execute if score #make {V} < #use {V} run scoreboard players set #dark {V} 1
    execute if score #dark {V} matches 1 if score #store {V} matches 1.. if score #dry {V} matches 0 run scoreboard players set #dark {V} 0
    execute if entity @s[tag=wl.d_generator,tag=wl.on] run return run function wl:power/tell_run
    execute if entity @s[tag=wl.d_generator] if score @s wl.tank matches 1.. run return run function wl:power/tell_idle
    execute if entity @s[tag=wl.d_generator] run return run function wl:power/tell_empty
    execute if entity @s[tag=wl.d_switch,tag=wl.on] run return run function wl:power/tell_closed
    execute if entity @s[tag=wl.d_switch] run return run function wl:power/tell_open
    function wl:power/tell_none
    """)
    for f in front: fn(f"power/tell_{f}", "\n".join(f"execute if score #banks {V} matches {'1..' if b else '0'} if score #dark {V} matches {int(d)} run {show(f, b, d)}" for b in (False, True) for d in (False, True)))

    # ------------------------------------------------------------ fences and spotlights, called by dev/tick
    F, L = P.FENCE, P.LIGHT
    fn("dev/fence", f"""
    execute if entity @s[tag=!wl.on] run return 0
    execute store result score #now {V} run time query gametime
    execute as @e[type=#wl:hostile,distance=..{F['range'] + .9}] at @s run function wl:power/near
    """)
    # the same as Bedrock: measured sideways from the middle, and once a second for each zombie however many pieces touch it
    fn("power/near", f"execute if score @s wl.zap > #now {V} run return 0\nexecute positioned ~ ~.9 ~ unless entity @e[type=minecraft:item_display,tag=wl.d_fence,tag=wl.on,distance=..{F['range']}] run return 0\nfunction wl:power/shock")
    fn("power/shock", f"""
    scoreboard players operation @s wl.zap = #now {V}
    scoreboard players add @s wl.zap 20
    effect give @s minecraft:slowness {F['stun'] // 20} 5 true
    playsound minecraft:block.fire.extinguish block @a ~ ~ ~ .6 1.8
    particle minecraft:electric_spark ~ ~.9 ~ .2 .4 .2 .1 8
    damage @s {F['damage']} wl:trap
    """)
    fn("dev/spotlight", f"execute if entity @s[tag=!wl.on] run return 0\nscoreboard players set @s wl.pw 2\nexecute positioned ^ ^ ^{L['middle']} run effect give @e[type=#wl:hostile,distance=..{L['range']}] minecraft:slowness 2 1 true")

    # ------------------------------------------------------------ zombies chew on what they can reach
    lo, hi, r = -.5, P.BITE, P.AROUND
    fn("power/chew", f"""
    execute unless score #grief {V} matches 1 run return 0
    execute unless entity @e[type=minecraft:marker,tag=wl.bite,limit=1] run return 0
    execute as @e[type=#wl:diggers,scores={{wl.chase=1..}}] at @s positioned ~-{r} ~{lo} ~-{r} as @e[type=minecraft:marker,tag=wl.bite,dx={2 * r - 1:g},dy={hi - lo - 1:g},dz={2 * r - 1:g},limit=1] at @s run function wl:power/bite
    """)
    fn("power/bite", f"""
    scoreboard players operation #cid {V} = @s wl.id
    playsound minecraft:entity.zombie.attack_wooden_door hostile @a ~ ~ ~ .3 1.6
    execute as @e[type=minecraft:marker,tag=wl.main] if score @s wl.id = #cid {V} run function wl:power/bitten
    """)
    fn("power/bitten", f"""
    scoreboard players add @s wl.bites 1
    execute if score @s wl.bites matches ..{P.CHEW - 1} run return 0
    playsound minecraft:entity.item.break block @a ~ ~ ~ 1 .8
    particle minecraft:electric_spark ~ ~.6 ~ .3 .3 .3 .1 20
    function wl:power/cut
    """)
    fn("kit_power", "# testing: generators, cables and everything on them\n" + lines(lambda q: f"give @s {arg(q[0])} {q[1]}", P.KIT.items()))

    # ------------------------------------------------------------ resource pack
    model, put = B["MODEL"], B["PUT"]
    for k, im in P.textures().items(): w(RP, f"assets/wl/textures/block/{k}.png", im)
    for k in MACHINES:
        for i in range(4): put(f"{k}_on" + (f"_{i}" if i else ""), model(P.machine(k, True), i))
    put("cable_line", model(P.CABLE))
