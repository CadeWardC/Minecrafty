"""Java survivors, safe zones, traders, air drops and the hunter helicopter. Called by build_java.py, which passes its helpers."""
import foes as F
import json, math, os
from PIL import Image
import cars as C, people as P

def build(B):
    w, fn, T, J, DP, RP, OV, ITEMS, GUNS = (B[k] for k in ("w", "fn", "T", "J", "DP", "RP", "OV", "ITEMS", "GUNS")); V = "wl.v"
    P.check(B["TABS"])
    ALIVE = "gamemode=!creative,gamemode=!spectator,tag=!wl.safe"; HOME = "predicate=wl:overworld"; R, D, H, S = P.RAIDER, P.DROP, P.HUNTER, P.SAFE["radius"]; KINDS = list(enumerate(P.DROPS.items())); WRECKS = [(i, k, d) for i, (k, d) in KINDS if "wreck" in d]; kind = lambda f: lines(lambda i, q: f"execute if score #dkind {V} matches {i} run {f(*q)}", KINDS)
    zone = f"positioned ~-{S} ~-{S} ~-{S}"; box = f"dx={2 * S - 1},dy={2 * S - 1},dz={2 * S - 1}"; lines = lambda f, xs: "\n".join(f(*x) if isinstance(x, tuple) else f(x) for x in xs)
    dm = lambda *t: "[" + ",".join(t) + "]"; num = lambda n, c="white": f'{{score:{{name:"{n}",objective:"{V}"}},color:"{c}"}}'
    roll = lambda n, lo, hi: f"execute store result score {n} {V} run random value {lo}..{hi}"
    def arg(k): return "minecraft:" + k if k in P.OTHER else B["arg"](k)
    def name(k): return P.OTHER[k][0] if k in P.OTHER else B["name"](k)
    def pred(k): return "minecraft:" + k if k in P.OTHER else f'minecraft:music_disc_5[minecraft:custom_data~{{wl:"{k}"}}]' if k in GUNS else B["pred"](k)

    fn("raid/load", f"""
    scoreboard objectives add wl.calm dummy
    scoreboard objectives add wl.drop trigger
    scoreboard players add #raid {V} 0
    scoreboard players add #drop {V} 0
    scoreboard players add #dkind {V} 0
    scoreboard players add #hunter {V} 0
    scoreboard players set #-1 {V} -1
    scoreboard players set #8 {V} 8
    scoreboard players set #10 {V} 10
    execute unless score #drop_t {V} matches 1.. store result score #drop_t {V} run random value {D['low']}..{D['high']}
    execute unless score #hunt_t {V} matches 1.. store result score #hunt_t {V} run random value {H['low']}..{H['high']}
    """)
    # nothing in here looks for entities every tick unless something is really going on
    fn("raid/tick", f"""
    scoreboard players add #raid {V} 1
    execute if score #raid {V} matches 20.. run scoreboard players set #raid {V} 0
    execute if score #raid {V} matches 3 run function wl:haven/second
    execute if score #raid {V} matches 7 run function wl:raid/second
    execute if score #raid {V} matches 9 as @e[type=minecraft:skeleton,tag=wl.raider] at @s run function wl:raider/think
    execute if score #raid {V} matches 19 as @e[type=minecraft:skeleton,tag=wl.raider] at @s run function wl:raider/think
    execute as @a[tag=wl.safe] at @s as @e[type=minecraft:interaction,tag=wl.shop,distance=..8] if data entity @s interaction at @s run function wl:trade/clicked
    execute if score #drop {V} matches 2 as @e[type=minecraft:item_display,tag=wl.crate] at @s run function wl:drop/fall
    execute if score #hunter {V} matches 1.. as @e[type=minecraft:item_display,tag=wl.hdisp] at @s run function wl:hunter/tick
    """ + lines(lambda i: f"execute if score #raid {V} matches {i} as @e[type=minecraft:interaction,tag=wl.talk] if data entity @s interaction at @s run function wl:survivor/clicked", (1, 6, 11, 16)) + f"""
    execute if score #raid {V} matches 5 as @e[type=minecraft:mannequin,tag=wl.survivor] at @s if entity @a[distance=..{P.SURVIVOR['near']}] run function wl:survivor/think
    execute if score #raid {V} matches 15 as @e[type=minecraft:mannequin,tag=wl.survivor] at @s if entity @a[distance=..{P.SURVIVOR['near']}] run function wl:survivor/think
    execute if score #raid {V} matches 12 as @e[type=minecraft:interaction,tag=wl.talk] at @s unless entity @e[type=minecraft:mannequin,tag=wl.survivor,distance=..1] run kill @s
    """)

    # ------------------------------------------------------------ survivors: a figure that turns and shoots, and a box around it that takes the clicks. Zombies go for whoever hurt them
    N = P.SURVIVOR; FOE = "type=#wl:hostile,tag=!wl.pet,tag=!wl.nap"
    fn("spawn/survivor", f"{roll('#r', 1, N['looks'])}\n" + lines(lambda i: f'execute if score #r {V} matches {i} run summon minecraft:mannequin ~ ~ ~ {{Tags:["wl.survivor"],immovable:1b,hide_description:1b,CustomName:{T(N["name"], "yellow")},CustomNameVisible:1b,Health:{N["hp"]}f,attributes:[{{id:"minecraft:max_health",base:{N["hp"]}}}],profile:{{texture:"wl:entity/survivor_{i}",model:"wide"}},equipment:{{mainhand:{J(B["stack"]("rifle"))}}},drop_chances:{{mainhand:0f}}}}', range(1, N["looks"] + 1)) + '\nsummon minecraft:interaction ~ ~ ~ {Tags:["wl.talk"],width:.9f,height:2f,response:1b}')
    # what the buildings call: a survivor, or a zombie like everywhere else
    fn("car/put_survivor", "function wl:spawn/survivor"); fn("car/put_zombie", "summon minecraft:zombie ~ ~ ~ {PersistenceRequired:1b}")
    fn("survivor/clicked", f"""
    data remove entity @s attack
    execute if entity @s[tag=!wl.gave] run tag @s add wl.gives
    execute store result score #r {V} run random value 0..{len(N['first']) * len(N['lines']) - 1}
    scoreboard players set #q {V} {len(N['first'])}
    execute unless entity @s[tag=wl.gives] run scoreboard players set #q {V} {len(N['lines'])}
    scoreboard players operation #r {V} %= #q {V}
    """ + lines(lambda i, x: f"execute if entity @s[tag=wl.gives] if score #r {V} matches {i} on target run tellraw @s [{T('<Survivor> ', 'yellow')},{T(x)}]", list(enumerate(N["first"]))) + "\n" + lines(lambda i, x: f"execute unless entity @s[tag=wl.gives] if score #r {V} matches {i} on target run tellraw @s [{T('<Survivor> ', 'yellow')},{T(x)}]", list(enumerate(N["lines"]))) + """
    playsound minecraft:entity.villager.ambient neutral @a ~ ~ ~ .7 .85
    execute if entity @s[tag=wl.gives] on target at @s run loot spawn ~ ~.5 ~ loot wl:cache/survivor
    tag @s[tag=wl.gives] add wl.gave
    tag @s remove wl.gives
    data remove entity @s interaction
    """)
    fn("survivor/think", f"""
    scoreboard players remove @s[scores={{wl.pw=1..}}] wl.pw 1
    tag @e[tag=wl.aimed] remove wl.aimed
    tag @e[{FOE},distance=..{N['range']},limit=1,sort=nearest] add wl.aimed
    execute unless entity @e[tag=wl.aimed,distance=..{N['range'] + 1}] run return run execute if entity @a[distance=..7] run rotate @s facing entity @p eyes
    scoreboard players set #sight {V} 0
    scoreboard players set #left {V} {N['range'] * 2 + 4}
    execute positioned ~ ~1.6 ~ facing entity @e[tag=wl.aimed,limit=1] eyes run function wl:survivor/sight
    execute if score #sight {V} matches 0 run return 0
    rotate @s facing entity @e[tag=wl.aimed,limit=1] eyes
    execute unless score @s wl.pw matches 1.. at @s positioned ~ ~1.5 ~ facing entity @e[tag=wl.aimed,limit=1] eyes run function wl:survivor/shoot
    """)
    fn("survivor/sight", f"""
    execute unless block ~ ~ ~ #wl:bullet_pass run return 0
    execute if entity @e[tag=wl.aimed,distance=..2] run return run scoreboard players set #sight {V} 1
    scoreboard players remove #left {V} 1
    execute if score #left {V} matches 1.. positioned ^ ^ ^.5 run function wl:survivor/sight
    """)
    fn("survivor/shoot", f"""
    execute store result score @s wl.pw run random value {N['wait'][0] // 10}..{N['wait'][1] // 10}
    playsound wl:rifle neutral @a ~ ~ ~ 2 1
    particle minecraft:smoke ^ ^ ^1 .03 .03 .03 .01 3
    """ + lines(lambda i: f"particle minecraft:crit ^ ^ ^{i} 0 0 0 0 1", (2, 4, 6)) + f"""
    {roll('#r', 1, 100)}
    execute if score #r {V} matches ..{N['hit']} run damage @e[tag=wl.aimed,limit=1] {N['damage']} wl:raid by @s
    """)

    # ------------------------------------------------------------ safe zones. The building brings a marker for its middle and one for everybody who works there
    fn("haven/second", f"""
    # whoever steers a gadget is not where their body is
    execute as @a[tag=!wl.remote] at @s run function wl:haven/player
    execute as @e[type=minecraft:marker,tag=wl.haven] at @s if entity @a[distance=..64] run function wl:haven/look
    """)
    fn("haven/player", f"""
    scoreboard players set #in {V} 0
    execute {zone} if entity @e[type=minecraft:marker,tag=wl.haven,{box}] run scoreboard players set #in {V} 1
    execute if score #in {V} matches 0 if entity @s[tag=wl.safe] run function wl:haven/leave
    # adventure mode keeps people from building or breaking anything in here. Whoever had survival mode gets it back outside
    execute if score #in {V} matches 0 if score @s wl.calm matches 1 run function wl:haven/free
    execute if score #in {V} matches 0 run return 0
    execute if entity @s[tag=!wl.safe] run function wl:haven/enter
    execute if entity @s[gamemode=survival] run scoreboard players set @s wl.calm 1
    execute if entity @s[gamemode=survival] run gamemode adventure @s
    effect give @s minecraft:resistance 3 4 true
    """)
    fn("haven/enter", f"tag @s add wl.safe\ntitle @s times 10 50 15\ntitle @s subtitle {T('No monsters and no fighting in here', 'gray')}\ntitle @s title {T('Safe Zone', 'green')}")
    fn("haven/leave", f"tag @s remove wl.safe\ntitle @s times 5 30 10\ntitle @s subtitle {T('You left the safe zone', 'yellow')}\ntitle @s title {T('')}")
    fn("haven/free", "scoreboard players set @s wl.calm 0\nexecute if entity @s[gamemode=adventure] run gamemode survival @s")
    fn("haven/look", f"""
    execute if entity @s[tag=!wl.found] if entity @a[distance=..38] run function wl:haven/found
    execute {zone} as @e[type=#wl:hostile,tag=!wl.pet,tag=!wl.hunter,{box}] at @s run function wl:haven/expel
    execute as @e[type=minecraft:marker,tag=wl.post,distance=..40] at @s unless entity @e[type=minecraft:mannequin,tag=wl.person,distance=..1.5] run function wl:haven/person
    execute as @e[type=minecraft:mannequin,tag=wl.person,distance=..40] at @s if entity @a[distance=..9] run rotate @s facing entity @p eyes
    """)
    fn("haven/found", f"""
    tag @s add wl.found
    execute store result score #x {V} run data get entity @s Pos[0]
    execute store result score #z {V} run data get entity @s Pos[2]
    tellraw @a [{{selector:"@p",color:"green"}},{T(" found a safe zone", "green")},{T(" at x ", "gray")},{num('#x')},{T(", z ", "gray")},{num('#z')},{T(". Traders there take Scrap Metal.", "gray")}]
    """)
    # shot by the guards. Nothing drops, so nobody can farm them
    fn("haven/expel", "playsound wl:rifle neutral @a ~ ~ ~ 1.5\nparticle minecraft:crit ~ ~1 ~ .2 .3 .2 .1 12\ntp @s ~ -600 ~\nkill @s")
    who = {**{k: t["name"] for k, t in P.TRADERS.items()}, "guard": "Guard"}
    fn("haven/person", "kill @e[type=minecraft:interaction,tag=wl.shop,distance=..1.5]\n" + lines(lambda k: f"execute if entity @s[tag=wl.w_{k}] run function wl:haven/make_{k}", who))
    for k, n in who.items():
        fn(f"haven/make_{k}", f'summon minecraft:mannequin ~ ~ ~ {{Tags:["wl.person","wl.w_{k}"],Invulnerable:1b,immovable:1b,hide_description:1b,CustomName:{T(n)},CustomNameVisible:{int(k != "guard")}b,profile:{{texture:"wl:entity/{k}",model:"wide"}}' + (f',equipment:{{mainhand:{J(B["stack"]("rifle"))}}}}}' if k == "guard" else f'}}\nsummon minecraft:interaction ~ ~ ~ {{Tags:["wl.shop","wl.w_{k}"],width:.9f,height:2f,response:1b}}'))

    # ------------------------------------------------------------ trading. Clicks arrive as /trigger wl.use: 200+ = buy, 260+ = the page of a trader, 300 = selling, 301+ = sell
    btn, dialog = B["btn"], B["dialog"]; kinds = list(P.TRADERS); sells = [(k, *o) for k, t in P.TRADERS.items() for o in t["sells"]]; many = lambda k, n: (f"{n} " if n > 1 else "") + name(k); scrap = B["pred"]("scrap")
    near = lambda k="": f"entity @e[type=minecraft:interaction,tag=wl.shop{',tag=wl.w_' + k if k else ''},distance=..7]"
    fn("trade/clicked", "data remove entity @s attack\n" + lines(lambda k: f"execute if entity @s[tag=wl.w_{k}] on target at @s run function wl:trade/hello_{k}", kinds) + "\ndata remove entity @s interaction")
    count = f"execute store result score #scrap {V} store result storage wl:ui t.scrap int 1 run clear @s {scrap} 0"
    msg = lambda text, col: f"data modify storage wl:ui t.msg set value {J(text)}\ndata modify storage wl:ui t.col set value \"{col}\""
    out = ["scoreboard players operation #use " + V + " = @s wl.use", "scoreboard players set @s wl.use 0", f"execute unless {near()} run return run dialog clear @s", msg(" ", "gray")]
    first = 0
    for t, (k, d) in enumerate(P.TRADERS.items()):
        mine = [(i, o) for i, (q, *o) in enumerate(sells) if q == k]; lo, hi = 200 + mine[0][0], 200 + mine[-1][0]
        fn(f"trade/hello_{k}", msg(" ", "gray") + f"\nfunction wl:trade/page_{k}")
        fn(f"trade/page_{k}", count + "\n" + lines(lambda i, o: f'data modify storage wl:ui t.c{i} set value "dark_gray"\nexecute if score #scrap {V} matches {o[2]}.. run data modify storage wl:ui t.c{i} set value "white"', mine) + f"\nfunction wl:trade/show_{k} with storage wl:ui t")
        fn(f"trade/show_{k}", "$" + dialog(T(d["name"], "gold", bold=True), [T('"' + d["hello"] + '"', "gray"), "[" + T("You have ", "gray") + ',{text:"$(scrap) Scrap Metal",color:"yellow"}]', '{text:"$(msg)",color:"$(col)"}'],
            [btn(f'{{text:{J(many(o[0], o[1]) + f"  -  {o[2]} scrap")},color:"$(c{i})"}}', 200 + i, T(f"Costs {o[2]} Scrap Metal", "gray")) for i, o in mine] + [btn(T("Sell your things", "green"), 300, T("They pay in Scrap Metal", "gray"))], 2, f'{{label:{T("Close")}}}'))
        out += [f"execute if score #use {V} matches {lo}..{hi} if {near(k)} run function wl:trade/buy_{k}", f"execute if score #use {V} matches {260 + t} if {near(k)} run function wl:trade/page_{k}"]
        fn(f"trade/buy_{k}", count + "\n" + lines(lambda i, o: f"execute if score #use {V} matches {200 + i} run function wl:trade/buy{i}", mine) + f"\nfunction wl:trade/page_{k}")
        for i, (item, n, price) in mine:
            fn(f"trade/buy{i}", f"""
            execute if score #scrap {V} matches ..{price - 1} run return run function wl:trade/poor
            clear @s {scrap} {price}
            give @s {arg(item)} {n}
            {msg("Bought " + many(item, n), "green")}
            playsound minecraft:entity.experience_orb.pickup player @s ~ ~ ~ .5 1.2
            """)
    fn("trade/poor", msg("You don't have enough Scrap Metal", "red") + "\nplaysound minecraft:block.dispenser.fail player @s ~ ~ ~ .6 1")
    out += [f"execute if score #use {V} matches 300 run function wl:trade/sell"] + [f"execute if score #use {V} matches {301 + i} run function wl:trade/sell{i}" for i in range(len(P.BUYS))]
    fn("trade/click", "\n".join(out))
    fn("trade/sell", count + "\n" + lines(lambda i, o: f'data modify storage wl:ui t.c{i} set value "dark_gray"\nexecute store result score #n {V} run clear @s {pred(o[0])} 0\nexecute if score #n {V} matches {o[1]}.. run data modify storage wl:ui t.c{i} set value "white"', list(enumerate(P.BUYS))) + "\nfunction wl:trade/show_sell with storage wl:ui t")
    fn("trade/show_sell", "$" + dialog(T("Sell", "gold", bold=True), ["[" + T("You have ", "gray") + ',{text:"$(scrap) Scrap Metal",color:"yellow"}]', '{text:"$(msg)",color:"$(col)"}'], [btn(f'{{text:{J(many(k, n) + f"  for {p} scrap")},color:"$(c{i})"}}', 301 + i, T(f"You get {p} Scrap Metal", "gray")) for i, (k, n, p) in enumerate(P.BUYS)], 2, f'{{label:{T("Close")}}}'))
    for i, (k, n, p) in enumerate(P.BUYS):
        fn(f"trade/sell{i}", f"""
        execute store result score #n {V} run clear @s {pred(k)} 0
        execute if score #n {V} matches {n}.. run function wl:trade/sold{i}
        execute if score #n {V} matches ..{n - 1} run {msg("You need " + many(k, n), "red").split(chr(10))[0]}
        execute if score #n {V} matches ..{n - 1} run {msg("", "red").split(chr(10))[1]}
        function wl:trade/sell
        """)
        # the plainest gun goes first: empty with nothing on it, then loaded, then one with parts
        bare = lambda x="": f'minecraft:music_disc_5[minecraft:custom_data~{{wl:"{k}",gun:{{scope:"none",mz:"none",rail:"none",mg:"none",tr:"none",ch:"none"{x}}}}}]'
        gone = f"scoreboard players set #n {V} 0\nexecute store result score #n {V} run clear @s {bare(',ammo:0')} 1\nexecute if score #n {V} matches 0 store result score #n {V} run clear @s {bare()} 1\nexecute if score #n {V} matches 0 run clear @s {pred(k)} 1" if k in GUNS else f"clear @s {pred(k)} {n}"
        fn(f"trade/sold{i}", f"{gone}\ngive @s {B['arg']('scrap')} {p}\n{msg(f'Sold {many(k, n)} for {p} Scrap Metal', 'green')}\nplaysound minecraft:entity.experience_orb.pickup player @s ~ ~ ~ .5 1.2")

    # ------------------------------------------------------------ the clock for air drops and the hunter
    fn("raid/second", f"""
    execute store result score #diff {V} run difficulty
    scoreboard players enable @a wl.drop
    execute as @a[scores={{wl.drop=1..}}] at @s run function wl:drop/where
    execute if score #drop {V} matches 1.. run function wl:drop/second
    execute if score #hunter {V} matches 1.. run function wl:hunter/second
    # left over from something that ended while this place wasn't loaded
    execute unless score #drop {V} matches 2 run kill @e[type=minecraft:item_display,tag=wl.crate]
    execute if score #drop {V} matches 0..1 run kill @e[type=minecraft:item_display,tag=wl.crashed]
    execute if score #drop {V} matches 0 as @e[type=minecraft:zombie,tag=wl.dguard] run function wl:drop/stray
    # nobody came for it: the raiders took what was in it
    execute if score #drop {V} matches 0 at @e[type=minecraft:marker,tag=wl.drop] if data block ~ ~ ~ LootTable run function wl:drop/missed
    execute if score #drop {V} matches 0 run kill @e[type=minecraft:marker,tag=wl.drop]
    execute if score #drop {V} matches 0 as @e[type=minecraft:skeleton,tag=wl.raider,tag=!wl.foe] run data merge entity @s {{PersistenceRequired:0b}}
    execute if score #hunter {V} matches 0 as @e[type=minecraft:item_display,tag=wl.hdisp] at @s run function wl:hunter/gone
    execute if score #diff {V} matches 0 run return 0
    execute unless entity @a[{ALIVE},{HOME}] run return 0
    scoreboard players remove #drop_t {V} 1
    execute if score #drop_t {V} matches ..0 run function wl:drop/due
    # it leaves newcomers alone: only those who have been alive for a day are worth the fuel
    execute unless entity @a[{ALIVE},{HOME},scores={{wl.lived={H['lived']}..}}] run return 0
    scoreboard players remove #hunt_t {V} 1
    execute if score #hunt_t {V} matches ..0 run function wl:hunter/due
    """)
    fn("drop/due", f"{roll('#drop_t', D['low'], D['high'])}\nexecute as @r[{ALIVE},{HOME}] at @s run function wl:drop/call")
    fn("hunter/due", f"{roll('#hunt_t', H['low'], H['high'])}\nexecute as @r[{ALIVE},{HOME},scores={{wl.lived={H['lived']}..}}] at @s run function wl:hunter/call")

    # ------------------------------------------------------------ air drops. #drop: 1 = on its way, 2 = falling, 3 = on the ground, 4 = somebody has it
    def call(path, lo, hi, side): fn(path, f"""
    execute if score #drop {V} matches 1..3 run return run title @s actionbar {T("There already is a supply drop", "yellow")}
    execute if score #drop {V} matches 4 run function wl:drop/clear
    execute store result score #drop_x {V} run data get entity @s Pos[0]
    execute store result score #drop_z {V} run data get entity @s Pos[2]
    {roll('#a', lo, hi)}
    {roll('#b', -side, side)}
    {roll('#r', 0, 3)}
    execute if score #r {V} matches 1 run scoreboard players operation #a {V} *= #-1 {V}
    execute if score #r {V} matches 3 run scoreboard players operation #a {V} *= #-1 {V}
    execute if score #r {V} matches ..1 run scoreboard players operation #a {V} >< #b {V}
    scoreboard players operation #drop_x {V} += #a {V}
    scoreboard players operation #drop_z {V} += #b {V}
    scoreboard players set #drop {V} 1
    scoreboard players set #drop_left {V} {D['stay']}
    execute as @a[{HOME}] at @s run function wl:drop/tell
    """)
    call("drop/far_off", D["near"], 145, 65); call("drop/close_by", 12, 18, 8)
    total = sum(d["weight"] for d in P.DROPS.values()); below = [sum(d["weight"] for d in list(P.DROPS.values())[:i]) for i in range(len(P.DROPS))]
    fn("drop/call", f"execute if score #drop {V} matches 1..3 run return run function wl:drop/far_off\n{roll('#r', 1, total)}\n" + lines(lambda i, q: f"execute if score #r {V} matches {below[i] + 1}..{below[i] + q[1]['weight']} run scoreboard players set #dkind {V} {i}", KINDS) + "\nfunction wl:drop/far_off")
    # for testing: it comes at once and close by, in Creative too, and one that is still on its way makes room
    peace = f"execute store result score #diff {V} run difficulty\nexecute if score #diff {V} matches 0 run return run tellraw @s {T('Not on Peaceful', 'red')}\nexecute if entity @s[tag=wl.safe] run return run tellraw @s {T('Not in a safe zone', 'red')}\nexecute unless dimension minecraft:overworld run return run tellraw @s {T('Only in the Overworld', 'red')}\n"
    for i, (k, d) in KINDS: fn("airdrop" if k == "crate" else f"crash_{k}", f"# testing: {d['name']}\n" + peace + f"""execute if score #drop {V} matches 1 run function wl:drop/clear
    execute if score #drop {V} matches 2..3 run return run tellraw @s {T("There already is a supply drop", "red")}
    scoreboard players set #dkind {V} {i}
    function wl:drop/close_by
    execute store result storage wl:raid d.x int 1 run scoreboard players get #drop_x {V}
    execute store result storage wl:raid d.z int 1 run scoreboard players get #drop_z {V}
    function wl:drop/arrive with storage wl:raid d
    """)
    fn("drop/find", f"""
    # how far and which way it is from here
    execute store result score #dx {V} run data get entity @s Pos[0]
    execute store result score #dz {V} run data get entity @s Pos[2]
    scoreboard players operation #dx {V} *= #-1 {V}
    scoreboard players operation #dz {V} *= #-1 {V}
    scoreboard players operation #dx {V} += #drop_x {V}
    scoreboard players operation #dz {V} += #drop_z {V}
    data modify storage wl:raid d.ew set value ""
    data modify storage wl:raid d.ns set value ""
    scoreboard players operation #ax {V} = #dx {V}
    execute if score #ax {V} matches ..-1 run scoreboard players operation #ax {V} *= #-1 {V}
    scoreboard players operation #az {V} = #dz {V}
    execute if score #az {V} matches ..-1 run scoreboard players operation #az {V} *= #-1 {V}
    scoreboard players operation #far {V} = #ax {V}
    scoreboard players operation #far {V} > #az {V}
    scoreboard players operation #lo {V} = #ax {V}
    scoreboard players operation #lo {V} < #az {V}
    # one side matters only if it is at least four tenths of the other
    scoreboard players operation #q {V} = #far {V}
    scoreboard players operation #q {V} *= #4 {V}
    scoreboard players operation #q {V} /= #10 {V}
    execute if score #dx {V} matches 1.. if score #ax {V} >= #q {V} run data modify storage wl:raid d.ew set value "east"
    execute if score #dx {V} matches ..-1 if score #ax {V} >= #q {V} run data modify storage wl:raid d.ew set value "west"
    execute if score #dz {V} matches 1.. if score #az {V} >= #q {V} run data modify storage wl:raid d.ns set value "south"
    execute if score #dz {V} matches ..-1 if score #az {V} >= #q {V} run data modify storage wl:raid d.ns set value "north"
    scoreboard players operation #lo {V} *= #4 {V}
    scoreboard players operation #lo {V} /= #10 {V}
    scoreboard players operation #far {V} += #lo {V}
    scoreboard players add #far {V} 5
    scoreboard players operation #far {V} /= #10 {V}
    scoreboard players operation #far {V} *= #10 {V}
    """)
    # which way goes in as a macro: a text component would show it in quotes
    here = f'{num("#far")},{{text:" blocks $(ns)$(ew)",color:"white"}},{T(" of you (x ", "gray")},{num("#drop_x")},{T(", z ", "gray")},{num("#drop_z")},{T(")", "gray")}'
    fn("drop/tell", f"function wl:drop/find\nexecute if score #far {V} matches 400.. run return 0\n" + kind(lambda k, d: f"function wl:drop/tell_{k} with storage wl:raid d") + "\n" + kind(lambda k, d: "playsound wl:boom master @s ~ ~ ~ .6 .6" if "wreck" in d else "playsound wl:prop master @s ~ ~ ~ .8"))
    for _, (k, d) in KINDS: fn(f"drop/tell_{k}", f"$tellraw @s [\"\",{T(d['name'] + '! ', 'gold', bold=True)},{T(d['text'] + ' ', 'gray')},{here},{T('. ' + d['who'] + '. Danger: ', 'gray')},{T(d['danger'], d['color'])}]")
    fn("drop/where", f"scoreboard players set @s wl.drop 0\nexecute unless score #drop {V} matches 1..3 run return run tellraw @s {T('There is no air drop right now', 'gray')}\nfunction wl:drop/find\n" + kind(lambda k, d: f"function wl:drop/where_{k} with storage wl:raid d"))
    for _, (k, d) in KINDS: fn(f"drop/where_{k}", f"$tellraw @s [{T('The ' + d['the'] + ' is ', 'gray')},{here}]")
    fn("drop/second", f"""
    scoreboard players remove #drop_left {V} 1
    execute if score #drop {V} matches 1 run function wl:drop/wait
    execute if score #drop {V} matches 3 as @e[type=minecraft:marker,tag=wl.drop] at @s run function wl:drop/lies
    execute if score #drop {V} matches 1..3 if score #drop_left {V} matches ..0 run return run function wl:drop/over
    execute if score #drop {V} matches 4 if score #drop_left {V} matches ..0 run function wl:drop/clear
    """)
    fn("drop/over", kind(lambda k, d: f"tellraw @a[{HOME}] {T('Nothing is left of the ' + d['the'] + '.' if 'wreck' in d else 'The air drop is gone.', 'gray')}") + "\nfunction wl:drop/clear")
    fn("drop/missed", "data remove block ~ ~ ~ LootTable\nsetblock ~ ~ ~ minecraft:air")
    fn("drop/clear", f"scoreboard players set #drop {V} 0")
    fn("drop/wait", f"""
    execute if score #diff {V} matches 0 run return 0
    scoreboard players set #near {V} 0
    execute as @a[{ALIVE},{HOME}] at @s run function wl:drop/close
    execute if score #near {V} matches 0 run return 0
    execute store result storage wl:raid d.x int 1 run scoreboard players get #drop_x {V}
    execute store result storage wl:raid d.z int 1 run scoreboard players get #drop_z {V}
    function wl:drop/arrive with storage wl:raid d
    """)
    fn("drop/close", f"function wl:drop/find\nexecute if score #ax {V} matches ..{D['close']} if score #az {V} matches ..{D['close']} run scoreboard players set #near {V} 1\n# smoke is seen from farther away\nexecute if score #dkind {V} matches 1.. if score #ax {V} matches ..{D['seen']} if score #az {V} matches ..{D['seen']} run scoreboard players set #near {V} 1")
    fn("drop/arrive", "$execute in minecraft:overworld positioned $(x) 0 $(z) if loaded ~ ~ ~ run function wl:drop/land")
    spots = [(0, 0), (9, 0), (-9, 0), (0, 9), (0, -9), (7, 7), (-7, -7), (7, -7), (-7, 7)]
    fn("drop/land", f"""
    # the lowest of a few places, so it lands in the street and not on a skyscraper
    kill @e[type=minecraft:marker,tag=wl.drop]
    scoreboard players set #low {V} 9999
    """ + lines(lambda x, z: f'execute positioned ~{x} ~ ~{z} positioned over motion_blocking_no_leaves run summon minecraft:marker ~ ~ ~ {{Tags:["wl.dspot"]}}', spots) + f"""
    execute as @e[type=minecraft:marker,tag=wl.dspot] store result score @s wl.y run data get entity @s Pos[1]
    execute as @e[type=minecraft:marker,tag=wl.dspot] run scoreboard players operation #low {V} < @s wl.y
    execute as @e[type=minecraft:marker,tag=wl.dspot] if score @s wl.y = #low {V} run tag @s add wl.dlow
    tag @e[type=minecraft:marker,tag=wl.dlow,limit=1] add wl.drop
    tag @e[type=minecraft:marker,tag=wl.drop] remove wl.dspot
    kill @e[type=minecraft:marker,tag=wl.dspot]
    # not on top of a safe zone: then another one comes soon
    execute at @e[type=minecraft:marker,tag=wl.drop] if entity @e[type=minecraft:marker,tag=wl.haven,distance=..60] run scoreboard players set #drop_t {V} 15
    execute at @e[type=minecraft:marker,tag=wl.drop] if entity @e[type=minecraft:marker,tag=wl.haven,distance=..60] run return run function wl:drop/clear
    scoreboard players set #drop {V} 2
    execute store result score #drop_x {V} run data get entity @e[type=minecraft:marker,tag=wl.drop,limit=1] Pos[0]
    execute store result score #drop_z {V} run data get entity @e[type=minecraft:marker,tag=wl.drop,limit=1] Pos[2]
    execute at @e[type=minecraft:marker,tag=wl.drop] run function wl:drop/open
    """)
    fn("drop/open", f"""
    execute store result score #n {V} if entity @a[{ALIVE},distance=..64]
    execute if score #dkind {V} matches 0 run function wl:drop/chute
    """ + lines(lambda i, k, d: f"execute if score #dkind {V} matches {i} run function wl:drop/wreck_{k}", WRECKS) + "\n" + kind(lambda k, d: f"function wl:drop/guard_{k}"))
    # who waits there: one more group for every other player close by
    for _, (k, d) in KINDS:
        them = [q for q, n in d["guards"].items() for _ in range(n)]; first = len(them); who, n = d["more"]; at = lambda i: "positioned ~{} ~ ~{} positioned over motion_blocking_no_leaves".format(*P.ring(i))
        fn(f"drop/guard_{k}", lines(lambda i, q: f"execute {at(i)} run function wl:spawn/{q}", list(enumerate(them))) + "\n" + lines(lambda i: f"execute if score #n {V} matches {2 + (i - first) // n}.. {at(i)} run function wl:spawn/{who}", range(first, d["most"]))
            + ("" if "raider" in d["guards"] else "\nexecute as @e[type=minecraft:zombie,tag=wl.typed,tag=!wl.dguard,distance=..14] run function wl:drop/stays"))
    fn("drop/stays", "tag @s add wl.dguard\ndata merge entity @s {PersistenceRequired:1b}")
    fn("drop/stray", "tag @s remove wl.dguard\ndata merge entity @s {PersistenceRequired:0b}")
    # the aircraft next to its barrel, nose away from it, where the ground is about as high
    turn = lambda ax, deg: [math.sin(math.radians(deg) / 2) if q == ax else 0 for q in "xyz"] + [math.cos(math.radians(deg) / 2)]
    def both(p, q): (a, b, c, d), (e, f, g, h) = p, q; return [d * e + a * h + b * g - c * f, d * f - a * g + b * h + c * e, d * g + a * f - b * e + c * h, d * h - a * e - b * f - c * g]
    for _, k, d in WRECKS:
        g = C.CARS[d["wreck"]]["grow"]; tilt = ",".join(f"{x:.4f}f" for x in both(turn("x", d["pitch"]), turn("z", d["roll"])))
        fn(f"drop/wreck_{k}", f"scoreboard players set #ok {V} 0\n" + lines(lambda yaw: f"execute if score #ok {V} matches 0 rotated {yaw} 0 positioned ^ ^ ^{d['off']} positioned over motion_blocking_no_leaves if entity @e[type=minecraft:marker,tag=wl.drop,distance=..{math.hypot(d['off'], 2.2) + .05:.2f}] run function wl:drop/crash_{k}", (0, 90, 180, 270)) + f"\nexecute if score #ok {V} matches 0 rotated 0 0 run function wl:drop/crash_{k}\nfunction wl:drop/barrel")
        fn(f"drop/crash_{k}", f"""
        scoreboard players set #ok {V} 1
        summon minecraft:item_display ~ ~ ~ {{Tags:["wl.crashed","wl.new"],view_range:4f,brightness:{{sky:12,block:3}},item:{{id:"minecraft:music_disc_5",count:1,components:{{"minecraft:item_model":"wl:{d['loot']}"}}}},item_display:"none",transformation:{{left_rotation:[{tilt}],right_rotation:[0f,0f,0f,1f],translation:[0f,{g / 2 - d['sink']:.2f}f,0f],scale:[{g}f,{g}f,{g}f]}}}}
        tp @e[type=minecraft:item_display,tag=wl.new,distance=..1] ~ ~ ~ ~ 0
        tag @e[type=minecraft:item_display,tag=wl.new,distance=..1] remove wl.new
        particle minecraft:explosion_emitter ~ ~1 ~ 0 0 0 0 1 force
        playsound wl:boom ambient @a ~ ~ ~ 4 .8
        """)
    fn("drop/chute", f"""
    summon minecraft:item_display ~ ~{D['height']} ~ {{Tags:["wl.crate"],teleport_duration:2,view_range:3f,item:{{id:"minecraft:music_disc_5",count:1,components:{{"minecraft:item_model":"wl:airdrop"}}}},item_display:"none",transformation:{{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,1f,0f],scale:[2f,2f,2f]}}}}
    """)
    fn("drop/fall", f"tp @s ~ ~-.22 ~\nexecute unless entity @e[type=minecraft:marker,tag=wl.drop,distance=..64] run return run function wl:drop/lost\nexecute if entity @e[type=minecraft:marker,tag=wl.drop,distance=..0.4] run function wl:drop/down")
    fn("drop/lost", f"kill @s\nfunction wl:drop/clear")
    fn("drop/down", "kill @s\nfunction wl:drop/barrel\nplaysound minecraft:block.anvil.land block @a ~ ~ ~ 1.5 .7")
    fn("drop/barrel", f"scoreboard players set #drop {V} 3\n" + kind(lambda k, d: f'execute at @e[type=minecraft:marker,tag=wl.drop,limit=1] run setblock ~ ~ ~ minecraft:barrel[facing=up]{{LootTable:"wl:cache/{d["loot"]}",CustomName:"{d["name"]}"}}'))
    fn("drop/lies", f"execute at @e[type=minecraft:item_display,tag=wl.crashed,distance=..12] run particle minecraft:flame ~ ~1 ~ 1.4 .5 1.4 .01 6 force\nexecute at @e[type=minecraft:item_display,tag=wl.crashed,distance=..12] run particle minecraft:campfire_cosy_smoke ~ ~1.5 ~ .8 .3 .8 .02 3 force\nparticle minecraft:campfire_signal_smoke ~ ~1 ~ 0 1 0 .07 0 force\nparticle minecraft:campfire_signal_smoke ~ ~2 ~ .1 .5 .1 .01 3 force\nexecute if block ~ ~ ~ minecraft:barrel run return 0\nfunction wl:drop/done")
    fn("drop/done", f"scoreboard players set #drop {V} 4\nscoreboard players set #drop_left {V} 300")
    for root, key in (("", "loot_table"), (OV + "/", "loot_tables")): w(DP, root + "data/wl/advancement/airdrop.json", {"criteria": {k: {"trigger": "minecraft:player_generates_container_loot", "conditions": {key: f"wl:cache/{d['loot']}"}} for _, (k, d) in KINDS}, "requirements": [list(P.DROPS)], "rewards": {"function": "wl:drop/looted"}})
    fn("drop/looted", f"advancement revoke @s only wl:airdrop\nexecute if score #drop {V} matches 3 run function wl:drop/done\n" + kind(lambda k, d: f"scoreboard players set #xp {V} {d['xp']}") + "\nfunction wl:skill/gain_scavenging\n" + kind(lambda k, d: f"tellraw @a[{HOME}] [{{selector:\"@s\",color:\"gold\"}},{T(' cleaned out the ' + d['the'] + '.' if 'wreck' in d else ' got the air drop.', 'gold')}]"))

    # ------------------------------------------------------------ raiders: skeletons in clothes that cover all of them, with a gun
    worn = lambda slot, who="raider": {"id": "minecraft:music_disc_5", "count": 1, "components": {"minecraft:equippable": {"slot": slot, "asset_id": f"wl:{who}", "damage_on_hurt": False}, "!minecraft:jukebox_playable": {}}}
    def raider(who, R):
        nbt = J({"DeathLootTable": f"wl:entities/{who}", "CustomName": R["name"], "equipment": {**{s: worn(s, who) for s in ("head", "chest", "legs")}, "mainhand": B["stack"](R.get("gun") or ("rifle" if who == "raider" else "lmg"))}, "drop_chances": {s: 0.0 for s in ("head", "chest", "legs", "mainhand")}, "attributes": [{"id": "minecraft:" + a, "base": b} for a, b in dict(max_health=R["hp"], movement_speed=R["speed"], attack_damage=3, follow_range=32, knockback_resistance=R.get("knock", 0 if who == "raider" else .7), armor=round(R.get("tough", 0) * 32), armor_toughness=8 if "tough" in R else 0).items()]})
        fn(f"spawn/{who}", f"summon minecraft:skeleton ~ ~ ~ {nbt[:-1]},Tags:[\"wl.raider\"{'' if who == 'raider' else ',' + J('wl.' + who)}{',' + J('wl.foe') if who in F.BANDITS else ''}],Health:{R['hp']}f,Silent:1b,CanPickUpLoot:0b,PersistenceRequired:1b}}")
        for root in ("", OV + "/"): w(DP, f"{root}data/wl/loot_table/entities/{who}.json", {"type": "minecraft:entity", "pools": [B["pool"](*x, bool(root)) for x in R["loot"]]})
        fn(f"raider/think_{who}", f"""
        scoreboard players remove @s[scores={{wl.pw=1..}}] wl.pw 1
        scoreboard players set #seen {V} 0
        execute on target if entity @s[type=minecraft:player,{ALIVE}] run function wl:mob/prey
        execute if score #seen {V} matches 0 run return run execute unless entity @s[tag=wl.sentry] run attribute @s minecraft:movement_speed base set {R['speed']}
        scoreboard players set #sight {V} 0
        scoreboard players set #left {V} {R['range'] * 2 + 6}
        execute anchored eyes positioned ^ ^ ^ facing entity @a[tag=wl.prey,limit=1] eyes run function wl:mob/sight
        # it stops at a distance and shoots from there
        execute unless entity @s[tag=wl.sentry] run attribute @s minecraft:movement_speed base set {R['speed']}
        execute if score #sight {V} matches 1 if entity @a[tag=wl.prey,distance=..13] run attribute @s minecraft:movement_speed base set 0
        execute if score #sight {V} matches 1 unless score @s wl.pw matches 1.. if entity @a[tag=wl.prey,distance=..{R['range']}] anchored eyes positioned ^ ^ ^ facing entity @a[tag=wl.prey,limit=1] eyes run function wl:raider/shoot_{who}
        tag @a[tag=wl.prey] remove wl.prey
        """)
        fn(f"raider/shoot_{who}", f"""
        execute store result score @s wl.pw run random value {R['wait'][0] // 10}..{R['wait'][1] // 10}
        playsound wl:rifle hostile @a ~ ~ ~ 2 .9
        {flash}
        {roll('#r', 1, 100)}
        execute if score #r {V} matches ..{R['hit']} run return run damage @a[tag=wl.prey,limit=1] {R['damage']} wl:raid by @s
        execute at @a[tag=wl.prey,limit=1] run playsound minecraft:block.stone.hit hostile @a ~ ~ ~ .7 1.8
        """)
    flash = "particle minecraft:smoke ^ ^ ^1 .03 .03 .03 .01 3\n" + "\n".join(f"particle minecraft:crit ^ ^ ^{i} 0 0 0 0 1" for i in (2, 4, 6, 8))
    fn("raider/think", "" + "".join(f"execute if entity @s[tag=wl.{k}] run return run function wl:raider/think_{k}\n" for k in ("heavy", "bandit", "warlord")) + "function wl:raider/think_raider")
    for who, R in (("raider", P.RAIDER), ("heavy", P.HEAVY), *((k, r) for k, r in F.BANDITS.items() if "gun" in r)): raider(who, R)
    w(DP, "data/wl/damage_type/raid.json", {"message_id": "wl.raid", "scaling": "never", "exhaustion": 0.1})

    # ------------------------------------------------------------ the hunter: an unseen ravager takes the bullets, a model of the helicopter flies. #hunter: 1 = hunting, 2 = leaving, 3 = going down
    HULL = "@e[type=minecraft:ravager,tag=wl.hunter,distance=..16,limit=1]"; prey = "@e[type=minecraft:player,tag=wl.hprey,limit=1]"; away = lambda s: f"tp @s ~ -600 ~\nkill @s"
    fn("hunter/call", f"""
    execute if score #hunter {V} matches 1.. run return run title @s actionbar {T("It is already out there", "yellow")}
    tag @a remove wl.hprey
    tag @s add wl.hprey
    execute store result storage wl:raid h.yaw int 1 run random value 0..359
    function wl:hunter/spot with storage wl:raid h
    """)
    fn("hunter", "# testing: sends the helicopter after you, in Creative too\n" + peace + "tag @a remove wl.htest\ntag @s add wl.htest\nfunction wl:hunter/call")
    # land that far out may not be loaded: then it comes in closer
    fn("hunter/spot", "\n".join(f"$execute rotated $(yaw) 0 positioned ^ ^ ^{r} positioned ~ ~23 ~ if loaded ~ ~ ~ run return run function wl:hunter/start" for r in (38, 30, 22)))
    look = f'item:{{id:"minecraft:music_disc_5",count:1,components:{{"minecraft:item_model":"wl:hunter"}}}},item_display:"none",view_range:3f,transformation:{{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,{C.CARS["heli"]["grow"] / 2}f,0f],scale:[{C.CARS["heli"]["grow"]}f,{C.CARS["heli"]["grow"]}f,{C.CARS["heli"]["grow"]}f]}}'
    fn("hunter/start", f"""
    execute unless block ~ ~ ~ #wl:bullet_pass positioned over motion_blocking positioned ~ ~8 ~ run return run function wl:hunter/make
    function wl:hunter/make
    """)
    fn("hunter/make", f"""
    summon minecraft:item_display ~ ~ ~ {{Tags:["wl.hdisp"],teleport_duration:2,{look}}}
    summon minecraft:ravager ~ ~ ~ {{Tags:["wl.hunter"],NoAI:1b,NoGravity:1b,Silent:1b,PersistenceRequired:1b,CustomName:"{H['name']}",DeathLootTable:"minecraft:empty",attributes:[{{id:"minecraft:max_health",base:{H['hp']}}},{{id:"minecraft:knockback_resistance",base:1}}],Health:{H['hp']}f,active_effects:[{{id:"minecraft:invisibility",duration:-1,show_particles:0b}},{{id:"minecraft:fire_resistance",duration:-1,show_particles:0b}}]}}
    scoreboard players set #hunter {V} 1
    scoreboard players set #h_side {V} 1
    execute store result score #r {V} run random value 0..1
    execute if score #r {V} matches 1 run scoreboard players set #h_side {V} -1
    scoreboard players set #h_left {V} {H['stay'] // 20}
    scoreboard players set #h_seen {V} {H['bored'] // 20}
    scoreboard players set #h_wait {V} 60
    scoreboard players set #h_shots {V} 0
    scoreboard players set #h_up {V} 0
    scoreboard players set #h_sound {V} 0
    scoreboard players set #h_smoke {V} 0
    scoreboard players set #h_lost {V} 0
    tellraw @a[distance=..140] [{T('A helicopter is hunting ', 'dark_red')},{{selector:"{prey}",color:"white"}},{T('. Shoot it down or hide inside!', 'dark_red')}]
    """)
    fn("hunter/second", f"""
    scoreboard players remove #h_left {V} 1
    scoreboard players remove #h_seen {V} 1
    scoreboard players set #h_smoke {V} 0
    execute as @e[type=minecraft:ravager,tag=wl.hunter] store result score #h_hp {V} run data get entity @s Health
    execute if score #h_hp {V} matches ..{int(H['hp'] * .35)} run scoreboard players set #h_smoke {V} 1
    execute if score #hunter {V} matches 1 if score #h_seen {V} matches ..0 run function wl:hunter/bored
    execute if score #hunter {V} matches 1 if score #h_left {V} matches ..0 run function wl:hunter/bored
    execute if score #hunter {V} matches 2 if score #h_left {V} matches ..0 as @e[type=minecraft:item_display,tag=wl.hdisp] at @s run return run function wl:hunter/gone
    # flown out of the loaded world
    execute if entity @e[type=minecraft:item_display,tag=wl.hdisp] run return run scoreboard players set #h_lost {V} 0
    scoreboard players add #h_lost {V} 1
    execute if score #h_lost {V} matches 20.. run scoreboard players set #hunter {V} 0
    """)
    fn("hunter/bored", f"tellraw @a[{HOME}] {T('The helicopter gives up.', 'gray')}\nfunction wl:hunter/leave")
    fn("hunter/leave", f"scoreboard players set #hunter {V} 2\nscoreboard players set #h_left {V} 7")
    fn("hunter/gone", f"execute as {HULL} at @s run function wl:hunter/away\nkill @s\ntag @a remove wl.htest\nscoreboard players set #hunter {V} 0")
    fn("hunter/away", "tp @s ~ -600 ~\nkill @s")
    fn("hunter/tick", f"""
    execute if score #hunter {V} matches 3 run return run function wl:hunter/fall
    execute unless entity {HULL} run return run function wl:hunter/down
    scoreboard players remove #h_sound {V} 1
    execute if score #h_sound {V} matches ..0 run playsound wl:heli hostile @a ~ ~ ~ 4 .85
    execute if score #h_sound {V} matches ..0 run scoreboard players set #h_sound {V} 14
    execute if score #h_smoke {V} matches 1 run particle minecraft:campfire_cosy_smoke ~ ~1.6 ~ .3 .1 .3 .01 1 force
    execute if score #hunter {V} matches 2 run return run function wl:hunter/climb
    execute unless entity @e[type=minecraft:player,tag=wl.hprey,{ALIVE},distance=..90] unless entity @e[type=minecraft:player,tag=wl.hprey,tag=wl.htest,tag=!wl.safe,gamemode=creative,distance=..90] run function wl:hunter/switch
    execute if score #hunter {V} matches 2 run return 0
    execute facing entity {prey} feet rotated ~ 0 run function wl:hunter/move
    scoreboard players remove #h_wait {V} 1
    execute if score #h_wait {V} matches ..0 at @s positioned ~ ~.6 ~ run function wl:hunter/aim
    """)
    fn("hunter/climb", f"tp @s ^ ^.4 ^-.4\nexecute at @s run tp @e[type=minecraft:ravager,tag=wl.hunter,distance=..16,limit=1] ~ ~ ~")
    fn("hunter/switch", f"tag @a remove wl.hprey\ntag @e[type=minecraft:player,{ALIVE},distance=..70,limit=1,sort=nearest] add wl.hprey\nexecute unless entity {prey} run function wl:hunter/leave")
    v = H["speed"] / 1000; bands = [("..19", .75, -.65), ("19..25", 1, 0), ("25..34", .6, .8), ("34..", .15, .99)]
    fn("hunter/move", f"""
    # round and round, not too close and not too far
    scoreboard players set #band {V} 0
    scoreboard players set #went {V} 0
    """ + lines(lambda i, b: f"execute if entity @e[type=minecraft:player,tag=wl.hprey,distance={b[0]}] run scoreboard players set #band {V} {i}", list(enumerate(bands))) + "\n" + lines(lambda s, i, b: f"execute if score #went {V} matches 0 if score #h_side {V} matches {s} if score #band {V} matches {i} positioned ^{round(s * b[1] * v, 3)} ^ ^{round(b[2] * v, 3)} run function wl:hunter/go", [(s, i, b) for s in (1, -1) for i, b in enumerate(bands)]))
    fn("hunter/go", f"""
    scoreboard players set #went {V} 1
    # something is in the way: up and the other way round
    execute unless block ~ ~ ~ #wl:bullet_pass run return run function wl:hunter/bump
    execute unless block ~ ~1.5 ~ #wl:bullet_pass run return run function wl:hunter/bump
    execute store result score #y {V} run data get entity @s Pos[1] 10
    execute store result score #want {V} run data get entity {prey} Pos[1] 10
    scoreboard players add #want {V} {H['height'] * 10}
    scoreboard players operation #want {V} -= #y {V}
    """ + lines(lambda i: f"execute unless block ~ ~-{i} ~ #wl:bullet_pass run scoreboard players set #want {V} 30", (1, 3, 5)) + f"""
    execute if score #h_up {V} matches 1.. run scoreboard players set #want {V} 30
    scoreboard players remove #h_up {V} 1
    execute if score #want {V} matches ..-5 run tp @s ~ ~-.25 ~ ~ 8
    execute if score #want {V} matches -4..4 run tp @s ~ ~ ~ ~ 8
    execute if score #want {V} matches 5.. run tp @s ~ ~.3 ~ ~ 8
    execute at @s run tp @e[type=minecraft:ravager,tag=wl.hunter,distance=..16,limit=1] ~ ~ ~ ~ 0
    """)
    fn("hunter/bump", f"scoreboard players operation #h_side {V} *= #-1 {V}\nscoreboard players set #h_up {V} 25\nexecute at @s if block ~ ~2.6 ~ #wl:bullet_pass run tp @s ~ ~.3 ~\nexecute at @s run tp @e[type=minecraft:ravager,tag=wl.hunter,distance=..16,limit=1] ~ ~ ~")
    fn("hunter/aim", f"""
    execute if score #h_shots {V} matches 1.. facing entity {prey} eyes run return run function wl:hunter/fire
    scoreboard players set #sight {V} 0
    scoreboard players set #left {V} {H['range'] * 2}
    tag {prey} add wl.prey
    execute facing entity {prey} eyes run function wl:mob/sight
    tag @a remove wl.prey
    scoreboard players set #h_wait {V} 10
    execute if score #sight {V} matches 0 run return 0
    scoreboard players set #h_seen {V} {H['bored'] // 20}
    scoreboard players set #h_shots {V} {H['shots']}
    scoreboard players set #h_wait {V} 1
    """)
    fn("hunter/fire", f"""
    scoreboard players remove #h_shots {V} 1
    scoreboard players set #h_wait {V} {H['gap']}
    execute if score #h_shots {V} matches 0 run scoreboard players set #h_wait {V} {H['rest']}
    playsound wl:rifle hostile @a ~ ~ ~ 4 .8
    {flash}
    # whoever got behind something in the meantime is safe
    scoreboard players set #sight {V} 0
    scoreboard players set #left {V} {H['range'] * 2}
    tag {prey} add wl.prey
    function wl:mob/sight
    tag @a remove wl.prey
    {roll('#r', 1, 100)}
    execute if score #sight {V} matches 1 if score #r {V} matches ..{H['hit']} run return run damage {prey} {H['damage']} wl:raid by {HULL}
    execute at {prey} run particle minecraft:dust_plume ~ ~.1 ~ 1 0 1 0 4
    execute at {prey} run playsound minecraft:block.stone.hit hostile @a ~ ~ ~ .8 1.6
    """)
    fn("hunter/down", f"""
    scoreboard players set #hunter {V} 3
    tellraw @a[distance=..140] {T('The helicopter was shot down!', 'gold')}
    scoreboard players set #xp {V} {H['xp']}
    execute as @a[distance=..64,{ALIVE}] run function wl:hunter/thanks
    """)
    fn("hunter/thanks", f"scoreboard players set #xp {V} {H['xp']}\nfunction wl:skill/gain_gunplay")
    fn("hunter/fall", f"""
    particle minecraft:campfire_cosy_smoke ~ ~1.5 ~ .4 .2 .4 .02 3 force
    particle minecraft:flame ~ ~1.2 ~ .5 .3 .5 .02 4 force
    execute if block ~ ~-.6 ~ #wl:bullet_pass if block ~ ~ ~ #wl:bullet_pass positioned ~ ~-.6 ~ unless entity @s[y=-80,dy=16] run return run tp @s ~ ~ ~ ~22 ~
    function wl:hunter/crash
    """)
    fn("hunter/crash", f"""
    kill @s
    scoreboard players set #hunter {V} 0
    particle minecraft:explosion_emitter ~ ~1 ~ 0 0 0 0 1 force
    playsound wl:boom hostile @a ~ ~ ~ 4
    execute as @a[distance=..4,{ALIVE}] run damage @s {H['blast']} wl:blast
    execute as @e[type=#wl:hostile,tag=!wl.pet,distance=..5] run damage @s 30 wl:blast
    loot spawn ~ ~1 ~ loot wl:cache/hunter
    """)

    # ------------------------------------------------------------ resource pack
    for k in P.LOOK:
        im = P.skin(k)
        if k in ("raider", "heavy", *F.BANDITS):
            for layer in ("humanoid", "humanoid_leggings"): w(RP, f"assets/wl/textures/entity/equipment/{layer}/{k}.png", im)
            w(RP, f"assets/wl/equipment/{k}.json", {"layers": {l: [{"texture": f"wl:{k}"}] for l in ("humanoid", "humanoid_leggings")}})
        else:                                        # a player's skin has the left arm and leg on their own, further down
            big = Image.new("RGBA", (64, 64)); big.paste(im, (0, 0)); big.paste(im.crop((0, 16, 16, 32)), (16, 48)); big.paste(im.crop((40, 16, 56, 32)), (32, 48)); w(RP, f"assets/wl/textures/entity/{k}.png", big)
    old = json.load(open(os.path.join(RP, "assets/wl/models/block/heli_on.json"))); old["textures"].update(particle="wl:block/hunter", t="wl:block/hunter"); w(RP, "assets/wl/models/block/hunter.json", old); w(RP, "assets/wl/textures/block/hunter.png", P.repaint(C.paint("heli")[0]))
    at, tex = P.crate_sheet(); w(RP, "assets/wl/textures/block/airdrop.png", tex)
    def el(a, s, m): f = lambda x, y: [round(q, 3) for q in (at[m] / 4, 0, at[m] / 4 + max(.25, min(4, x / 4)), max(.25, min(4, y / 4)))]; return {"from": [round(a[0] / 2 + 8, 3), round(a[1] / 2, 3), round(a[2] / 2 + 8, 3)], "to": [round((a[0] + s[0]) / 2 + 8, 3), round((a[1] + s[1]) / 2, 3), round((a[2] + s[2]) / 2 + 8, 3)], "faces": {n: {"texture": "#t", "uv": f(*q)} for n, q in dict(north=(s[0], s[1]), south=(s[0], s[1]), east=(s[2], s[1]), west=(s[2], s[1]), up=(s[0], s[2]), down=(s[0], s[2])).items()}}
    w(RP, "assets/wl/models/block/airdrop.json", {"parent": "minecraft:block/block", "textures": {"particle": "wl:block/airdrop", "t": "wl:block/airdrop"}, "elements": [el(*b) for b in P.CRATE]})
    for _, k, d in WRECKS:
        old = json.load(open(os.path.join(RP, f"assets/wl/models/block/{d['wreck']}.json"))); old["textures"].update(particle=f"wl:block/{d['loot']}", t=f"wl:block/{d['loot']}"); w(RP, f"assets/wl/models/block/{d['loot']}.json", old); w(RP, f"assets/wl/textures/block/{d['loot']}.png", P.burnt(C.paint(d["wreck"])[0]))
    for k in ("hunter", "airdrop", *(d["loot"] for _, _, d in WRECKS)): w(RP, f"assets/wl/items/{k}.json", {"model": {"type": "minecraft:model", "model": f"wl:block/{k}"}})
    p = os.path.join(RP, "assets/wl/lang/en_us.json"); s = json.load(open(p)); s.update({"death.attack.wl.raid": "%1$s was shot", "death.attack.wl.raid.player": "%1$s was shot by %2$s"}); w(RP, "assets/wl/lang/en_us.json", s)
