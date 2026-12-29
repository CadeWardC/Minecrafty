"""Java side of gunwall.py. The board, its frames and the gun are displays, the clicks go to interactions in front of them. Everything finds everything else by where it is."""
import gunwall as G, skills
from data import RECIPES, TABS, name
import art
def build(B):
    w, fn, T, J, DP, RP, NS, arg, pred, stack, comps, CODE = (B[k] for k in ("w", "fn", "T", "J", "DP", "RP", "NS", "arg", "pred", "stack", "comps", "CODE")); V = "wl.v"; WHO = "@a[tag=wl.who,limit=1]"; free = "#wl:walk_through"
    lines = lambda f, l: "\n".join(f(x) for x in l); S = G.SLOTS; M = G.MAKES; ui = f"ui/{G.B}"
    bar = lambda text, col: f"title @a[tag=wl.who] actionbar {T(text, col)}"
    sound = lambda s, vol, pitch: f"playsound minecraft:{s} block @a ~ ~ ~ {vol} {pitch}"
    # seen from the board, which looks out of the wall: its left is the reader's right
    at = {s: (c - 2, 1 - r) for s, (c, r) in G.CELLS.items()}; far = .05
    spot = lambda s: f"positioned ^{at[s][0]} ^{at[s][1]} ^{far}"; slot = lambda s: f"@e[type=minecraft:item_display,tag=wl.gs_{s},distance=..0.3,limit=1]"
    BOARD = "@e[type=minecraft:item_display,tag=wl.gwb,distance=..0.4,limit=1]"; all_cells = [(x, y) for y in (1, 0, -1) for x in range(-2, 3)]

    fn("gw/load", f"scoreboard players set #walls {V} 0")
    fn("gw/tick", f"""
    execute as @e[type=minecraft:marker,tag=wl.gwput] at @s align xyz positioned ~.5 ~.5 ~.5 run function wl:gw/place
    execute if score #bench {V} matches 4 run function wl:gw/second
    execute if score #walls {V} matches 1.. at @a as @e[type=minecraft:interaction,tag=wl.gwi,distance=..7] at @s run function wl:gw/click
    """)
    fn("gw/second", f"execute store result score #walls {V} if entity @e[type=minecraft:item_display,tag=wl.gwb]\nexecute if score #walls {V} matches 1.. as @e[type=minecraft:item_display,tag=wl.gwb] at @s run function wl:gw/check")

    # ------------------------------------------------------------ putting it up: the wall is where the player looks. The block they clicked only has to be a part of it
    drop = f"summon minecraft:item ~ ~ ~ {{PickupDelay:5,Item:{J(stack('gun_wall'))}}}"
    fn("gw/place", f"""
    kill @s
    scoreboard players set #rot {V} 0
    execute store result score #rot {V} run data get entity @p[distance=..12] Rotation[0]
    scoreboard players add #rot {V} 405
    scoreboard players set #90 {V} 90
    scoreboard players set #4 {V} 4
    scoreboard players operation #rot {V} /= #90 {V}
    scoreboard players operation #rot {V} %= #4 {V}
    """ + lines(lambda i: f"execute if score #rot {V} matches {i} rotated {i * 90} 0 run return run function wl:gw/find", range(4)))
    fn("gw/find", lines(lambda q: f"execute positioned ^{q[0]} ^{q[1]} ^ if function wl:gw/room rotated ~180 0 run return run function wl:gw/make", sorted(all_cells, key=lambda q: abs(q[0]) + 1.1 * abs(q[1]))) + f"\n{drop}\ntitle @p[distance=..12] actionbar {T(G.ROOM, 'yellow')}")
    fn("gw/room", lines(lambda q: f"execute positioned ^{q[0]} ^{q[1]} ^ unless block ~ ~ ~ {free} run return fail\nexecute positioned ^{q[0]} ^{q[1]} ^ if block ^ ^ ^1 {free} run return fail\nexecute positioned ^{q[0]} ^{q[1]} ^ if entity @e[type=minecraft:interaction,tag=wl.gwi,distance=..0.7] run return fail", all_cells) + "\nreturn 1")
    disp = lambda tags, item, scale, how: f'{{Tags:[{tags}],{item}item_display:"{how}",transformation:{{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[{scale}]}}}}'
    fn("gw/make", f"""
    execute positioned ^ ^ ^-.46 run summon minecraft:item_display ~ ~ ~ {disp('"wl.gwb","wl.new"', f'item:{{id:"minecraft:music_disc_5",count:1,components:{{"minecraft:item_model":"{NS}:gun_board"}}}},', '5f,3f,1f', 'none')}
    """ + lines(lambda s: f"execute positioned ^{at[s][0]} ^{at[s][1]} ^{-.46 + far} run summon minecraft:item_display ~ ~ ~ " + disp(f'"wl.gws","wl.gs_{s}","wl.new"', "", ".78f,.78f,.78f" if s == "result" else ".56f,.56f,.56f", "fixed"), [*S, "result"]) + "\n"
      + lines(lambda s: f'execute positioned ^{at[s][0]} ^{at[s][1] - .45} ^-.3 run summon minecraft:interaction ~ ~ ~ {{width:.9f,height:.9f,response:true,Tags:["wl.gwi","wl.gi_{s}","wl.new"]}}', at) + f"""
    execute positioned ^{G.NOTE[0] - 2} ^{1 - G.NOTE[1] - .42} ^-.4 run summon minecraft:text_display ~ ~ ~ {{Tags:["wl.gwt","wl.new"],line_width:140,background:0,transformation:{{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[.3f,.3f,.3f]}}}}
    execute as @e[tag=wl.new,distance=..4] positioned as @s run tp @s ~ ~ ~ ~ ~
    scoreboard players set @e[type=minecraft:item_display,tag=wl.gwb,tag=wl.new,distance=..1] wl.made -1
    scoreboard players set @e[type=minecraft:item_display,tag=wl.gwb,tag=wl.new,distance=..1] wl.want -1
    tag @e[tag=wl.new,distance=..4] remove wl.new
    scoreboard players set #walls {V} 1
    {sound("block.anvil.place", ".5", "1.4")}
    """)
    # the wall behind it went, or somebody takes it down
    fn("gw/check", lines(lambda q: f"execute if block ^{q[0]} ^{q[1]} ^-.4 {free} run return run function wl:gw/gone", all_cells))
    fn("gw/gone", lines(lambda s: f"execute {spot(s)} as {slot(s)} at @s run function wl:gw/spill", S) + f"\nexecute at {WHO} run {drop.replace(chr(80) + 'ickupDelay:5', 'PickupDelay:0')}\nexecute unless entity {WHO} positioned ^ ^ ^.5 run {drop}\n"
       + lines(lambda s: f"execute positioned ^{at[s][0]} ^{at[s][1] - .45} ^.16 run kill @e[type=minecraft:interaction,tag=wl.gwi,distance=..0.3]", at) + "\n" + lines(lambda s: f"execute {spot(s)} run kill {slot(s)}", [*S, "result"])
       + f"\nexecute positioned ^{G.NOTE[0] - 2} ^{1 - G.NOTE[1] - .42} ^.06 run kill @e[type=minecraft:text_display,tag=wl.gwt,distance=..0.3]\n{sound('block.anvil.break', '.5', '1.4')}\nkill @s")

    # ------------------------------------------------------------ clicks
    fn("gw/click", "execute if data entity @s interaction run return run function wl:gw/tapped\nexecute if data entity @s attack run function wl:gw/punched")
    who = lambda how, rest: f"execute on {how} run tag @s add wl.who\n" + rest + "\ntag @a[tag=wl.who] remove wl.who"
    board = lambda s, f: f"execute if entity @s[tag=wl.gi_{s}] rotated as @s positioned ^{-at[s][0]} ^{-at[s][1] + .45:.2f} ^-.16 as {BOARD} at @s run function wl:gw/{f}"
    fn("gw/tapped", who("target", "data remove entity @s interaction\n" + lines(lambda s: board(s, f"tap_{s}"), at)))
    fn("gw/punched", who("attacker", f"data remove entity @s attack\nexecute unless entity @a[tag=wl.who,predicate=wl:sneaking] run {bar('Sneak and punch to pick it up', 'yellow')}\nexecute if entity @a[tag=wl.who,predicate=wl:sneaking] run function wl:gw/pick"))
    fn("gw/pick", lines(lambda s: board(s, "gone"), at))
    for s, (label, _, fits) in S.items():
        hint = bar(G.HINT[s], "yellow")
        fn(f"gw/tap_{s}", f"execute {spot(s)} as {slot(s)} at @s run function wl:gw/use_{s}\nfunction wl:gw/look")
        fn(f"gw/use_{s}", lines(lambda k: f"execute if items entity {WHO} weapon.mainhand {pred(k)} run return run function wl:gw/in_{k}", fits) + f"\nexecute if items entity {WHO} weapon.mainhand * run return run {hint}\nexecute unless items entity @s contents * run return run {hint}\nfunction wl:gw/back\n{sound('entity.item_frame.remove_item', '.8', '1')}")
        for k in fits:
            most = comps(k).get("minecraft:max_stack_size", 64); fn(f"gw/in_{k}", f"""
            execute if items entity @s contents * unless items entity @s contents {pred(k)} run function wl:gw/back
            scoreboard players set #m {V} 0
            execute store result score #m {V} if items entity @s contents *
            execute store result score #n {V} if items entity {WHO} weapon.mainhand *
            scoreboard players set #t {V} {most}
            scoreboard players operation #t {V} -= #m {V}
            scoreboard players operation #n {V} < #t {V}
            execute if score #n {V} matches ..0 run return run {bar("No more fits in", "yellow")}
            execute if score #m {V} matches 0 run item replace entity @s contents with {arg(k)}
            scoreboard players operation #m {V} += #n {V}
            execute store result entity @s item.count int 1 run scoreboard players get #m {V}
            execute store result storage wl:gw n int 1 run scoreboard players get #n {V}
            execute as {WHO} run function wl:gw/pay_{k} with storage wl:gw
            title @a[tag=wl.who] actionbar [{{"text":"{name(k)} x","color":"green"}},{{"score":{{"name":"#m","objective":"{V}"}},"color":"green"}}]
            {sound("entity.item_frame.add_item", ".8", "1")}
            """)
            fn(f"gw/pay_{k}", f"$execute if entity @s[gamemode=!creative] run clear @s {pred(k)} $(n)")
    # what is in a frame goes back to the player, or to the ground
    fn("gw/back", f"""
    execute at {WHO} run summon minecraft:item ~ ~ ~ {{Tags:["wl.back"],PickupDelay:0,Item:{{id:"minecraft:stone",count:1}}}}
    execute unless entity {WHO} run summon minecraft:item ^ ^ ^.4 {{Tags:["wl.back"],PickupDelay:5,Item:{{id:"minecraft:stone",count:1}}}}
    data modify entity @e[type=minecraft:item,tag=wl.back,limit=1] Item set from entity @s item
    tag @e[type=minecraft:item,tag=wl.back] remove wl.back
    item replace entity @s contents with minecraft:air
    """)
    fn("gw/spill", "execute if items entity @s contents * run function wl:gw/back")

    # ------------------------------------------------------------ what is there, and what it makes. The same numbers as on the bench: see java_bench.py
    fn("gw/look", lines(lambda s: f"scoreboard players set #k_{s} {V} 0\nscoreboard players set #n_{s} {V} 0\n" + lines(lambda j: f"execute {spot(s)} if items entity {slot(s)} contents {pred(S[s][2][j])} run scoreboard players set #k_{s} {V} {j + 1}", range(len(S[s][2]))) + f"\nexecute {spot(s)} store result score #n_{s} {V} if items entity {slot(s)} contents *", S) + f"""
    scoreboard players set #r {V} -1
    execute if score @s wl.want matches 0.. run scoreboard players set #r {V} -2
    execute if score @s wl.want matches 0.. run scoreboard players operation #r {V} -= @s wl.want
    """ + lines(lambda m: f"execute {' '.join(f'if score #k_{s} {V} matches {S[s][2].index(m[3][s][0]) + 1 if s in m[3] else 0}' for s in S)} run function wl:{ui}/fits_{m[0]}", M) + f"""
    execute unless score @s wl.made = #r {V} run function wl:gw/show
    """)
    res = f"{spot('result')} as {slot('result')}"; note = f"@e[type=minecraft:text_display,tag=wl.gwt,distance=..3,limit=1,sort=nearest]"
    here = f"execute positioned ^{G.NOTE[0] - 2} ^{1 - G.NOTE[1] - .42} ^.06 run data modify entity @e[type=minecraft:text_display,tag=wl.gwt,distance=..0.3,limit=1] text set value "
    fn("gw/show", f"scoreboard players operation @s wl.made = #r {V}\nexecute {res} run item replace entity @s contents with minecraft:air\nexecute {res} run data remove entity @s brightness\n{here}\"\"\n" + lines(lambda m: f"execute if score #r {V} matches {m[0]} run function wl:gw/show_{m[0]}\nexecute if score #r {V} matches {-m[0] - 2} run function wl:gw/more_{m[0]}", M))
    for i, r, n, p in M:
        needs = [{"text": f"\n{x} {name(k)}", "color": "white"} for k, x in p.values()]
        fn(f"gw/show_{i}", f"execute {res} run item replace entity @s contents with {arg(r)}\n{here}{J([{'text': name(r), 'color': 'green'}, {'text': chr(10) + 'Tap it to build it', 'color': 'white'}])}\n{sound('block.note_block.hat', '.5', '1.6')}")
        fn(f"gw/more_{i}", f"execute {res} run item replace entity @s contents with {arg(r)}\nexecute {res} run data modify entity @s brightness set value {{sky:0,block:1}}\n{here}{J([{'text': name(r) + ' needs', 'color': 'red'}, *needs])}")
        saves = skills.TAB_SKILL.get(TABS[RECIPES[i][0]][0], "mechanics") == "mechanics"
        fn(f"gw/build_{i}", f"execute as {WHO} at @s run function wl:{ui}/give_{i}\n" + (f"execute if score #lucky {V} matches 1 run return 0\n" if saves else "") + "scoreboard players set @s wl.want -1\n"
           + lines(lambda s: f"scoreboard players remove #n_{s} {V} {p[s][1]}\nexecute if score #n_{s} {V} matches ..0 {spot(s)} run item replace entity {slot(s)} contents with minecraft:air\nexecute if score #n_{s} {V} matches 1.. {spot(s)} store result entity {slot(s)} item.count int 1 run scoreboard players get #n_{s} {V}", p))
        fn(f"gw/fill_{i}", f"scoreboard players set @s wl.want {i}\n" + lines(lambda s: f"execute {spot(s)} as {slot(s)} at @s run function wl:gw/spill" if s not in p else f"execute {spot(s)} as {slot(s)} at @s run function wl:gw/add_{i}_{s}", S))
        for s, (k, x) in p.items(): fn(f"gw/add_{i}_{s}", f"""
            execute if items entity @s contents * unless items entity @s contents {pred(k)} run function wl:gw/back
            scoreboard players set #m {V} 0
            execute store result score #m {V} if items entity @s contents *
            scoreboard players set #n {V} {x}
            scoreboard players operation #n {V} -= #m {V}
            execute if score #n {V} matches ..0 run return 0
            execute store result storage wl:gw n int 1 run scoreboard players get #n {V}
            function wl:gw/pull_{k} with storage wl:gw
            """)
    for s, (_, _, fits) in S.items():
        for k in fits: fn(f"gw/pull_{k}", f"$execute store result score #n {V} run clear {WHO} {pred(k)} $(n)\nexecute if score #n {V} matches ..0 run return 0\nexecute if score #m {V} matches 0 run item replace entity @s contents with {arg(k)}\nscoreboard players operation #m {V} += #n {V}\nexecute store result entity @s item.count int 1 run scoreboard players get #m {V}")
    fn("gw/tap_result", f"function wl:gw/look\nexecute if score @s wl.made matches -1 run return run {bar('Put gun parts into the frames, or tap the book', 'yellow')}\nexecute if score @s wl.made matches ..-2 run return run {bar('Something is missing', 'yellow')}\n"
       + lines(lambda m: f"execute if score @s wl.made matches {m[0]} run function wl:gw/build_{m[0]}", M) + "\nscoreboard players set @s wl.made -99\nfunction wl:gw/look")
    # the list of the bench, with what is on the wall counted in. A click in it comes back through wl:bench/clicked
    parts = {k: s for s, (_, _, a) in S.items() for k in a}
    fn("gw/tap_book", "data remove storage wl:ui d\n" + lines(lambda k: f"execute store result score #{k} {V} run clear {WHO} {pred(k)} 0\nscoreboard players set #m {V} 0\nexecute {spot(parts[k])} if items entity {slot(parts[k])} contents {pred(k)} store result score #m {V} if items entity {slot(parts[k])} contents *\nexecute store result storage wl:ui d.{k} int 1 run scoreboard players operation #{k} {V} += #m {V}", parts) + "\n"
       + lines(lambda m: f'data modify storage wl:ui d.c{m[0]} set value "gray"\nexecute {" ".join(f"if score #{k} {V} matches {x}.." for k, x in m[3].values())} run data modify storage wl:ui d.c{m[0]} set value "green"', M) + f"\nexecute as {WHO} run function wl:{ui}/list_show with storage wl:ui d")
    fn("gw/picked", f"tag @s add wl.who\nexecute as @e[type=minecraft:item_display,tag=wl.gwb,distance=..8,limit=1,sort=nearest] at @s run function wl:gw/fill\ntag @s remove wl.who")
    fn("gw/fill", lines(lambda m: f"execute if score #use {V} matches {CODE + m[0]} run function wl:gw/fill_{m[0]}", M) + f"\nscoreboard players set @s wl.made -99\nfunction wl:gw/look\n{sound('entity.item_frame.add_item', '.8', '1')}")

    # ------------------------------------------------------------ resource pack
    w(RP, f"assets/{NS}/textures/block/gun_board.png", G.board(art.items()))
    edge = {"texture": "#edge", "uv": [0, 0, 16, 1]}
    w(RP, f"assets/{NS}/models/block/gun_board.json", {"textures": {"particle": f"{NS}:block/gun_bench_metal", "edge": f"{NS}:block/gun_bench_metal", "board": f"{NS}:block/gun_board"}, "elements": [{"from": [0, 0, 7.5], "to": [16, 16, 8.5], "faces": {"north": {"texture": "#board", "uv": [0, 0, 16, 16]}, **{f: edge for f in ("south", "east", "west", "up", "down")}}}]})
    w(RP, f"assets/{NS}/items/gun_board.json", {"model": {"type": "minecraft:model", "model": f"{NS}:block/gun_board"}})
