"""Java side of power.py. A machine is a real block under an item_display (like the other devices) with a click box around it. Each cable is four
stretched pieces, a marker at both ends that knows where the other end is, and markers along the way that zombies can bite."""
import gadgets, nuclear as X, power as P, skills, undead as U
from data import name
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
    users.pop("fusebox", 0); group = {k: d["power"]["group"] for k, d in MACHINES.items()} | {"turret": P.TURRET["group"]}
    hooks = {k: d["power"]["hook"] for k, d in MACHINES.items()} | {"turret": P.TURRET["hook"]}

    # ------------------------------------------------------------ tick
    fn("power/load", lines(lambda o: f"scoreboard objectives add wl.{o} dummy", ("id", "net", "to", "from", "tank", "store", "zap", "bites", "mode", "job", "many", "busy", "near", "hold")) + f"\nscoreboard players set #dirty {V} 1\nscoreboard players set #was {V} -1\nscoreboard players set #20 {V} 20\nscoreboard players set #100 {V} 100\nscoreboard players set #60 {V} 60")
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
    execute if score #pw {V} matches 3 run function wl:oil/rock
    execute if score #pw {V} matches 13 run function wl:oil/rock
    """)
    fn("power/look", f"""
    # those from before 0.15 shot without power
    execute as @e[type=minecraft:item_display,tag=wl.d_turret,tag=!wl.told,tag=!wl.on] at @s run function wl:power/turret_off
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
    fn("power/pick", lines(lambda k: f"execute if entity @s[tag=wl.d_{k}] run return run {bar('It is bolted to the ground', 'yellow')}", X.FIXED) + f"\nexecute if entity @s[tag=wl.d_reactor,tag=wl.on] run return run {bar('It is running. Tap it to switch it off first', 'red')}\n" + "setblock ~ ~ ~ minecraft:air\n" + lines(lambda k: f"execute if entity @s[tag=wl.d_{k}] run return run function wl:dev/mined_{k}", MACHINES))
    fn("power/use", f"""
    execute {held('cable')} run return run function wl:power/cable
    execute if entity @s[tag=wl.d_turret] run return 0
    # a Repair Kit can be sorted too, when there is nothing to repair
    {lines(lambda k: f"execute if entity @s[tag=wl.d_{k}] if score @s wl.hp matches {MACHINES[k]['hp']}.. run return run function wl:sort/tap", P.SORTS)}
    execute {held('repair_kit')} run return run function wl:power/repair
    execute if entity @s[tag=wl.sorts] run return run function wl:sort/tap
    execute if entity @s[tag=wl.d_unloader] run return run function wl:sort/turn
    execute if entity @s[tag=wl.d_pole] {held('zip_line')} run return run function wl:zip/tap
    execute if entity @s[tag=wl.d_pole] if entity @e[type=minecraft:marker,tag=wl.ze,distance=..0.4] unless items entity {WHO} weapon.mainhand * run return run function wl:zip/ride
    execute if entity @s[tag=wl.d_pole] {held('pole')} run return run function wl:power/stack_pole
    execute if entity @s[tag=wl.d_fence] {held('fence')} run return run function wl:power/stack_fence
    execute if entity @s[tag=wl.d_gate] {held('gate')} run return run function wl:power/stack_gate
    execute if entity @s[tag=wl.d_gate,tag=!wl.on] run return run function wl:power/by_hand
    execute if entity @s[tag=wl.d_elevator] {held('elevator')} run return run function wl:power/stack_elevator
    execute if entity @s[tag=wl.d_elevator] run return run function wl:belt/flip
    execute if entity @s[tag=wl.d_conveyor] {held('conveyor')} run return run function wl:belt/extend
    execute if entity @s[tag=wl.d_conveyor] run return run function wl:belt/turn
    execute if entity @s[tag=wl.d_gas_pump] if items entity {WHO} weapon.mainhand {pred('empty_can')} run return run function wl:power/draw_can
    execute if entity @s[tag=wl.d_oil_pump] unless score @s wl.mode matches 1 run return run function wl:oil/fix
    execute if entity @s[tag=wl.d_oil_pump] if items entity {WHO} weapon.mainhand {pred('empty_can')} run return run function wl:oil/draw
    execute if entity @s[tag=wl.d_chem] run function wl:power/solve_now
    execute if entity @s[tag=wl.d_chem,tag=wl.on] run return run execute as {WHO} at @s run function wl:power/open_chem
    execute if entity @s[tag=wl.d_monitor] run function wl:power/solve_now
    execute if entity @s[tag=wl.d_monitor,tag=wl.on] run return run function wl:cam/open
    execute if entity @s[tag=wl.d_keypad] run return run function wl:bunker/ask
    execute if entity @s[tag=wl.d_altar] run return run execute as {WHO} at @s run function wl:boss/open
    execute if entity @s[tag=wl.d_grid,tag=!wl.on] run return run function wl:grid/fix
    execute if entity @s[tag=wl.d_radio] run return run function wl:bunker/radio
    execute if entity @s[tag=wl.d_reactor] run function wl:reactor/tap
    execute if entity @s[tag=wl.d_reactor] if score #fed {V} matches 1 run return 0
    execute if entity @s[tag=wl.d_crusher] run function wl:power/feed
    execute if entity @s[tag=wl.d_crusher] if score #fed {V} matches 1 run return 0
    execute if entity @s[tag=wl.d_refinery] run function wl:power/feed_oil
    execute if entity @s[tag=wl.d_refinery] if score #fed {V} matches 1 run return 0
    execute if entity @s[tag=wl.d_lift] {held('fuel_can')} run function wl:power/fill
    execute if entity @s[tag=wl.d_fusebox] run function wl:power/order
    execute if entity @s[tag=wl.d_generator] run function wl:power/generator
    execute if entity @s[tag=wl.d_switch] run function wl:power/toggle
    scoreboard players set #dirty {V} 1
    scoreboard players set #real {V} 0
    function wl:power/solve
    function wl:power/tell
    """)
    fn("power/solve_now", f"scoreboard players set #dirty {V} 1\nscoreboard players set #real {V} 0\nfunction wl:power/solve")
    fn("power/open_chem", f"playsound minecraft:block.brewing_stand.brew block @s ~ ~ ~ .8 1\ndata modify storage wl:ui d.msg set value \" \"\ndata modify storage wl:ui d.col set value \"gray\"\nfunction wl:bench/tab_chem")
    fn("power/repair", f"""
    scoreboard players set #fixed {V} 0
    function wl:dev/fix
    execute if score #fixed {V} matches 0 run return run {bar("This one is fine", "yellow")}
    {pay('repair_kit')}
    execute as {WHO} at @s run function wl:skill/repair
    {bar("Repaired", "green")}
    """)
    for k in ("pole", "fence", "gate", "elevator"):
        fn(f"power/stack_{k}", f"scoreboard players set #left {V} {64 if k == 'elevator' else 8}\nexecute positioned ~ ~1 ~ run function wl:power/up_{k}")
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
        fn(f"power/{state}", f"execute unless entity @s[tag={was}wl.on] run return 0\nexecute if entity @s[tag=wl.d_turret] at @s run function wl:power/turret_{state}\n" + (f"execute if entity @s[tag=wl.d_oil_pump] unless score @s wl.mode matches 1 run return 0\n" if state == "on" else "") + (f"execute if entity @s[tag=wl.d_gas_pump] at @s if entity {M},tag=wl.d_grid,tag=wl.on,distance=..{X.GRID['range']}] run return 0\n" if state == "off" else "") + f"tag @s {'add' if state == 'on' else 'remove'} wl.on\n" + lines(lambda k: f"execute if entity @s[tag=wl.d_{k}] at @s run setblock ~ ~ ~ minecraft:waxed_copper_bulb[lit={'true' if state == 'on' else 'false'}]\nexecute if entity @s[tag=wl.d_{k}] run data modify entity @s brightness set value {{sky:15,block:{15 if state == 'on' else 6}}}", ("lamp", "spotlight")) + "\n" + looks)

    # a turret says it on its barrel, and hangs its guns while it has no power
    for state, text in (("on", "Auto Turret: has power, uses Pistol Ammo"), ("off", "Auto Turret: NO POWER, needs 20 W")):
        fn(f"power/turret_{state}", f"tag @s add wl.told\nexecute if block ~ ~ ~ minecraft:barrel run data modify block ~ ~ ~ CustomName set value {T(text, 'dark_red' if state == 'off' else 'black')}\n" + f"execute as @e[type=minecraft:item_display,tag=wl.head,tag=!wl.shell,distance=..1.1,limit=1,sort=nearest] at @s run rotate @s ~ {30 if state == 'off' else 0}")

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
          + ("data modify entity @s brightness set value {sky:15,block:6}\n" if k in ("lamp", "spotlight") else "data modify entity @s brightness set value {sky:15,block:4}\n" if k in ("oil_pump", "grid") else "data modify entity @s brightness set value {sky:0,block:11}\n" if d["java"] == "bedrock" else "") + "".join(f"scoreboard players set @s wl.{o} 0\n" for o in ("mode", "job", "many", "busy", "hold")) + (f"execute store result score @s wl.tank run random value {P.PUMP['start'][0]}..{P.PUMP['start'][1]}\nscoreboard players set #k {V} {P.CAN}\nscoreboard players operation @s wl.tank *= #k {V}\n" + "" if k == "gas_pump" else "") + "".join(f"execute if block {q} minecraft:{X.BACK[k]} run rotate @s {r} 0\n" for q, r in (("~ ~ ~1", 180), ("~ ~ ~-1", 0), ("~1 ~ ~", 90), ("~-1 ~ ~", 270)) if k in X.BACK) + ("function wl:bunker/keypad\n" if k == "keypad" else "") + ("function wl:oil/new\n" if k == "oil_pump" else "") + ("function wl:belt/new\n" if k in P.BELTS else "") + ("function wl:sort/new\n" if k in P.SORTS else "function wl:sort/new_feed\n" if k in P.FEEDS else "") + f"function wl:dev/look_{k}")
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
    execute as @e[type=minecraft:marker,tag=wl.ze,distance=..0.4] run function wl:zip/lose
    execute if score @s wl.tank matches {P.CAN}.. if entity @s[tag=!wl.d_treadmill,tag=!wl.d_gas_pump,tag=!wl.d_oil_pump,tag=!wl.d_reactor] run function wl:power/cans
    execute if entity @s[tag=wl.d_oil_pump] run function wl:oil/gone
    execute if entity @s[tag=wl.d_reactor] run function wl:reactor/gone
    execute if entity @s[tag=wl.sorts] run function wl:sort/gone
    execute if entity @s[tag=wl.d_treadmill] run function wl:power/free
    execute if score @s wl.many matches 1.. run function wl:power/spill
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
    execute if score #zip {V} matches 1 run scoreboard players set #k {V} {round(1 / gadgets.ZIP["sag"])}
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
    execute if score #zip {V} matches 1 run function wl:zip/turn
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
    {lines(lambda k: f"tag @e[type=minecraft:item_display,tag=wl.d_{k}] add wl.line", P.LINE)}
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
    # so does a sensor that sees nothing
    execute if entity @s[tag=wl.d_tripwire,tag=!wl.on] run return 0
    execute if entity @s[tag=wl.d_motion,tag=!wl.on] run return 0
    execute as @e[type=minecraft:marker,tag=wl.end,distance=..0.4] run function wl:power/hop with entity @s data
    execute if entity @s[tag=wl.line] run return run function wl:power/line
    {touch("pole", ("~ ~1 ~", "~ ~-1 ~"))}
    {touch("fence", ("~1 ~ ~", "~-1 ~ ~", "~ ~1 ~", "~ ~-1 ~", "~ ~ ~1", "~ ~ ~-1"))}
    {touch("tripwire", ("~1 ~ ~", "~-1 ~ ~", "~ ~1 ~", "~ ~-1 ~", "~ ~ ~1", "~ ~ ~-1"))}
    {touch("gate", ("~1 ~ ~", "~-1 ~ ~", "~ ~1 ~", "~ ~-1 ~", "~ ~ ~1", "~ ~ ~-1"))}
    """)
    # belts, sorters and all that hand power on to each other, also one step up or down
    fn("power/line", lines(lambda d: f"execute positioned {d} as @e[type=minecraft:item_display,tag=wl.line,tag=!wl.seen,distance=..0.4] at @s run function wl:power/flood", [f"{x} {y} {z}" for y in ("~", "~1", "~-1") for x, z in (("~", "~"), ("~1", "~"), ("~-1", "~"), ("~", "~1"), ("~", "~-1")) if (x, y, z) != ("~", "~", "~")]))
    fn("power/hop", "$execute positioned $(x) $(y) $(z) as " + M + ",tag=!wl.seen,distance=..0.4] at @s run function wl:power/flood")

    # ------------------------------------------------------------ once a second: fuel, sun, and adding it all up
    fn("power/second", f"""
    execute unless score #m {V} matches 1.. run return 0
    scoreboard players add #beat {V} 1
    execute if score #beat {V} matches 10.. run scoreboard players set #beat {V} 0
    execute as {M},tag=wl.d_generator,tag=wl.on] at @s run function wl:power/run
    execute as {M},tag=wl.d_treadmill,tag=wl.on] at @s run function wl:power/wear
    execute as {M},tag=wl.d_lift,tag=wl.on] at @s run function wl:power/lift
    execute as {M},tag=wl.d_crusher,tag=wl.on] if score @s wl.many matches 1.. at @s run function wl:power/crush
    execute as {M},tag=wl.d_refinery,tag=wl.on] if score @s wl.many matches 1.. at @s run function wl:power/refine
    execute as {M},tag=wl.d_medstation,tag=wl.on] at @s run function wl:power/heal
    execute as {M},tag=wl.d_charger,tag=wl.on] at @s run function wl:power/charge
    execute as {M},tag=wl.d_gas_pump,tag=wl.on] at @s run function wl:power/serve
    execute as {M},tag=wl.d_reactor,tag=wl.on] at @s run function wl:reactor/run
    tag @e[type=minecraft:item_display,tag=wl.jack,tag=wl.going] remove wl.going
    execute as {M},tag=wl.d_oil_pump,tag=wl.on] at @s run function wl:oil/run
    execute as {M},tag=wl.d_vault_lock,tag=wl.on] unless score @s wl.mode matches 1 at @s run function wl:bunker/vault
    execute as {M},tag=wl.d_grid,tag=wl.on] at @s run function wl:grid/lights
    execute if score #beat {V} matches 0 run function wl:power/alarms
    execute if score #beat {V} matches {P.ALARM['every']} run function wl:power/alarms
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
    execute as @e[type=#wl:diggers,tag=wl.z,distance=..{P.NOISE['range']},tag=!wl.asleep,scores={{wl.chase=..0}},limit={P.NOISE['most']},sort=random] at @s run function wl:horde/hunt
    tag @a[tag=wl.hunted] remove wl.hunted
    """)
    fn("power/solve", f"""
    execute as {M},tag=wl.d_solar] at @s run function wl:power/sun
    execute if score #dirty {V} matches 1 run function wl:power/map
    tag @e[type=minecraft:item_display,tag=wl.sum] remove wl.sum
    execute as {M},tag=wl.on,tag=wl.d_generator] run function wl:power/net
    execute as {M},tag=wl.on,tag=wl.d_solar] run function wl:power/net
    execute as {M},tag=wl.on,tag=wl.d_treadmill] run function wl:power/net
    execute as {M},tag=wl.on,tag=wl.d_reactor] run function wl:power/net
    execute as {M},tag=wl.on,tag=wl.d_grid] run function wl:power/net
    execute as {M},tag=wl.d_bank] run function wl:power/net
    # whoever is on no network with anything that makes power
    execute as {M},tag=wl.on,tag=!wl.sum] if entity @s[tag=!wl.d_generator,tag=!wl.d_solar,tag=!wl.d_treadmill,tag=!wl.d_switch,tag=!wl.d_pole,tag=!wl.d_tripwire,tag=!wl.d_motion,tag=!wl.d_reactor,tag=!wl.d_grid,tag=!wl.d_keypad,tag=!wl.belt] run function wl:power/off
    # gas pumps close to a working power station need no cable
    execute as {M},tag=wl.d_grid,tag=wl.on] at @s as {M},tag=wl.d_gas_pump,tag=!wl.on,distance=..{X.GRID['range']}] run function wl:power/on
    """)
    fn("power/sun", f"""
    scoreboard players set #sun {V} 0
    execute if score #time {V} matches ..{U.NIGHT['dusk'] - 1} if predicate wl:overworld positioned over world_surface if entity @s[distance=..1.2] run scoreboard players set #sun {V} 1
    execute if score #sun {V} matches 1 run return run function wl:power/on
    function wl:power/off
    """)
    zero = lines(lambda s: f"scoreboard players set #{s} {V} 0", ("make", "use", "store", "banks", "dry", "box", *P.GROUPS))
    fn("power/count", f"{zero}\nexecute as {M}] if score @s wl.net = #net {V} run function wl:power/add")
    fn("power/add", f"""
    tag @s add wl.sum
    execute if entity @s[tag=wl.d_generator,tag=wl.on] run return run scoreboard players add #make {V} {MACHINES['generator']['power']['make']}
    execute if entity @s[tag=wl.d_solar,tag=wl.on] run return run scoreboard players add #make {V} {MACHINES['solar']['power']['make']}
    execute if entity @s[tag=wl.d_bank] run return run function wl:power/add_bank
    execute if entity @s[tag=wl.d_treadmill,tag=wl.on] run return run scoreboard players add #make {V} {MACHINES['treadmill']['power']['make']}
    execute if entity @s[tag=wl.d_reactor,tag=wl.on] run return run scoreboard players add #make {V} {MACHINES['reactor']['power']['make']}
    execute if entity @s[tag=wl.d_grid,tag=wl.on] run return run scoreboard players add #make {V} {MACHINES['grid']['power']['make']}
    execute if entity @s[tag=wl.d_fusebox] run return run function wl:power/add_box
    execute if entity @s[tag=wl.d_oil_pump] unless score @s wl.mode matches 1 run return 0
    {lines(lambda k: f"execute if entity @s[tag=wl.d_{k}] run scoreboard players add #use {V} {users[k]}", users)}
    {lines(lambda k: f"execute if entity @s[tag=wl.d_{k}] run return run scoreboard players add #{group[k]} {V} {users[k]}", users)}
    """)
    fn("power/add_box", f"scoreboard players set #box {V} 1\nscoreboard players operation #mode {V} = @s wl.mode")
    fn("power/add_bank", f"scoreboard players add #banks {V} 1\nscoreboard players operation #store {V} += @s wl.store\nexecute if entity @s[tag=wl.dry] run scoreboard players set #dry {V} 1")
    fn("power/net", f"""
    execute if entity @s[tag=wl.sum] run return 0
    scoreboard players operation #net {V} = @s wl.net
    function wl:power/count
    scoreboard players set #live {V} 0
    execute if score #make {V} >= #use {V} run scoreboard players set #live {V} 1
    execute if score #banks {V} matches 1.. run function wl:power/banks
    {lines(lambda g: f"scoreboard players set #fed_{g} {V} 0", P.GROUPS)}
    execute if score #live {V} matches 0 if score #box {V} matches 1 run function wl:power/ration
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
    fn("power/wait", f"# ran dry: it stays off until there is something to work with. A fuse box still gives out what comes in\nexecute if score #box {V} matches 1 run function wl:power/ration\nexecute if score #box {V} matches 1 if score #real {V} matches 1 run scoreboard players operation #store {V} -= #used {V}\nexecute if score #store {V} matches {P.BACK}.. run scoreboard players set #dry {V} 0\nfunction wl:power/share")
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
    execute if entity @s[{",".join(f"tag=!wl.d_{k}" for k in [*users, "fusebox"])}] run return 0
    execute if score #live {V} matches 1 run return run function wl:power/on
    {lines(lambda g: f"execute if score #fed_{g} {V} matches 1 if entity @s[tag=!wl.d_fusebox] run function wl:power/set_{g}", P.GROUPS)}
    execute if score #fed {V} matches 2 run return run scoreboard players set #fed {V} 0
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
    has = lambda text, col="gray": T(text, col)
    front = {"no_rod": T("Needs a Fuel Rod   ", "yellow"), **{f"crush_{len(P.CRUSH) + i}": f'{num("#min")},{T(f" {name(r[0])}", "white")},{T(" left   ", "gray")}' for i, r in enumerate(P.REFINE)}, **{f"box_{i}": T("First " + ", then ".join(P.GROUPS[g] for g in o) + "   ", "yellow") for i, o in enumerate(P.ORDERS)}, "tread_on": f'{T("Running", "green")},{T(", ", "gray")},{num("#min")},{T(" min left   ", "gray")}', "tread_off": T("Needs a zombie   ", "yellow"),
             "lift": f'{num("#min")},{T(" cans in it   ", "gray")}', "pump": f'{num("#min")},{T(" cans left   ", "gray")}', "oil": f'{num("#min")},{T(" cans of oil in it   ", "gray")}', "charging": f'{T("Battery ", "gray")},{num("#min")},{T("%   ", "white")}', "no_car": T("Park an electric car or bike next to it, or carry a drone here   ", "yellow"), "crush_empty": T("Hold ore, scrap or old tires   ", "yellow"), "oil_empty": T("Hold Crude Oil, or Coal and Empty Cans   ", "yellow"), **{f"crush_{i}": f'{num("#min")},{T(f" {name(r[0])}", "white")},{T(" left   ", "gray")}' for i, r in enumerate(P.CRUSH)}, "run": f'{T("Running", "green")},{T(", ", "gray")},{num("#min")},{T(" min of fuel   ", "gray")}', "idle": f'{T("Off", "yellow")},{T(", ", "gray")},{num("#min")},{T(" min of fuel   ", "gray")}', "empty": T("No fuel   ", "red"), "seen": f'{T("Zombies! ", "red")},{T("Power is on   ", "gray")}', "quiet": T("Quiet   ", "green"), "closed": T("On   ", "green"), "open": T("Off   ", "red"), "none": '""'}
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
    # rounded up: 0% is really empty
    scoreboard players set #k {V} {P.BANK // 100}
    scoreboard players add #full {V} {P.BANK // 100 - 1}
    scoreboard players operation #full {V} /= #k {V}
    scoreboard players set #dark {V} 0
    execute if score #make {V} < #use {V} run scoreboard players set #dark {V} 1
    execute if score #dark {V} matches 1 if score #store {V} matches 1.. if score #dry {V} matches 0 run scoreboard players set #dark {V} 0
    execute if entity @s[tag=wl.d_generator,tag=wl.on] run return run function wl:power/tell_run
    execute if entity @s[tag=wl.d_generator] if score @s wl.tank matches 1.. run return run function wl:power/tell_idle
    execute if entity @s[tag=wl.d_generator] run return run function wl:power/tell_empty
    execute if entity @s[tag=wl.d_switch,tag=wl.on] run return run function wl:power/tell_closed
    execute if entity @s[tag=wl.d_switch] run return run function wl:power/tell_open
    {lines(lambda i: f"execute if entity @s[tag=wl.d_fusebox] if score @s wl.mode matches {i} run return run function wl:power/tell_box_{i}", range(len(P.ORDERS)))}
    {lines(lambda k: f"execute if entity @s[tag=wl.d_{k},tag=wl.on] run return run function wl:power/tell_seen{chr(10)}execute if entity @s[tag=wl.d_{k}] run return run function wl:power/tell_quiet", P.SENSORS)}
    execute if entity @s[tag=wl.d_reactor,tag=wl.on] run return run function wl:power/tell_run
    execute if entity @s[tag=wl.d_reactor] if score @s wl.tank matches 1.. run return run function wl:power/tell_idle
    execute if entity @s[tag=wl.d_reactor] run return run function wl:power/tell_no_rod
    execute if entity @s[tag=wl.d_treadmill,tag=wl.on] run return run function wl:power/tell_tread_on
    execute if entity @s[tag=wl.d_treadmill] run return run function wl:power/tell_tread_off
    execute if entity @s[tag=wl.d_lift] run function wl:power/cans_left
    execute if entity @s[tag=wl.d_lift] run return run function wl:power/tell_lift
    execute if entity @s[tag=wl.d_gas_pump] run function wl:power/cans_whole
    execute if entity @s[tag=wl.d_gas_pump] run return run function wl:power/tell_pump
    execute if entity @s[tag=wl.d_oil_pump] run function wl:power/cans_whole
    execute if entity @s[tag=wl.d_oil_pump] run return run function wl:power/tell_oil
    execute if entity @s[tag=wl.d_charger] run function wl:power/battery
    execute if entity @s[tag=wl.d_charger] if score #min {V} matches 0.. run return run function wl:power/tell_charging
    execute if entity @s[tag=wl.d_charger] run return run function wl:power/tell_no_car
    execute if entity @s[tag=wl.d_crusher] run scoreboard players operation #min {V} = @s wl.many
    execute if entity @s[tag=wl.d_crusher] unless score @s wl.many matches 1.. run return run function wl:power/tell_crush_empty
    {lines(lambda i: f"execute if entity @s[tag=wl.d_crusher] if score @s wl.job matches {i} run return run function wl:power/tell_crush_{i}", range(len(P.CRUSH)))}
    execute if entity @s[tag=wl.d_refinery] run scoreboard players operation #min {V} = @s wl.many
    execute if entity @s[tag=wl.d_refinery] unless score @s wl.many matches 1.. run return run function wl:power/tell_oil_empty
    {lines(lambda i: f"execute if entity @s[tag=wl.d_refinery] if score @s wl.job matches {i} run return run function wl:power/tell_crush_{i}", range(len(P.CRUSH), len(P.CRUSH) + len(P.REFINE)))}
    function wl:power/tell_none
    """)
    for f in front: fn(f"power/tell_{f}", "\n".join(f"execute if score #banks {V} matches {'1..' if b else '0'} if score #dark {V} matches {int(d)} run {show(f, b, d)}" for b in (False, True) for d in (False, True)))

    # ------------------------------------------------------------ fences and spotlights, called by dev/tick
    F, L = P.FENCE, P.LIGHT
    fn("dev/fence", f"""
    execute if entity @s[tag=!wl.on] run return 0
    execute store result score #now {V} run time query gametime
    execute as @e[type=#wl:hostile,tag=!wl.pet,tag=!wl.tread,distance=..{F['range'] + .9}] at @s run function wl:power/near
    """)
    # the same as Bedrock: measured sideways from the middle, and once a second for each zombie however many pieces touch it
    fn("power/near", f"execute if score @s wl.zap > #now {V} run return 0\nexecute positioned ~ ~.9 ~ unless entity @e[type=minecraft:item_display,tag=wl.d_fence,tag=wl.on,distance=..{F['range']}] run return 0\nfunction wl:power/shock")
    fn("power/shock", f"""
    scoreboard players operation @s wl.zap = #now {V}
    scoreboard players add @s wl.zap 20
    effect give @s minecraft:slowness {F['stun'] // 20} 5 true
    playsound minecraft:block.fire.extinguish block @a ~ ~ ~ .6 1.1
    particle minecraft:electric_spark ~ ~.9 ~ .2 .4 .2 .1 8
    damage @s {F['damage']} wl:trap
    """)
    fn("dev/spotlight", f"execute if entity @s[tag=!wl.on] run return 0\nscoreboard players set @s wl.pw 2\nexecute positioned ^ ^ ^{L['middle']} run effect give @e[type=#wl:hostile,tag=!wl.pet,tag=!wl.tread,distance=..{L['range']}] minecraft:slowness 2 1 true\nexecute positioned ^ ^ ^{L['middle']} as @e[type=minecraft:zombie,tag=wl.asleep,distance=..{L['range']}] at @s run function wl:mob/wake")

    # ------------------------------------------------------------ zombies chew on what they can reach
    lo, hi, r = -.5, P.BITE, P.AROUND
    fn("power/chew", f"""
    execute unless score #grief {V} matches 1 run return 0
    execute unless entity @e[type=minecraft:marker,tag=wl.bite,limit=1] run return 0
    execute as @e[type=#wl:diggers,tag=!wl.tread,scores={{wl.chase=1..}}] at @s positioned ~-{r} ~{lo} ~-{r} as @e[type=minecraft:marker,tag=wl.bite,dx={2 * r - 1:g},dy={hi - lo - 1:g},dz={2 * r - 1:g},limit=1] at @s run function wl:power/bite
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
    # ------------------------------------------------------------ treadmills: whoever steps on one is stuck in the middle of it, running. Called by dev/tick
    TR = P.TREAD; zombie = "@e[type=#wl:diggers,tag=wl.z,tag=!wl.tank"; mine = "@e[type=#wl:diggers,tag=wl.mz,distance=..1.4,limit=1]"
    # which one is its own: a treadmill next to it has another
    fn("power/mine", f"""
    tag @e[type=#wl:diggers,tag=wl.mz,distance=..4] remove wl.mz
    scoreboard players operation #tid {V} = @s wl.id
    execute as {zombie},tag=wl.tread,distance=..1.4] if score @s wl.id = #tid {V} run tag @s add wl.mz
    execute unless entity {mine} as {zombie},tag=wl.tread,distance=..0.7,limit=1,sort=nearest] unless score @s wl.id matches -2147483648.. run function wl:power/own
    """)
    fn("power/own", f"scoreboard players operation @s wl.id = #tid {V}\ntag @s add wl.mz")
    fn("dev/treadmill", f"""
    function wl:power/mine
    execute if entity {mine} run return run function wl:power/hold
    execute if entity @s[tag=wl.on] run scoreboard players set #dirty {V} 1
    function wl:power/off
    execute positioned ~ ~-.1 ~ as {zombie},tag=!wl.tread,distance=..{TR['range']},limit=1,sort=nearest] if data entity @s {{DeathTime:0s}} run function wl:power/caught
    execute unless entity {mine} run return 0
    scoreboard players set @s wl.tank {TR['last']}
    function wl:power/on
    function wl:power/hold
    """)
    fn("power/caught", f"function wl:power/own\ntag @s add wl.tread\ndata modify entity @s PersistenceRequired set value 1b\n{sound('block.lever.click', '.8', '.7')}")
    fn("power/hold", f"function wl:power/on\nexecute rotated as @s positioned ~ ~-.1 ~ run tp {mine} ~ ~ ~ ~ 0")
    fn("power/wear", f"scoreboard players remove @s wl.tank 1\nexecute if score @s wl.tank matches 1.. run return 0\nfunction wl:power/mine\nexecute as {mine} run function wl:power/worn\nfunction wl:power/off")
    fn("power/worn", "tag @s remove wl.tread\ntag @s add wl.done\nkill @s")
    fn("power/free", f"function wl:power/mine\nexecute as {mine} run data modify entity @s PersistenceRequired set value 0b\ntag {mine} remove wl.tread")

    # ------------------------------------------------------------ fuse box: not enough for everything, so it goes out group by group
    fn("power/order", f"scoreboard players add @s wl.mode 1\nexecute if score @s wl.mode matches {len(P.ORDERS)}.. run scoreboard players set @s wl.mode 0\n{sound('block.lever.click', '.6', '1')}")
    fn("power/ration", f"scoreboard players set #used {V} 0\n" + lines(lambda g: f"scoreboard players set #fed_{g} {V} 0", P.GROUPS) + "\n" + lines(lambda i: f"execute if score #mode {V} matches {i} run function wl:power/ration_{i}", range(len(P.ORDERS))))
    for i, o in enumerate(P.ORDERS): fn(f"power/ration_{i}", lines(lambda g: f"function wl:power/give_{g}", o))
    for g in P.GROUPS:
        fn(f"power/give_{g}", f"""
        execute if score #{g} {V} matches 0 run return 0
        scoreboard players operation #t {V} = #used {V}
        scoreboard players operation #t {V} += #{g} {V}
        execute if score #t {V} > #make {V} run return 0
        scoreboard players set #fed_{g} {V} 1
        scoreboard players operation #used {V} = #t {V}
        """)
        fn(f"power/set_{g}", f"execute if entity @s[{','.join(f'tag=!wl.d_{k}' for k in users if group[k] == g)}] run return 0\nscoreboard players set #fed {V} 2\nfunction wl:power/on")

    # ------------------------------------------------------------ gates: pieces that touch open and close as one. wl.want = should be open, wl.open = is
    G = "@e[type=minecraft:item_display,tag=wl.d_gate"
    six = ("~1 ~ ~", "~-1 ~ ~", "~ ~1 ~", "~ ~-1 ~", "~ ~ ~1", "~ ~ ~-1")
    fn("power/gates", f"""
    execute unless entity {G},limit=1] run return 0
    tag {G}] remove wl.want
    tag {G},tag=wl.on] remove wl.hand
    execute as {G},tag=wl.hand,tag=!wl.want] at @s run function wl:power/want
    execute as {G},tag=wl.on,tag=!wl.want] at @s if entity @a[distance=..{P.GATE['near']},gamemode=!spectator] run function wl:power/want
    execute as {G},tag=wl.on,tag=!wl.want] at @s if entity @a[distance=..{P.GATE['car']},tag=wl.ride] run function wl:power/want
    # never on a car
    execute as {G},tag=wl.open,tag=!wl.want] at @s positioned ~ ~-.5 ~ if entity @e[type=minecraft:pig,tag=wl.car,distance=..2.5] positioned ~ ~.5 ~ run function wl:power/want
    execute as {G},tag=wl.want,tag=!wl.open] at @s run function wl:power/open
    execute as {G},tag=wl.open,tag=!wl.want] at @s run function wl:power/shut
    """)
    fn("power/want", "tag @s add wl.want\n" + lines(lambda q: f"execute positioned {q} as {G},tag=!wl.want,distance=..0.4] at @s run function wl:power/want", six))
    tapbox = lambda high: f"execute positioned ~ ~-.51 ~ run data modify entity @e[type=minecraft:interaction,tag=wl.tap,distance=..0.3,limit=1] height set value {high}f"
    fn("power/open", f"tag @s add wl.open\nsetblock ~ ~ ~ minecraft:light[level=0]\n{tapbox(.3)}\nfunction wl:dev/look_gate\nexecute unless entity @e[type=minecraft:item_display,tag=wl.d_gate,distance=.5..1.1,tag=wl.open] run {sound('block.iron_door.open', 1, .8)}")
    fn("power/shut", f"tag @s remove wl.open\nsetblock ~ ~ ~ minecraft:barrier\n{tapbox(1.02)}\nfunction wl:dev/look_gate\nexecute unless entity @e[type=minecraft:item_display,tag=wl.d_gate,distance=.5..1.1,tag=!wl.open] run {sound('block.iron_door.close', 1, .8)}")
    fn("power/by_hand", f"""
    execute if entity @s[tag=wl.open] run {bar("No power. You pull it shut by hand", "yellow")}
    execute if entity @s[tag=!wl.open] run {bar("No power. You push it open by hand", "yellow")}
    tag {G}] remove wl.want
    function wl:power/want
    scoreboard players set #up {V} 1
    execute if entity @s[tag=wl.open] run scoreboard players set #up {V} 0
    execute if score #up {V} matches 1 run tag {G},tag=wl.want] add wl.hand
    execute if score #up {V} matches 0 run tag {G},tag=wl.want] remove wl.hand
    function wl:power/gates
    """)

    # ------------------------------------------------------------ sensors: like a switch that is on while a zombie is there, and a while after. wl.hold = half seconds left
    TW, MO = (f"@e[type=minecraft:item_display,tag=wl.d_{k}" for k in P.SENSORS); long = P.SENSE["hold"] * 2; foe = "@e[type=#wl:hostile,tag=!wl.pet,tag=!wl.tread"
    fn("power/sensors", f"""
    scoreboard players set #flip {V} 0
    # first look with all of them, then switch: a row of tripwire goes on and off as one
    {lines(lambda q: f"scoreboard players remove {q},scores={{wl.hold=1..}}] wl.hold 1", (TW, MO))}
    {lines(lambda q: f"execute as {q}] at @s run function wl:power/sense", (TW, MO))}
    {lines(lambda q: f"execute as {q}] at @s run function wl:power/settle", (TW, MO))}
    execute if score #flip {V} matches 1 run function wl:power/again
    """)
    fn("power/sense", f"""
    execute if entity @s[tag=wl.d_motion] if entity {foe},distance=..{P.SENSE['range']}] run scoreboard players set @s wl.hold {long}
    execute if entity @s[tag=wl.d_tripwire] positioned ~-.5 ~-.5 ~-.5 if entity {foe},dx=0,dy=0,dz=0] at @s run function wl:power/trip
    """)
    fn("power/settle", f"""
    execute if score @s wl.hold matches 1.. if entity @s[tag=!wl.on] run return run function wl:power/sensed
    execute if score @s wl.hold matches 0 if entity @s[tag=wl.on] run function wl:power/calm
    """)
    fn("power/sensed", f"scoreboard players set #flip {V} 1\nfunction wl:power/on\n{sound('block.lever.click', '.6', '1.6')}")
    fn("power/calm", f"scoreboard players set #flip {V} 1\nfunction wl:power/off")
    # every piece that touches this one knows it too
    fn("power/trip", f"scoreboard players set @s wl.hold {long}\n" + lines(lambda q: f"execute positioned {q} as {TW},scores={{wl.hold=..{long - 1}}},distance=..0.4] at @s run function wl:power/trip", six))

    # ------------------------------------------------------------ alarm
    A = P.ALARM
    fn("power/ring", "playsound wl:alarm block @a ~ ~ ~ 3")
    fn("power/alarms", f"execute as {M},tag=wl.d_alarm,tag=wl.on] at @s if entity @e[type=#wl:diggers,tag=!wl.tread,distance=..{A['near']},scores={{wl.chase=1..}}] run function wl:power/ring")
    # run as the player a horde wants. An alarm with power hears them early
    fn("horde/bring", f"""
    execute unless entity {M},tag=wl.d_alarm,tag=wl.on,distance=..{A['range']}] run return run function wl:horde/start
    scoreboard players set @s wl.near {A['lead']}
    execute as {M},tag=wl.d_alarm,tag=wl.on,distance=..{A['range']}] at @s run function wl:power/ring
    tellraw @a[distance=..80] {T(f"The alarm! A horde will be here in {A['lead']} seconds.", "red")}
    """)
    fn("horde/wait", f"""
    scoreboard players remove @s wl.near 1
    execute if score @s wl.near matches {A['lead'] // 2} as {M},tag=wl.d_alarm,tag=wl.on,distance=..{A['range']}] at @s run function wl:power/ring
    execute if score @s wl.near matches 0 if entity @s[gamemode=!creative,gamemode=!spectator,tag=!wl.safe] run function wl:horde/start
    """)

    # ------------------------------------------------------------ garage lift: repairs and fills up the nearest vehicle that stands still
    L = P.LIFT
    fn("power/cans_left", f"scoreboard players set #k {V} {P.CAN}\nscoreboard players operation #min {V} = @s wl.tank\nscoreboard players add #min {V} {P.CAN - 1}\nscoreboard players operation #min {V} /= #k {V}")
    fn("power/lift", f"""
    scoreboard players set #lifted {V} 0
    scoreboard players operation #gas {V} = @s wl.tank
    scoreboard players set #pumped {V} 0
    execute as @e[type=minecraft:pig,tag=wl.car,distance=..{L['range']},scores={{wl.spd=0}},sort=nearest] at @s if score #lifted {V} matches 0 run function wl:power/service
    scoreboard players operation @s wl.tank -= #pumped {V}
    """)
    fn("power/service", f"""
    function wl:car/stats
    scoreboard players set #a {V} 0
    execute if score @s wl.hp < #full {V} run scoreboard players set #a {V} 1
    execute if score #gas {V} matches 1.. if entity @s[tag=!wl.ev] if score @s wl.fuel < #tank {V} run scoreboard players add #a {V} 2
    execute if score #a {V} matches 0 run return 0
    scoreboard players set #lifted {V} 1
    execute if score #a {V} matches 1 run function wl:power/mend
    execute if score #a {V} matches 3 run function wl:power/mend
    execute if score #a {V} matches 2.. run function wl:power/pump
    """)
    fn("power/mend", f"""
    execute if score @s wl.hp matches ..-1 run scoreboard players set @s wl.hp 0
    scoreboard players add @s wl.hp {L['fix']}
    execute if score @s wl.hp > #full {V} run scoreboard players operation @s wl.hp = #full {V}
    particle minecraft:electric_spark ~ ~1 ~ .6 .4 .6 .1 6
    scoreboard players operation #odd {V} = #beat {V}
    execute if score #beat {V} matches 0..9 run {sound("block.anvil.use", ".2", "1.6")}
    """)
    fn("power/pump", f"""
    scoreboard players set #pumped {V} {P.CAN // L['pump']}
    scoreboard players operation #pumped {V} < #gas {V}
    scoreboard players operation #t {V} = #can {V}
    scoreboard players set #k {V} {P.CAN}
    scoreboard players operation #t {V} /= #k {V}
    scoreboard players operation #t {V} *= #pumped {V}
    scoreboard players operation @s wl.fuel += #t {V}
    execute if score @s wl.fuel > #tank {V} run scoreboard players operation @s wl.fuel = #tank {V}
    {sound("item.bucket.empty", ".3", ".7")}
    """)

    # ------------------------------------------------------------ charging station and gas pump
    C, G = P.CHARGER, P.PUMP; parked = lambda r, ev: f"@e[type=minecraft:pig,tag=wl.car,tag={ev}wl.ev,tag=!wl.broken,distance=..{r},scores={{wl.spd=0}},sort=nearest"
    fn("power/charge", f"execute as @a[distance=..{gadgets.CHARGE['range']}] at @s run function wl:gad/charge\nscoreboard players set #lifted {V} 0\nexecute as {parked(C['range'], '')}] at @s if score #lifted {V} matches 0 run function wl:power/juice")
    fn("power/juice", f"""
    function wl:car/stats
    execute if score @s wl.fuel >= #tank {V} run return 0
    scoreboard players set #lifted {V} 1
    scoreboard players set #k {V} {C['time']}
    scoreboard players operation #t {V} = #tank {V}
    scoreboard players operation #t {V} /= #k {V}
    scoreboard players add #t {V} 1
    scoreboard players operation @s wl.fuel += #t {V}
    execute if score @s wl.fuel > #tank {V} run scoreboard players operation @s wl.fuel = #tank {V}
    particle minecraft:electric_spark ~ ~1 ~ .5 .4 .5 .05 4
    execute if score #beat {V} matches 0 run {sound("block.beacon.ambient", ".5", ".9")}
    """)
    fn("power/battery", f"scoreboard players set #min {V} -1\nexecute as {parked(C['range'], '')},limit=1] run function wl:power/battery_of")
    fn("power/battery_of", f"function wl:car/stats\nscoreboard players operation #k {V} = #tank {V}\nscoreboard players operation #k {V} /= #100 {V}\nscoreboard players operation #min {V} = @s wl.fuel\nscoreboard players operation #min {V} /= #k {V}")
    fn("power/cans_whole", f"scoreboard players set #k {V} {P.CAN}\nscoreboard players operation #min {V} = @s wl.tank\nscoreboard players operation #min {V} /= #k {V}")
    # fuel comes up from below while it has power, and goes into whatever is parked next to it
    fn("power/serve", f"""
    execute if score @s wl.tank matches ..{G['most'] * P.CAN - 1} run scoreboard players add @s wl.busy 1
    execute if score @s wl.busy matches {G['every']}.. run scoreboard players add @s wl.tank {P.CAN}
    execute if score @s wl.busy matches {G['every']}.. run scoreboard players set @s wl.busy 0
    execute if score @s wl.tank matches {G['most'] * P.CAN}.. run scoreboard players set @s wl.tank {G['most'] * P.CAN}
    execute unless score @s wl.tank matches 1.. run return 0
    scoreboard players set #lifted {V} 0
    scoreboard players set #pumped {V} 0
    scoreboard players operation #gas {V} = @s wl.tank
    execute as {parked(G['range'], '!')}] at @s if score #lifted {V} matches 0 run function wl:power/top_up
    scoreboard players operation @s wl.tank -= #pumped {V}
    """)
    fn("power/top_up", f"function wl:car/stats\nexecute if score @s wl.fuel >= #tank {V} run return 0\nscoreboard players set #lifted {V} 1\nfunction wl:power/pump")
    fn("power/draw_can", f"""
    execute if entity @s[tag=!wl.on] run return run {bar("The pump needs power. Run a cable to it", "yellow")}
    execute unless score @s wl.tank matches {P.CAN}.. run return run {bar("Empty. While it has power, more comes up", "yellow")}
    scoreboard players remove @s wl.tank {P.CAN}
    {pay('empty_can')}
    execute as {WHO} at @s run give @s {arg('fuel_can')}
    {sound("item.bucket.fill", 1, .7)}
    function wl:power/tell
    """)

    # ------------------------------------------------------------ crusher
    O = len(P.CRUSH); C = list(enumerate([*P.CRUSH, *P.REFINE])); one = lambda i, r: f"{pred(r[0])}"
    fn("power/feed", f"scoreboard players set #fed {V} 0\n" + lines(lambda q: f"execute if score #fed {V} matches 0 if items entity {WHO} weapon.mainhand {pred(q[1][0])} run function wl:power/feed_{q[0]}", C[:O]))
    fn("power/feed_oil", f"scoreboard players set #fed {V} 0\n" + lines(lambda q: f"execute if score #fed {V} matches 0 if items entity {WHO} weapon.mainhand {pred(q[1][0])} run function wl:power/feed_{q[0]}", C[O:]))
    for i, (a, need, out, many) in C:
        can = a in P.CANNED      # needs an Empty Can for every batch
        fn(f"power/feed_{i}", f"""
        scoreboard players set #fed {V} 1
        execute if score @s wl.many matches 1.. unless score @s wl.job matches {i} run return run function wl:power/busy
        {f"execute store result score #c {V} run clear {WHO} {pred('empty_can')} 0" if can else ""}
        {f"execute if score #c {V} matches 0 run return run " + bar(f"Bring an {name('empty_can')} for every {need} {name(a)}", "yellow") if can else ""}
        execute store result score #n {V} run clear {WHO} {pred(a)} 0
        scoreboard players set #t {V} 64
        scoreboard players operation #t {V} -= @s wl.many
        scoreboard players operation #n {V} < #t {V}
        scoreboard players set #k {V} {need}
        scoreboard players operation #n {V} /= #k {V}
        {f"scoreboard players operation #n {V} < #c {V}" if can else ""}
        {f"execute store result storage wl:pw c.m int 1 run scoreboard players get #n {V}" if can else ""}
        scoreboard players operation #n {V} *= #k {V}
        execute if score #n {V} matches ..0 if score @s wl.many matches 1.. run return run {bar("It is full", "yellow")}
        execute if score #n {V} matches ..0 run return run {bar(f"It takes {need} at a time", "yellow")}
        execute store result storage wl:pw c.n int 1 run scoreboard players get #n {V}
        function wl:power/take_{i} with storage wl:pw c
        scoreboard players set @s wl.job {i}
        scoreboard players operation @s wl.many += #n {V}
        {sound("block.anvil.land", ".3", "1.6")}
        function wl:power/tell
        """)
        fn(f"power/take_{i}", f"$clear {WHO} {pred(a)} $(n)" + (f"\n$clear {WHO} {pred('empty_can')} $(m)" if can else ""))
        fn(f"power/out_{i}", f"scoreboard players remove @s wl.many {need}\nexecute if score @s wl.many matches ..{need - 1} run scoreboard players set @s wl.many 0\nsummon minecraft:item ~ ~.9 ~ {{PickupDelay:5,Motion:[0d,0.1d,0d],Item:{J({**stack(out), 'count': many})}}}" + (f"\nsummon minecraft:item ~ ~.9 ~ {{PickupDelay:5,Motion:[0.05d,0.1d,0d],Item:{J({**stack('plastic'), 'count': P.PLASTIC})}}}" if a == P.PLASTIC_FROM else ""))
        fn(f"power/spill_{i}", (f"scoreboard players set #k {V} {need}\nscoreboard players operation #c {V} = @s wl.many\nexecute store result storage wl:pw c.m int 1 run scoreboard players operation #c {V} /= #k {V}\n" if can else "") + f"execute store result storage wl:pw c.n int 1 run scoreboard players get @s wl.many\nfunction wl:power/spilt_{i} with storage wl:pw c")
        fn(f"power/spilt_{i}", f"$summon minecraft:item ~ ~ ~ {{PickupDelay:5,Item:{J({**stack(a), **({'id': 'minecraft:coal'} if a == 'coal' else {}), 'count': 'COUNT'}).replace(chr(34) + 'COUNT' + chr(34), '$(n)')}}}" + (f"\n$summon minecraft:item ~ ~ ~ {{PickupDelay:5,Item:{J({**stack('empty_can'), 'count': 'COUNT'}).replace(chr(34) + 'COUNT' + chr(34), '$(m)')}}}" if can else ""))
    fn("power/busy", lines(lambda q: f"execute if score @s wl.job matches {q[0]} run {bar('It is still busy with ' + name(q[1][0]), 'yellow')}", C))
    fn("power/spill", lines(lambda q: f"execute if score @s wl.job matches {q[0]} run function wl:power/spill_{q[0]}", C))
    fn("power/crush", f"""
    scoreboard players add @s wl.busy 1
    execute unless score @s wl.busy matches 2 run {sound("block.grindstone.use", ".5", ".6")}
    execute if score @s wl.busy matches ..{P.CRUSH_TIME - 1} run return 0
    scoreboard players set @s wl.busy 0
    {lines(lambda q: f"execute if score @s wl.job matches {q[0]} run return run function wl:power/out_{q[0]}", C)}
    """)
    fn("power/refine", f"""
    scoreboard players add @s wl.busy 1
    particle minecraft:campfire_cosy_smoke ~.25 ~1.2 ~ 0 0 0 .005 1
    {sound("block.blastfurnace.fire_crackle", ".7", ".7")}
    execute if score @s wl.busy matches ..{P.REFINE_TIME - 1} run return 0
    scoreboard players set @s wl.busy 0
    {lines(lambda q: f"execute if score @s wl.job matches {q[0]} run return run function wl:power/out_{q[0]}", C[O:])}
    """)
    # ------------------------------------------------------------ oil pumps. The beam is three displays around the point it rocks on. They share the number of their machine
    import math
    A, L = P.JACK, P.OIL; size = 2.2; shown = A["time"] // 10; need = L["needs"]
    def pose(tip):
        a = math.radians(tip); q = f"[{math.sin(a / 2):.4f}f,0f,0f,{math.cos(a / 2):.4f}f]"; none = "[0f,0f,0f,1f]"
        go = lambda y, l: f"{{translation:[0f,{y:.4f}f,0f],left_rotation:{l},right_rotation:{none},scale:[{size}f,{size}f,{size}f]}}"
        return dict(frame=go(0, none), beam=go(0, q), rod=go(A["head"] / 16 * math.sin(a), none), arm=go(A["tail"] / 16 * math.sin(a), none))
    fn("oil/new", f"execute rotated as @s positioned ^ ^{A['up'] - .5} ^-{A['away']} run function wl:oil/jack\nscoreboard players operation @e[type=minecraft:item_display,tag=wl.j_new,distance=..6] wl.id = @s wl.id\ntag @e[type=minecraft:item_display,tag=wl.j_new,distance=..6] remove wl.j_new")
    fn("oil/jack", lines(lambda k: f'summon minecraft:item_display ~ ~ ~ {{Tags:["wl.jack","wl.j_{k}","wl.j_new"],item:{{id:"minecraft:music_disc_5",count:1,components:{{"minecraft:item_model":"wl:oil_{k}"}}}},item_display:"none",interpolation_duration:10,transformation:{pose(A["tilt"])[k]}}}', P.JACKS) + "\nexecute as @e[type=minecraft:item_display,tag=wl.j_new,distance=..1] run rotate @s ~180 0")
    fn("oil/gone", f"scoreboard players operation #id {V} = @s wl.id\nexecute as @e[type=minecraft:item_display,tag=wl.jack,distance=..6] if score @s wl.id = #id {V} run kill @s")
    fn("oil/rock", f"""
    scoreboard players add #rock {V} 1
    execute if score #rock {V} matches {shown}.. run scoreboard players set #rock {V} 0
    {lines(lambda i: f"execute if score #rock {V} matches {i} run return run function wl:oil/pose_{i}", range(shown))}
    """)
    for i in range(shown):
        p = pose(A["tilt"] * math.sin(2 * math.pi * i / shown)); fn(f"oil/pose_{i}", lines(lambda k: f"execute as @e[type=minecraft:item_display,tag=wl.j_{k},tag=wl.going] run data merge entity @s {{start_interpolation:0,transformation:{p[k]}}}", [k for k in p if k != "frame"]))
    fn("oil/run", f"""
    scoreboard players operation #id {V} = @s wl.id
    execute as @e[type=minecraft:item_display,tag=wl.jack,distance=..6] if score @s wl.id = #id {V} run tag @s add wl.going
    execute if score @s wl.tank matches ..{L['most'] * P.CAN - 1} run scoreboard players add @s wl.busy 1
    execute if score @s wl.busy matches {L['every']}.. run scoreboard players add @s wl.tank {P.CAN}
    execute if score @s wl.busy matches {L['every']}.. run scoreboard players set @s wl.busy 0
    execute if score #rock {V} matches ..1 run {sound("block.piston.extend", ".5", ".5")}
    playsound wl:engine block @a ~ ~ ~ .5 .6
    particle minecraft:smoke ~.3 ~1.2 ~-.3 .05 .1 .05 .01 4
    execute if score #beat {V} matches 0 if entity @a[distance=..48,gamemode=!creative,gamemode=!spectator,tag=!wl.safe] run function wl:power/noise
    """)
    fn("oil/fix", f"""
    {lines(lambda k: f"execute store result score #{k} {V} run clear {WHO} {pred(k)} 0", need)}
    scoreboard players set #ok {V} 0
    execute {" ".join(f"if score #{k} {V} matches {n}.." for k, n in need.items())} run scoreboard players set #ok {V} 1
    execute if entity @a[tag=wl.who,gamemode=creative] run scoreboard players set #ok {V} 1
    execute if score #ok {V} matches 0 run return run {bar("Broken. Bring " + ", ".join(f"{n} {name(k)}" for k, n in need.items()), "yellow")}
    {lines(lambda q: f"clear @a[tag=wl.who,gamemode=!creative] {pred(q[0])} {q[1]}", need.items())}
    scoreboard players set @s wl.mode 1
    {sound("block.anvil.use", 1, ".7")}
    scoreboard players set #xp {V} {skills.XP['repair'] * 5}
    execute as {WHO} at @s run function wl:skill/gain_building
    function wl:power/solve_now
    execute if entity @s[tag=wl.on] run return run {bar("Rebuilt. It is pumping", "green")}
    title @a[tag=wl.who] actionbar ["",{T("Rebuilt. ", "green")},{T(f"Now it needs {users['oil_pump']} W, run a cable to it", "yellow")}]
    """)
    fn("oil/draw", f"""
    execute unless score @s wl.tank matches {P.CAN}.. run function wl:power/solve_now
    execute unless score @s wl.tank matches {P.CAN}.. if entity @s[tag=wl.on] run return run {bar(f"Nothing yet. A can comes up every {L['every'] // 60} minutes", "yellow")}
    execute unless score @s wl.tank matches {P.CAN}.. run return run {bar(f"Empty. It pumps when it has {users['oil_pump']} W", "yellow")}
    scoreboard players remove @s wl.tank {P.CAN}
    {pay('empty_can')}
    execute as {WHO} at @s run give @s {arg('crude_oil')}
    {sound("item.bucket.fill_lava", 1, .7)}
    function wl:power/tell
    """)
    # rigs from before there were pumps. Seen from one of their barrels: a lamp up on the derrick, a tank next to it, and free ground where the pump goes
    w(DP, "data/wl/tags/block/rig_tank.json", {"values": ["minecraft:white_terracotta", "minecraft:brown_terracotta"]})
    fn("oil/old_rig", "tag @s remove wl.oil\n" + lines(lambda q: f"execute if block ~{q[1][0][0]} ~{P.RIG['lamp']} ~{q[1][0][1]} minecraft:redstone_lamp if block ~{q[1][1][0]} ~ ~{q[1][1][1]} #wl:rig_tank positioned ~{q[1][2][0]} ~ ~{q[1][2][1]} run return run function wl:oil/build_{q[0] // len(P.RIG['barrels'])}", enumerate(P.old_rigs())))
    for r in range(4):
        x, z = P.old_rigs()[r * len(P.RIG["barrels"])][3]; row = lambda i, y=0: f"~{x * i} ~{y} ~{z * i}"
        fn(f"oil/build_{r}", lines(lambda q: f"execute unless block {q} #minecraft:replaceable run return 0", (row(0), row(1), row(3), row(3, 1), row(3, 2), row(6))) + "\n" + lines(lambda i: f"setblock {row(i)} minecraft:polished_blackstone", (1, 6)) + "\n" + lines(lambda y: f"setblock {row(3, y)} minecraft:iron_bars", range(3)) + '\nsummon minecraft:marker ~ ~-.5 ~ {Tags:["wl.put","wl.k_oil_pump"]}')
    R = P.MEDIC
    fn("power/heal", f"""
    execute as @a[distance=..{R['range']},gamemode=!creative,gamemode=!spectator] run function wl:power/heal_one
    """)
    fn("power/heal_one", f"""
    execute store result score #h {V} run attribute @s minecraft:max_health get 10
    execute store result score #n {V} run data get entity @s Health 10
    execute if score #n {V} >= #h {V} run return 0
    effect give @s minecraft:{R['effect'][0]} {R['effect'][2] // 20} {R['effect'][1]} true
    execute at @s run particle minecraft:heart ~ ~2.1 ~ .2 .1 .2 0 1
    """)
    fn("kit_power", "# testing: generators, cables and everything on them\n" + lines(lambda q: f"give @s {arg(q[0]).replace('#minecraft:coals', 'minecraft:coal')} {q[1]}", P.KIT.items()))
    fn("kit_nuke", "# testing: titanium, uranium, the reactor and what goes with it\n" + lines(lambda q: f"give @s {arg(q[0])} {q[1]}", P.KIT_NUKE.items()))

    # ------------------------------------------------------------ resource pack
    model, put = B["MODEL"], B["PUT"]
    for k, im in P.textures().items(): w(RP, f"assets/wl/textures/block/{k}.png", im)
    for k in MACHINES:
        for i in range(4): put(f"{k}_on" + (f"_{i}" if i else ""), model(P.machine(k, True), i))
    import java_sort; java_sort.build(B)
    put("cable_line", model(P.CABLE))
    for k, l in P.JACKS.items(): put(f"oil_{k}", model([([q / size + 8 for q in a], [q / size + 8 for q in b], t) for a, b, t in l]))
