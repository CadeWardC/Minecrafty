"""Java side of the sorters and the unloader in power.py. A sorter never holds anything: it moves an item only once there is a way out for it, through as many
sorters as it takes. What is told where is in a marker inside of it, what each side does is in the scores wl.s0 to wl.s3 (0 in, 1 out, 2 out for all the rest)."""
import power as P
def build(B):
    w, fn, T, J, DP, RP, pred, model = (B[k] for k in ("w", "fn", "T", "J", "DP", "RP", "pred", "MODEL")); OV = B["OV"]
    V = "wl.v"; WHO = "@a[tag=wl.who,limit=1]"; lines = lambda f, l=range(4): "\n".join(f(x) for x in l)
    DEV = "@e[type=minecraft:item_display,tag=wl.{},distance=..0.1,limit=1]"; IT = "@e[type=minecraft:item,tag=wl.moved,limit=1]"; MK = "@e[type=minecraft:marker,tag=wl.sf,distance=..0.1,limit=1]"
    PASS = "#wl:walk_through"; SLAB = "minecraft:petrified_oak_slab"; to = lambda s, d: f"~{round(P.OUT[s][0] * d, 3):g} ~ ~{round(P.OUT[s][1] * d, 3):g}"
    bar = lambda text, col: f"title @a[tag=wl.who] actionbar {T(text, col)}"
    w(DP, "data/wl/tags/block/boxes.json", {"values": ["minecraft:chest", "minecraft:trapped_chest", "minecraft:barrel", "minecraft:hopper", "minecraft:dropper", "minecraft:dispenser", "#minecraft:copper_chests", "#minecraft:shulker_boxes"]})
    w(DP, "data/wl/tags/block/long_chests.json", {"values": ["minecraft:chest", "minecraft:trapped_chest", "#minecraft:copper_chests"]})
    BOX = 'if block ~ ~ ~ #wl:boxes unless entity @e[type=minecraft:interaction,tag=wl.bench,distance=..0.6]'      # benches are barrels too

    fn("sort/load", lines(lambda s: f"scoreboard objectives add wl.s{s} dummy") + "\nscoreboard objectives add wl.full dummy")
    fn("sort/tick", f"""
    execute as @e[type=minecraft:item_display,tag=wl.sorts,tag=wl.on] at @s run function wl:sort/run
    scoreboard players operation #q {V} = #beat {V}
    scoreboard players operation #q {V} %= #20 {V}
    execute unless score #q {V} matches 0 run return 0
    execute as @e[type=minecraft:item_display,tag=wl.d_unloader,tag=wl.on] at @s run function wl:sort/unload
    # smoke on top: something in front of it has nowhere to go
    execute as @e[type=minecraft:item_display,tag=wl.full,tag=wl.on] at @s run particle minecraft:smoke ~ ~.75 ~ .1 .05 .1 .01 5
    """)

    # ------------------------------------------------------------ a new one, and one that is gone
    fn("sort/new", f"""
    tag @s add wl.sorts
    {lines(lambda s: f"scoreboard players set @s wl.s{s} 0")}
    # its shape turned round, so that its north is the real one
    rotate @s 180 0
    summon minecraft:marker ~ ~ ~ {{Tags:["wl.sf"],data:{{f:[]}}}}
    function wl:sort/look
    """)
    fn("sort/gone", f"kill {MK}\nfunction wl:sort/no_icons")
    fn("sort/no_icons", f"scoreboard players operation #sid {V} = @s wl.id\nexecute as @e[type=minecraft:item_display,tag=wl.sicon,distance=..0.9] if score @s wl.id = #sid {V} run kill @s")
    turned = lines(lambda i: f"execute if score @s wl.face matches {i} run rotate @s {i * 90} 0")
    # an unloader turns its back on the chest next to it
    fn("sort/new_feed", f"""
    scoreboard players operation @s wl.face = #rot {V}
    execute rotated as @s positioned ^ ^ ^-1 {BOX} run return 0
    scoreboard players set #to {V} -1
    {lines(lambda s: f"execute if score #to {V} matches -1 positioned {to(s, 1)} {BOX} run scoreboard players set #to {V} {(s + 2) % 4}")}
    execute if score #to {V} matches 0.. run scoreboard players operation @s wl.face = #to {V}
    {turned}
    """)
    fn("sort/turn", f"""
    scoreboard players add @s wl.face 1
    execute if score @s wl.face matches 4.. run scoreboard players set @s wl.face 0
    {turned}
    playsound minecraft:block.lever.click block @a ~ ~ ~ .6 1.4
    execute if entity @s[tag=!wl.on] run return run {bar(f"Turned it. It needs power: {P.MACHINES['unloader']['power']['use']} W", "yellow")}
    {bar("Turned it. Things come out of the yellow side", "green")}
    """)

    # ------------------------------------------------------------ what it looks like: its four sides, and on them what goes out there
    CMD = 'item.components."minecraft:custom_model_data"'
    fn("sort/look", f'data modify entity @s {CMD} set value {{strings:["0","0","0","0"]}}\n' + lines(lambda s: "\n".join(f'execute if score @s wl.s{s} matches {v} run data modify entity @s {CMD}.strings[{s}] set value "{v}"' for v in (1, 2)))
       + "\nfunction wl:sort/no_icons\n" + lines(lambda s: f"scoreboard players set #c{s} {V} 0") + "\n" + lines(lambda i: f"execute if data entity {MK} data.f[{i}] run function wl:sort/icon {{i:{i}}}", range(max(P.SORTS.values()))))
    def place(s, c):
        dx, dz = P.OUT[s]; side = (c % 3 - 1) * .2; up = .2 - (c // 3) * .2; right = (-dz, dx)
        x, z = dx * .545 + right[0] * side, dz * .545 + right[1] * side; yaw = {0: 180, 1: 270, 2: 0, 3: 90}[s]
        return f'execute if score #d {V} matches {s} if score #c {V} matches {c} run summon minecraft:item_display ~{x:.3f} ~{up:.3f} ~{z:.3f} {{Tags:["wl.sicon","wl.fresh"],Rotation:[{yaw}f,0f],item_display:"gui",brightness:{{sky:15,block:12}},transformation:{{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[.18f,.18f,.02f]}}}}'
    fn("sort/icon", f"$data modify storage wl:sort e set from entity {MK} data.f[$(i)]\nexecute store result score #d {V} run data get storage wl:sort e.s\n" + lines(lambda s: f"execute if score #d {V} matches {s} run scoreboard players operation #c {V} = #c{s} {V}\nexecute if score #d {V} matches {s} run scoreboard players add #c{s} {V} 1") + "\n"
       + "\n".join(place(s, c) for s in range(4) for c in range(9)) + f"\nexecute as @e[type=minecraft:item_display,tag=wl.fresh,distance=..1] run function wl:sort/iconed")
    fn("sort/iconed", f"data modify entity @s item set from storage wl:sort e.i\nscoreboard players operation @s wl.id = #sid {V}\ntag @s remove wl.fresh")

    # ------------------------------------------------------------ tapping: first which side it was, where the look meets the block
    hits = lambda go: f"scoreboard players set #in {V} 0\nexecute align xyz positioned ~.5 ~.5 ~.5 if entity @e[type=minecraft:item_display,tag=wl.me,distance=..0.1] run scoreboard players set #in {V} 1\nexecute if score #in {V} matches 1 run return run {go}\nscoreboard players remove #left {V} 1"
    fn("sort/ray", hits(f"function wl:sort/close") + f"\nexecute if score #left {V} matches 1.. positioned ^ ^ ^.05 run function wl:sort/ray")
    fn("sort/close", f"scoreboard players set #left {V} 14\nexecute positioned ^ ^ ^-.05 run function wl:sort/fine")
    fn("sort/fine", hits("function wl:sort/point") + f"\nexecute if score #left {V} matches 1.. positioned ^ ^ ^.004 run function wl:sort/fine")
    fn("sort/point", 'summon minecraft:marker ~ ~ ~ {Tags:["wl.hit"]}\nexecute as @e[type=minecraft:marker,tag=wl.hit,distance=..0.1,limit=1] run function wl:sort/where')
    fn("sort/where", f"""
    execute store result score #hx {V} run data get entity @s Pos[0] 1000
    execute store result score #hz {V} run data get entity @s Pos[2] 1000
    kill @e[type=minecraft:marker,tag=wl.hit]
    execute store result score #t {V} run data get entity @e[type=minecraft:item_display,tag=wl.me,limit=1] Pos[0] 1000
    scoreboard players operation #hx {V} -= #t {V}
    execute store result score #t {V} run data get entity @e[type=minecraft:item_display,tag=wl.me,limit=1] Pos[2] 1000
    scoreboard players operation #hz {V} -= #t {V}
    scoreboard players set #-1 {V} -1
    scoreboard players operation #ax {V} = #hx {V}
    execute if score #ax {V} matches ..-1 run scoreboard players operation #ax {V} *= #-1 {V}
    scoreboard players operation #az {V} = #hz {V}
    execute if score #az {V} matches ..-1 run scoreboard players operation #az {V} *= #-1 {V}
    execute if score #ax {V} > #az {V} if score #hx {V} matches 0.. run return run scoreboard players set #side {V} 3
    execute if score #ax {V} > #az {V} run return run scoreboard players set #side {V} 1
    execute if score #hz {V} matches 0.. run return run scoreboard players set #side {V} 0
    scoreboard players set #side {V} 2
    """)
    fn("sort/tap", f"""
    tag @s add wl.me
    scoreboard players set #side {V} -1
    scoreboard players set #left {V} 140
    execute as {WHO} at @s anchored eyes positioned ^ ^ ^ run function wl:sort/ray
    # looked past it: the side they stand at
    execute if score #side {V} matches -1 as {WHO} run function wl:sort/where
    tag @s remove wl.me
    {lines(lambda s: f"execute if score #side {V} matches {s} run scoreboard players operation #st {V} = @s wl.s{s}")}
    data remove storage wl:sort msg
    execute unless items entity {WHO} weapon.mainhand * run function wl:sort/hand
    execute if items entity {WHO} weapon.mainhand * run function wl:sort/item
    function wl:sort/look
    playsound minecraft:block.lever.click block @a ~ ~ ~ .6 1.4
    execute store result score #n {V} run data get entity {MK} data.f
    """ + "\n".join(f"execute if entity @s[tag=wl.d_{k}] run scoreboard players set #most {V} {n}\nexecute if entity @s[tag=wl.d_{k}] run data modify storage wl:sort need set value {T(f'   No power, needs {P.MACHINES[k]["power"]["use"]} W', 'red')}" for k, n in P.SORTS.items()) + f"""
    execute if entity @s[tag=wl.on] run data modify storage wl:sort need set value ""
    title @a[tag=wl.who] actionbar ["",{{nbt:"msg",storage:"wl:sort",interpret:true}},{T("   Items ", "gray")},{{score:{{name:"#n",objective:"{V}"}}}},{T(" of ", "gray")},{{score:{{name:"#most",objective:"{V}"}}}},{{nbt:"need",storage:"wl:sort",interpret:true}}]
    """)
    say = lambda text, col: f"data modify storage wl:sort msg set value {T(text, col)}"; NAME = [n.capitalize() for n in P.SIDES]
    at_side = lambda f: lines(lambda s: f"execute if score #side {V} matches {s} run {f(s)}")
    # an empty hand: a side that is open shuts and forgets its items, a shut one is where all the rest goes
    fn("sort/hand", f"""
    execute if score #st {V} matches 1.. run return run function wl:sort/shut
    {lines(lambda s: f"execute if score @s wl.s{s} matches 2 run function wl:sort/no_rest_{s}")}
    {at_side(lambda s: f"scoreboard players set @s wl.s{s} 2")}
    {at_side(lambda s: say(f"{NAME[s]}: everything else goes out here", "aqua"))}
    """)
    for s in range(4): fn(f"sort/no_rest_{s}", f"scoreboard players set @s wl.s{s} 0\nexecute if data entity {MK} data.f[{{s:{s}}}] run scoreboard players set @s wl.s{s} 1")
    fn("sort/shut", at_side(lambda s: f"data remove entity {MK} data.f[{{s:{s}}}]") + "\n" + at_side(lambda s: f"scoreboard players set @s wl.s{s} 0") + "\n" + at_side(lambda s: say(f"{NAME[s]}: shut", "yellow")))
    # an item: it goes out there from now on. One that was sorted already is taken off
    fn("sort/item", f"""
    data modify storage wl:sort i set from entity {WHO} SelectedItem
    data modify storage wl:sort i.count set value 1
    data modify storage wl:sort k set from storage wl:sort i.id
    data modify storage wl:sort k set from storage wl:sort i.components."minecraft:custom_data".wl
    function wl:sort/find with storage wl:sort
    execute if score #was {V} matches 0.. run return run function wl:sort/off with storage wl:sort
    execute store result score #n {V} run data get entity {MK} data.f
    """ + "\n".join(f"execute if entity @s[tag=wl.d_{k}] if score #n {V} matches {n}.. run return run {say(f'Full: it tells {n} items apart' + ('. An Advanced Sorter takes 9' if n < 9 else ''), 'red')}" for k, n in P.SORTS.items()) + f"""
    data modify storage wl:sort e set value {{}}
    data modify storage wl:sort e.k set from storage wl:sort k
    data modify storage wl:sort e.i set from storage wl:sort i
    {at_side(lambda s: f"data modify storage wl:sort e.s set value {s}")}
    data modify entity {MK} data.f append from storage wl:sort e
    execute if score #st {V} matches 0 run function wl:sort/open
    {at_side(lambda s: say(f"{NAME[s]}: it goes out here", "green"))}
    """)
    fn("sort/open", at_side(lambda s: f"scoreboard players set @s wl.s{s} 1"))
    fn("sort/find", f'scoreboard players set #was {V} -1\n$execute if data entity {MK} data.f[{{k:"$(k)"}}] store result score #was {V} run data get entity {MK} data.f[{{k:"$(k)"}}].s')
    fn("sort/off", f'$data remove entity {MK} data.f[{{k:"$(k)"}}]\n' + lines(lambda s: f"execute if score #was {V} matches {s} if score @s wl.s{s} matches 1 run function wl:sort/no_rest_{s}") + "\n" + lines(lambda s: f"execute if score #was {V} matches {s} run {say(f'{NAME[s]}: taken off', 'yellow')}"))

    # ------------------------------------------------------------ five times a second: the first item at every shut side and on top
    first = f"execute if entity @e[type=minecraft:item,tag=wl.cand,distance=..2.5,limit=1] run function wl:sort/enter"
    fn("sort/run", "tag @s remove wl.full\n" + lines(lambda s: f"execute if score @s wl.s{s} matches 0 positioned ~{P.OUT[s][0] * .3 - .5:g} ~-.5 ~{P.OUT[s][1] * .3 - .5:g} run tag @e[type=minecraft:item,dx=0,dy=0,dz=0] add wl.cand\n{first}")
       + f"\nexecute positioned ~-.5 ~-.2 ~-.5 run tag @e[type=minecraft:item,dx=0,dy=0,dz=0] add wl.cand\n{first}")
    fn("sort/enter", f"""
    tag @e[type=minecraft:item,tag=wl.cand,distance=..2.5,sort=nearest,limit=1] add wl.moved
    tag @e[type=minecraft:item,tag=wl.cand] remove wl.cand
    execute as {IT} run function wl:sort/key
    scoreboard players set #ok {V} 0
    function wl:sort/route
    tag @e[type=minecraft:item_display,tag=wl.via] remove wl.via
    execute if score #ok {V} matches 0 run tag @s add wl.full
    execute if score #ok {V} matches 0 as {IT} run data modify entity @s Age set value 0s
    tag @e[type=minecraft:item,tag=wl.moved] remove wl.moved
    """)
    # what it is: our own items are all vanilla ones in disguise, so their real name counts
    fn("sort/key", 'data modify storage wl:sort k set from entity @s Item.id\ndata modify storage wl:sort k set from entity @s Item.components."minecraft:custom_data".wl')
    fn("sort/route", f"""
    tag @s add wl.via
    function wl:sort/find with storage wl:sort
    {lines(lambda s: f"execute if score #was {V} matches -1 if score @s wl.s{s} matches 2 run scoreboard players set #was {V} {s}")}
    """ + lines(lambda s: f"execute if score #was {V} matches {s} positioned {to(s, 1)} run return run function wl:sort/to_{s}"))
    for s in range(4):
        # here: the middle of the block on that side
        fn(f"sort/to_{s}", f"""
        execute if entity {DEV.format("sorts")} as {DEV.format("sorts")} at @s run return run function wl:sort/into_{s}
        execute if entity {DEV.format("d_turret")} unless data storage wl:sort {{k:"ammo_pistol"}} run return 0
        execute {BOX} run return run function wl:sort/insert
        execute if entity {DEV.format("belt")} positioned {to(s, -.25)} if entity @e[type=minecraft:item,tag=!wl.moved,distance=..0.4] run return 0
        execute unless block ~ ~ ~ {PASS} unless block ~ ~ ~ {SLAB} run return 0
        scoreboard players set #ok {V} 1
        execute positioned {to(s, -.25)} positioned ~ ~.05 ~ run tp {IT} ~ ~ ~
        data modify entity {IT} Motion set value [{P.OUT[s][0] * .12:g}d,.02d,{P.OUT[s][1] * .12:g}d]
        tag {IT} remove wl.jam
        """)
        # from one sorter into the next: not where that one lets things out, and never round in circles
        fn(f"sort/into_{s}", f"execute unless score @s wl.s{(s + 2) % 4} matches 0 run return 0\nexecute unless entity @s[tag=wl.on,tag=!wl.via] run return 0\nfunction wl:sort/route")

    # ------------------------------------------------------------ into a chest. A long one has two halves, each with slots of its own
    other = lambda go: "\n".join(f"execute if block ~ ~ ~ #wl:long_chests[facing={P.SIDES[f]},type={t}] positioned {to((f + d) % 4, 1)} run {go}" for f in range(4) for t, d in (("left", 1), ("right", 3)))
    fn("sort/insert", f"""
    data modify storage wl:sort it set value {{components:{{}}}}
    data modify storage wl:sort it merge from entity {IT} Item
    execute store result score #many {V} run data get storage wl:sort it.count
    scoreboard players operation #had {V} = #many {V}
    function wl:sort/fill
    execute if score #many {V} matches 1.. run function wl:sort/fill_other
    execute if score #many {V} matches 0 run scoreboard players set #ok {V} 1
    execute if score #many {V} matches 0 run return run kill {IT}
    execute unless score #many {V} = #had {V} store result entity {IT} Item.count int 1 run scoreboard players get #many {V}
    """)
    fn("sort/fill_other", other("return run function wl:sort/fill"))
    # the game puts in what fits and forgets the rest, and says it worked either way. So what is in there is counted before and after
    fn("sort/fill", f"""
    execute store result storage wl:sort it.count int 1 run scoreboard players get #many {V}
    scoreboard players set #a {V} 0
    execute if items block ~ ~ ~ container.* * store result score #a {V} if items block ~ ~ ~ container.* *
    function wl:sort/put with storage wl:sort it
    scoreboard players set #b {V} 0
    execute if items block ~ ~ ~ container.* * store result score #b {V} if items block ~ ~ ~ container.* *
    scoreboard players operation #many {V} += #a {V}
    scoreboard players operation #many {V} -= #b {V}
    """)
    for root, new in (("", False), (OV + "/", True)):
        parts = ",".join(f'{{{"type" if new else "function"}:"minecraft:{f}",{k}:$({k})}}' for f, k in (("set_components", "components"), ("set_count", "count")))
        w(DP, f"{root}data/wl/function/sort/put.mcfunction", f'$loot insert ~ ~ ~ loot {{pools:[{{rolls:1,entries:[{{type:"minecraft:item",name:"$(id)",{"modifier" if new else "functions"}:[{parts}]}}]}}]}}\n')

    # ------------------------------------------------------------ the unloader: once a second the first stack out of a chest behind, below, above or beside it
    fn("sort/unload", f"""
    tag @s remove wl.full
    scoreboard players set #ok {V} 0
    """ + "\n".join(f"execute if score #ok {V} matches 0 rotated as @s positioned {p} {BOX} unless entity {DEV.format('d_turret')} run function wl:sort/take" for p in ("^ ^ ^-1", "^ ^-1 ^", "^ ^1 ^", "^1 ^ ^", "^-1 ^ ^")))
    fn("sort/take", "execute if data block ~ ~ ~ Items[0] run return run function wl:sort/stack\n" + other("return run execute if data block ~ ~ ~ Items[0] run function wl:sort/stack"))
    fn("sort/stack", f"""
    data modify storage wl:sort src set from block ~ ~ ~ Items[0]
    data modify storage wl:sort slot.n set from storage wl:sort src.Slot
    data remove storage wl:sort src.Slot
    execute at @s run summon minecraft:item ~ ~ ~ {{Tags:["wl.moved"],PickupDelay:10,Item:{{id:"minecraft:stone",count:1}}}}
    data modify entity {IT} Item set from storage wl:sort src
    execute as {IT} run function wl:sort/key
    execute at @s run function wl:sort/give
    tag @e[type=minecraft:item_display,tag=wl.via] remove wl.via
    # still here: nothing took it, or only a part. That much stays in the chest
    execute if score #ok {V} matches 1 run function wl:sort/empty with storage wl:sort slot
    execute if score #ok {V} matches 0 run tag @s add wl.full
    execute if score #ok {V} matches 0 store result block ~ ~ ~ Items[0].count int 1 run data get entity {IT} Item.count
    execute if score #ok {V} matches 0 run kill {IT}
    tag @e[type=minecraft:item,tag=wl.moved] remove wl.moved
    """)
    fn("sort/give", lines(lambda s: f"execute if score @s wl.face matches {s} positioned {to(s, 1)} run return run function wl:sort/to_{s}"))
    fn("sort/empty", "$item replace block ~ ~ ~ container.$(n) with minecraft:air")

    # ------------------------------------------------------------ resource pack: the same block, with four sides picked by what each of them does
    side = lambda s, v: {"type": "minecraft:model", "model": f"wl:block/port_{s}_{v}"}
    for s in range(4):
        for v in range(3): w(RP, f"assets/wl/models/block/port_{s}_{v}.json", model(P.port(s, v)))
    for k in P.SORTS:
        for on in ("", "_on"):
            for i in ("", "_1", "_2", "_3"):
                w(RP, f"assets/wl/items/{k}{on}{i}.json", {"model": {"type": "minecraft:composite", "models": [{"type": "minecraft:model", "model": f"wl:block/{k}{on}{i}"}] + [
                    {"type": "minecraft:select", "property": "minecraft:custom_model_data", "index": s, "cases": [{"when": str(v), "model": side(s, v)} for v in (1, 2)], "fallback": side(s, 0)} for s in range(4)]}})
