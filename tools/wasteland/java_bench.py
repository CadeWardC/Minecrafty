"""Java: the benches. The Workbench has a real crafting table in it, the other five a barrel with slots of their own (see benchui.py)."""
import benchui as U, guns, gunwall, skills, java_skills
from data import BENCHES, BENCH_OF, CHEM, GUNS, Grid, ITEMS, RECIPES, TABS, name
from power import AMMO

OPENS = {k: "crafting_table" if k == "workbench" else "barrel" for k in BENCHES}
REACH = 8                                                 # blocks a player can be from the bench they use
SHOWN = 'minecraft:custom_data~{ui:1b}'                   # everything on a screen that isn't really there: the finished thing, the book, what is on the gun
def build(B):
    w, fn, J, T, arg, pred, comps, stack, DP, RP, OV, NS = (B[k] for k in ("w", "fn", "J", "T", "arg", "pred", "comps", "stack", "DP", "RP", "OV", "NS")); V = "wl.v"
    own = [k for k in BENCHES if k != "gun_bench"]
    me = lambda k: "tag=wl.b_" + k if k in own else "tag=!wl.b"
    lines = lambda it: "\n".join(it)
    drop = lambda k: f"summon minecraft:item ~ ~.4 ~ {{PickupDelay:5,Item:{J(stack(k))}}}"
    def mfn(path, text): fn(path, "\n".join("$" + l.strip() if "$(" in l and l.strip()[0] not in "$#" else l for l in text.strip().split("\n")))
    item = lambda kind, s: f"items block ~ ~ ~ container.{s} *[minecraft:custom_data~{{uk:\"{kind}\"}}]"
    near = f"@a[distance=..{REACH + 2}]"

    # ---------------------------------------------------------------- the block in the world: something solid that opens, the look of the bench around it, and a marker that can't be clicked
    title = lambda k: J([{"text": "\ue000" + chr(0xe010 + list(U.SLOTS).index(k)) + "\ue001", "font": f"{NS}:bench", "color": "white"}, {"text": BENCHES[k]["name"], "font": "minecraft:default", "color": "white"}]) if k in U.SLOTS else ""
    block = lambda k: "minecraft:crafting_table" if k == "workbench" else f"minecraft:barrel[facing=up]{{CustomName:{title(k)}}}"
    fn("bench/place", "kill @s\n" + lines(f"execute if entity @s[tag=wl.b_{k}] run return run function wl:bench/place_{k}" for k in own) + "\n# the Gunsmithing Bench goes on a wall now\nexecute positioned ~ ~.5 ~ run function wl:gw/place")
    for k in own: fn(f"bench/place_{k}", f"""
    execute unless block ~ ~ ~ #minecraft:replaceable run return run {drop(k)}
    scoreboard players set #rot {V} 0
    execute store result score #rot {V} run data get entity @p[distance=..12] Rotation[0]
    scoreboard players add #rot {V} 405
    scoreboard players operation #rot {V} %= #180 {V}
    scoreboard players operation #rot {V} /= #90 {V}
    setblock ~ ~ ~ {block(k)}
    summon minecraft:interaction ~ ~-.01 ~ {{width:0f,height:0f,response:false,Tags:["wl.bench","wl.b","wl.b_{k}"]}}
    summon minecraft:item_display ~ ~1 ~ {{Tags:["wl.bench_model","wl.new"],item:{{id:"minecraft:music_disc_5",count:1,components:{{"minecraft:item_model":"wl:{k}"}}}},item_display:"none",transformation:{{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,-.5f,0f],scale:[1.004f,1.004f,1.004f]}}}}
    execute if score #rot {V} matches 1 run data modify entity @e[type=item_display,tag=wl.new,distance=..2,limit=1] Rotation set value [90f,0f]
    tag @e[type=item_display,tag=wl.new,distance=..2] remove wl.new
    playsound minecraft:block.anvil.place block @a ~ ~ ~ .5 1.4
    """)
    fn("bench/tick", f"""
    execute if block ~ ~.5 ~ minecraft:jukebox run function wl:bench/older
    execute unless entity @s[tag=wl.b] if block ~ ~.5 ~ minecraft:barrel[open=true] run return run function wl:bench/retire
    execute if entity @s[tag=wl.b_workbench] run return run execute unless block ~ ~.5 ~ minecraft:crafting_table run function wl:bench/broken
    execute unless block ~ ~.5 ~ minecraft:barrel run return run function wl:bench/broken
    execute if block ~ ~.5 ~ minecraft:barrel[open=false] unless entity @s[tag=wl.open] run return 0
    execute if block ~ ~.5 ~ minecraft:barrel[open=false] positioned ~ ~.5 ~ run return run function wl:ui/close
    """ + lines(f"execute if entity @s[{me(k)}] positioned ~ ~.5 ~ run return run function wl:ui/{k}/tick" for k in U.SLOTS))
    fn("bench/retire", f"# a Gunsmithing Bench from before there were walls for it. What is in it falls out, and the wall with it\nsetblock ~ ~.5 ~ minecraft:air destroy\nexecute as @a[distance=..{REACH}] run title @s actionbar {T(gunwall.OLD, 'yellow')}\nfunction wl:bench/broken")
    fn("bench/older", "# benches from before 0.9 were a block that only opened a menu\ndata merge entity @s {width:0f,height:0f,response:false}\ndata remove entity @s interaction\ndata remove entity @s attack\n" + lines(f"execute if entity @s[{me(k)}] run setblock ~ ~.5 ~ {block(k)}" for k in BENCHES))
    fn("bench/broken", f"""
    execute as @e[type=item,distance=..3] if items entity @s contents *[{SHOWN}] run kill @s
    execute if entity @s[tag=wl.open] run clear {near} *[{SHOWN}]
    kill @e[type=item,distance=..2,limit=1,sort=nearest,nbt={{Item:{{id:"minecraft:barrel"}}}}]
    execute if entity @s[tag=wl.b_workbench] run kill @e[type=item,distance=..2,limit=1,sort=nearest,nbt={{Item:{{id:"minecraft:crafting_table"}}}}]
    execute positioned ~ ~1.01 ~ run kill @e[type=item_display,tag=wl.bench_model,distance=..0.4]
    {lines(f"execute if entity @s[tag=wl.b_{k}] run {drop(k)}" for k in own)}
    execute unless entity @s[tag=wl.b] run {drop("gun_wall")}
    playsound minecraft:block.anvil.break block @a ~ ~ ~ .5 1.4
    kill @s
    """)
    fn("bench/slow", f"# every second: nothing that only belongs on a screen may stay with anyone, and parts from before 0.9 are swapped for ones a crafting table can tell apart\nscoreboard players set #bench {V} 0\nclear @a *[{SHOWN}]\nexecute at @e[type=interaction,tag=wl.b_workbench] as @a[distance=..{REACH}] if items entity @s container.* minecraft:music_disc_5 run function wl:bench/renew")
    old = [k for k in ITEMS if ITEMS[k][1] != "music_disc_5" and k not in ("scrap", "steel", "fat") and any(k in c for _, _, _, c in RECIPES)]; was = lambda k: f'minecraft:music_disc_5[minecraft:custom_data~{{wl:"{k}"}}]'
    fn("bench/renew", lines(f"execute if items entity @s container.* {was(k)} run function wl:bench/renew_{k}" for k in old))
    for k in old: fn(f"bench/renew_{k}", f"execute store result storage wl:ui n.n int 1 run clear @s {was(k)}\nfunction wl:bench/renew_{k}_give with storage wl:ui n"); fn(f"bench/renew_{k}_give", f"$give @s {arg(k)} $(n)")

    # ---------------------------------------------------------------- the Workbench: real recipes. The game tells us what was made, and here it is checked and paid out
    grid = [(i, r, n, c, TABS[t][0]) for i, (t, r, n, c) in enumerate(RECIPES) if isinstance(c, Grid)]; ids = {}; letter = {}
    import data
    for i, r, n, c, tab in grid:
        id = f"bench_{r}" + (f"_{[q for q in grid if q[1] == r].index((i, r, n, c, tab))}" if sum(q[1] == r for q in grid) > 1 else ""); ids[i] = id
        used = dict.fromkeys(q for row in c.shape for q in row if q != " ")
        B["recipe"](id, {"type": "minecraft:crafting_shaped", "category": "equipment" if tab in ("Armor", "Ammo", "Accessories", "Scopes") else "building" if tab in ("Benches", "Defenses") else "misc", "pattern": list(c.shape), "key": {q: B["ing"](data.LETTERS[q]) for q in used}, "result": stack(r, n), "show_notification": False})
        for root, cond in (("", {"recipe_id": f"{NS}:{id}"}), (OV + "/", {"recipes": f"{NS}:{id}"})): w(DP, f"{root}data/{NS}/advancement/made/{id}.json", {"criteria": {"made": {"trigger": "minecraft:recipe_crafted", "conditions": cond}}, "rewards": {"function": f"{NS}:made/{id}"}})
        sk = skills.TAB_SKILL.get(tab, "mechanics"); saves = sk == "mechanics"; back = lines(f"give @s {'minecraft:coal' if k == 'coal' else arg(k)} {x}" for k, x in c.items())
        fn(f"made/{id}_back", back)
        fn(f"made/{id}", f"""
        advancement revoke @s only wl:made/{id}
        execute unless entity @e[type=interaction,tag=wl.b_workbench,distance=..{REACH + 1}] run return run function wl:made/{id}_no
        {java_skills.lucky({"building": "double", "scavenging": "salvage", "mechanics": "save"}[sk])}
        execute if score #lucky {V} matches 1 run {f"function wl:made/{id}_back" if saves else f"give @s {arg(r)} {n}"}
        execute if score #lucky {V} matches 1 run title @s actionbar {T("You kept the materials" if saves else "Twice as much", "green")}
        {f"execute if entity @e[type=item_display,tag=wl.d_power_bench,tag=wl.on,distance=..{AMMO['range']}] run give @s {arg(r)} {n * (AMMO['times'] - 1)}" if tab == "Ammo" else ""}
        scoreboard players set #xp {V} {skills.craft_xp(c) if sk != "scavenging" else 2 * n}
        function wl:skill/gain_{sk}
        """)
        new = pred(r)[:-1] + ",minecraft:damage=0,minecraft:enchantments={}]" if r in ITEMS and "minecraft:max_damage" in comps(r) else pred(r)          # never the old one they wear
        fn(f"made/{id}_no", f"# thrown out of the table at once? Then it stays made, and nothing comes back\nscoreboard players set #n {V} 0\nexecute if items entity @s player.cursor {pred(r)} run scoreboard players set #n {V} {n if n == 1 else 0}\nexecute if score #n {V} matches 1 run item replace entity @s player.cursor with minecraft:air\nexecute if score #n {V} matches 0 store result score #n {V} run clear @s {new} {n}\nexecute if score #n {V} matches {n}.. run function wl:made/{id}_back\ntellraw @s {T('You need a ' + BENCHES['workbench']['name'] + ' for that', 'red')}")
    w(DP, f"data/{NS}/advancement/recipes_9.json", {"criteria": {"tick": {"trigger": "minecraft:tick"}}, "rewards": {"recipes": [f"{NS}:{i}" for i in ids.values()]}})

    # ---------------------------------------------------------------- slots: what all five have in common
    fn("ui/back", f"""
    # hands out what is in slot $(c)
    data remove storage wl:ui b
    $data modify storage wl:ui b set from block ~ ~ ~ Items[{{Slot:$(c)b}}]
    $item replace block ~ ~ ~ container.$(c) with minecraft:air
    data remove storage wl:ui b.Slot
    # to whoever clicked in a list, if somebody did
    execute at @a[tag=wl.click,distance=..{REACH + 2},limit=1] run summon minecraft:item ~ ~ ~ {{Tags:["wl.back"],PickupDelay:0,Item:{{id:"minecraft:stone",count:1}}}}
    execute unless entity @a[tag=wl.click,distance=..{REACH + 2}] at @p[distance=..{REACH + 2}] run summon minecraft:item ~ ~ ~ {{Tags:["wl.back"],PickupDelay:0,Item:{{id:"minecraft:stone",count:1}}}}
    execute unless entity @p[distance=..{REACH + 2}] run summon minecraft:item ~ ~1 ~ {{Tags:["wl.back"],PickupDelay:0,Item:{{id:"minecraft:stone",count:1}}}}
    data modify entity @e[type=item,tag=wl.back,limit=1] Item set from storage wl:ui b
    tag @e[type=item,tag=wl.back] remove wl.back
    """)
    fn("ui/count", "$execute store result block ~ ~ ~ Items[{Slot:$(c)b}].count int 1 run scoreboard players get #n " + V)
    fn("ui/copy", "$item replace block ~ ~ ~ container.$(s) from block ~ ~ ~ container.$(c)\n$item replace block ~ ~ ~ container.$(c) with minecraft:air")
    fn("ui/close", "tag @s remove wl.open\n" + lines(f"execute if items block ~ ~ ~ container.{i} *[{SHOWN}] run item replace block ~ ~ ~ container.{i} with minecraft:air" for i in range(27)) + "\nplaysound minecraft:block.smithing_table.use block @a ~ ~ ~ .3 .8")
    fn("ui/open", f"tag @s add wl.open\nscoreboard players set @s wl.made -1\nscoreboard players set @s wl.want -1\nplaysound minecraft:block.smithing_table.use block @a ~ ~ ~ .6 1.2")
    # someone took a thing that is only shown. #took = 1, and the player gets the tag wl.took (and wl.cur when it hangs on their mouse)
    fn("ui/who", f"""
    scoreboard players set #took {V} 0
    tag @a remove wl.took
    tag @a remove wl.cur
    $execute as {near} if items entity @s player.cursor *[minecraft:custom_data~{{uk:"$(uk)"}}] run tag @s add wl.cur
    tag @a[tag=wl.cur] add wl.took
    $execute unless entity @a[tag=wl.took] as {near} if items entity @s container.* *[minecraft:custom_data~{{uk:"$(uk)"}}] run tag @s add wl.took
    $execute unless entity @a[tag=wl.took] as {near} if items entity @s weapon.offhand *[minecraft:custom_data~{{uk:"$(uk)"}}] run tag @s add wl.took
    $execute unless entity @a[tag=wl.took] as @e[type=item,distance=..{REACH + 2}] if items entity @s contents *[minecraft:custom_data~{{uk:"$(uk)"}}] on origin if entity @s[type=player,distance=..{REACH + 2}] run tag @s add wl.took
    $execute unless entity @a[tag=wl.took] as @e[type=item,distance=..{REACH + 2}] if items entity @s contents *[minecraft:custom_data~{{uk:"$(uk)"}}] run tag @p[distance=..{REACH + 2}] add wl.took
    $execute as @e[type=item,distance=..{REACH + 2}] if items entity @s contents *[minecraft:custom_data~{{uk:"$(uk)"}}] run kill @s
    $clear {near} *[minecraft:custom_data~{{uk:"$(uk)"}}]
    execute if entity @a[tag=wl.took] run return run scoreboard players set #took {V} 1
    # a hopper took it
    """ + lines(f"execute if items block ~ ~-1 ~ container.{i} *[{SHOWN}] run item replace block ~ ~-1 ~ container.{i} with minecraft:air" for i in range(5)))
    def shown(k, uk, title, lore, base=None):
        c = {q: v for q, v in (base or {}).items() if q not in ("minecraft:entity_data", "minecraft:consumable", "minecraft:equippable", "minecraft:attribute_modifiers", "minecraft:custom_data", "minecraft:lore", "minecraft:max_stack_size")}
        c |= {"minecraft:item_name": title, "minecraft:lore": [{"italic": False, **l} for l in lore], "minecraft:custom_data": {"ui": "@@", "uk": uk}, "minecraft:max_stack_size": 1}
        return k + B["compstr"](c).replace('"@@"', "1b")
    R, K = U.cell(U.RESULT), U.cell(U.BOOK)
    book = shown("minecraft:music_disc_5", "book", {"text": "Recipes", "color": "gold"}, [{"text": "Click to see what you can build", "color": "gray"}, {"text": "and to fill in the parts you have", "color": "gray"}], {"minecraft:item_model": f"{NS}:ui_book", "!minecraft:jukebox_playable": {}})
    parts = lambda p: [{"text": f"{x} {name(k)}", "color": "gray"} for k, x in p.values()]
    stacks = lambda k: comps(k).get("minecraft:max_stack_size", 64) if k in ITEMS or k in B["DEVICES"] else 64

    # ---------------------------------------------------------------- the four benches that put things together
    CODE = B["CODE"]
    for b in U.BUILD:
        S = U.SLOTS[b]; at = {s: U.cell(q) for s, (_, q, _) in S.items()}; free = [i for i in range(27) if i not in (*at.values(), R, K)]; M = U.MAKES[b]; I = lambda s, k: f"items block ~ ~ ~ container.{at[s]} {pred(k)}"
        fn(f"ui/{b}/tick", f"""
        execute unless entity @s[tag=wl.open] run function wl:ui/{b}/open
        execute if score @s wl.made matches 0.. unless {item("made", R)} run function wl:ui/{b}/taken
        execute if score @s wl.made matches ..-2 unless {item("more", R)} run function wl:ui/{b}/taken
        execute unless {item("book", K)} run function wl:ui/{b}/book
        """ + lines(f"execute if items block ~ ~ ~ container.{i} * run function wl:ui/{b}/sort {{c:{i}}}" for i in free) + "\n" + lines(f"scoreboard players set #k_{s} {V} 0\n" + lines(f"execute if {I(s, k)} run scoreboard players set #k_{s} {V} {j + 1}" for j, k in enumerate(a))
            + f"\nexecute if score #k_{s} {V} matches 0 if items block ~ ~ ~ container.{at[s]} * run function wl:ui/{b}/sort {{c:{at[s]}}}\nexecute store result score #n_{s} {V} if items block ~ ~ ~ container.{at[s]} *" for s, (_, _, a) in S.items()) + f"""
        scoreboard players set #r {V} -1
        execute if score @s wl.want matches 0.. run scoreboard players set #r {V} -2
        execute if score @s wl.want matches 0.. run scoreboard players operation #r {V} -= @s wl.want
        """ + lines(f"execute {' '.join(f'if score #k_{s} {V} matches {S[s][2].index(p[s][0]) + 1 if s in p else 0}' for s in S)} run function wl:ui/{b}/fits_{i}" for i, _, _, p in M) + f"""
        execute unless items block ~ ~ ~ container.{R} * run scoreboard players set @s wl.made -1
        execute if score @s wl.made matches -1 if items block ~ ~ ~ container.{R} * run function wl:ui/{b}/sort {{c:{R}}}
        execute unless score @s wl.made = #r {V} run function wl:ui/{b}/show
        """)
        fn(f"ui/{b}/open", f"function wl:ui/open\nitem replace block ~ ~ ~ container.{K} with {book}")
        fn(f"ui/{b}/show", f"scoreboard players operation @s wl.made = #r {V}\nitem replace block ~ ~ ~ container.{R} with minecraft:air\n" + lines(f"execute if score #r {V} matches {i} run function wl:ui/{b}/show_{i}\nexecute if score #r {V} matches {-i - 2} run function wl:ui/{b}/more_{i}" for i, *_ in M))
        # something in the wrong square goes to the right one, and what has no place goes back to the player
        fn(f"ui/{b}/sort", lines(f"$execute if items block ~ ~ ~ container.$(c) {pred(k)} run return run function wl:ui/{b}/in_{k} {{c:$(c)}}" for _, (_, _, a) in S.items() for k in a) + "\n$function wl:ui/back {c:$(c)}")
        for s, (_, _, a) in S.items():
            for k in a: mfn(f"ui/{b}/in_{k}", f"""
            execute unless items block ~ ~ ~ container.{at[s]} * run return run function wl:ui/copy {{c:$(c),s:{at[s]}}}
            execute unless {I(s, k)} run return run function wl:ui/back {{c:$(c)}}
            execute store result score #n {V} if items block ~ ~ ~ container.{at[s]} *
            execute store result score #m {V} if items block ~ ~ ~ container.$(c) *
            scoreboard players operation #m {V} += #n {V}
            scoreboard players operation #n {V} = #m {V}
            execute if score #n {V} matches {stacks(k)}.. run scoreboard players set #n {V} {stacks(k)}
            scoreboard players operation #m {V} -= #n {V}
            function wl:ui/count {{c:{at[s]}}}
            scoreboard players operation #n {V} = #m {V}
            execute if score #n {V} matches ..0 run return run item replace block ~ ~ ~ container.$(c) with minecraft:air
            function wl:ui/count {{c:$(c)}}
            function wl:ui/back {{c:$(c)}}
            """)
        fn(f"ui/{b}/taken", f"""
        execute if score @s wl.made matches ..-2 run function wl:ui/who {{uk:"more"}}
        execute if score @s wl.made matches 0.. run function wl:ui/who {{uk:"made"}}
        scoreboard players operation #r {V} = @s wl.made
        scoreboard players set @s wl.made -1
        execute if score #took {V} matches 0 run return 0
        """ + lines(f"execute if score #r {V} matches {i} run return run function wl:ui/{b}/build_{i}" for i, *_ in M))
        fn(f"ui/{b}/book", f"""
        # they clicked it with something on the mouse: that lies here now
        execute if items block ~ ~ ~ container.{K} * run function wl:ui/{b}/sort {{c:{K}}}
        function wl:ui/who {{uk:"book"}}
        item replace block ~ ~ ~ container.{K} with {book}
        execute if score #took {V} matches 1 as @a[tag=wl.took,limit=1] run function wl:ui/{b}/list
        """)
        all_ = list(dict.fromkeys(k for _, _, a in S.values() for k in a))
        fn(f"ui/{b}/list", "data remove storage wl:ui d\n" + lines(f"execute store result score #{k} {V} run clear @s {pred(k)} 0\nexecute store result score #m {V} if items block ~ ~ ~ container.{at[U.slot_of(b, k)]} {pred(k)}\nexecute store result storage wl:ui d.{k} int 1 run scoreboard players operation #{k} {V} += #m {V}" for k in all_) + "\n"
           + lines(f'data modify storage wl:ui d.c{i} set value "gray"\nexecute {" ".join(f"if score #{k} {V} matches {x}.." for k, x in p.values())} run data modify storage wl:ui d.c{i} set value "green"' for i, _, _, p in M) + f"\nfunction wl:ui/{b}/list_show with storage wl:ui d")
        tip = lambda p: J([x for k, n in p.values() for x in ({"text": f"{n} {name(k)}", "color": "white"}, {"text": f"  you have $({k})\n", "color": "gray"})])
        rows = [(TABS[RECIPES[i][0]][0], i, r, n, p) for i, r, n, p in M]
        fn(f"ui/{b}/list_show", "$" + B["dialog"](T(BENCHES[b]["name"], "gold", bold=True), [T("Pick something and the parts you have go in. Green: you have it all", "gray")], [B["btn"](f'{{text:{J(name(r) + (f" x{n}" if n > 1 else ""))},color:"$(c{i})"}}', CODE + i, tip(p), 150) for _, i, r, n, p in rows], 2, f'{{label:{T("Back")}}}', after="close"))
        for i, r, n, p in M:
            enough = lambda run: " ".join(f"if score #n_{s} {V} matches {x}.." for s, (_, x) in p.items())
            fn(f"ui/{b}/fits_{i}", f"scoreboard players set #r {V} {-i - 2}\nexecute {enough(0)} run scoreboard players set #r {V} {i}")
            made = name(r) + (f" x{n}" if n > 1 else ""); c = {k: x for k, x in p.values()}
            fn(f"ui/{b}/show_{i}", f"item replace block ~ ~ ~ container.{R} with " + shown(stack(r)["id"], "made", {"text": made, "color": "green"}, [{"text": "Take it to build it. This uses:", "color": "white"}, *parts(p)], stack(r)["components"]) + "\nplaysound minecraft:block.note_block.hat block @a ~ ~ ~ .5 1.6")
            fn(f"ui/{b}/more_{i}", f"item replace block ~ ~ ~ container.{R} with " + shown("minecraft:music_disc_5", "more", {"text": made, "color": "red"}, [{"text": "Something is missing. This needs:", "color": "white"}, *parts(p)], {"minecraft:item_model": f"{NS}:ui_more", "!minecraft:jukebox_playable": {}}))
            sk = skills.TAB_SKILL.get(TABS[RECIPES[i][0]][0], "mechanics"); saves = sk == "mechanics"
            fn(f"ui/{b}/build_{i}", lines(f"execute store result score #n_{s} {V} if items block ~ ~ ~ container.{at[s]} {pred(k)}\nexecute unless score #n_{s} {V} matches {x}.. run return 0" for s, (k, x) in p.items()) + f"\nexecute as @a[tag=wl.took,limit=1] run function wl:ui/{b}/give_{i}\n{f'execute if score #lucky {V} matches 1 run return 0' if saves else ''}\nscoreboard players set @s wl.want -1\n"
               + lines(f"scoreboard players remove #n_{s} {V} {x}\nscoreboard players operation #n {V} = #n_{s} {V}\nexecute if score #n {V} matches ..0 run item replace block ~ ~ ~ container.{at[s]} with minecraft:air\nexecute if score #n {V} matches 1.. run function wl:ui/count {{c:{at[s]}}}" for s, (_, x) in p.items()))
            fn(f"ui/{b}/give_{i}", f"""
            {java_skills.lucky("save" if saves else "double")}
            execute if entity @s[tag=wl.cur] run item replace entity @s player.cursor with {arg(r)} {n}
            execute unless entity @s[tag=wl.cur] run give @s {arg(r)} {n}
            execute if score #lucky {V} matches 1 run {f'title @s actionbar {T("You kept the materials", "green")}' if saves else f"give @s {arg(r)} {n}"}
            scoreboard players operation #luck {V} = #lucky {V}
            scoreboard players set #xp {V} {skills.craft_xp(c)}
            function wl:skill/gain_{sk}
            scoreboard players operation #lucky {V} = #luck {V}
            playsound minecraft:block.smithing_table.use block @a ~ ~ ~ .8 1
            """)
            # picked in the list: @s is the player, and the position is the bench
            fn(f"ui/{b}/fill_{i}", f"scoreboard players set @e[type=interaction,tag=wl.bench,distance=..1,limit=1,sort=nearest] wl.want {i}\n" + lines(
                f"execute if items block ~ ~ ~ container.{at[s]} * run function wl:ui/back {{c:{at[s]}}}" if s not in p else f"""execute if items block ~ ~ ~ container.{at[s]} * unless {I(s, p[s][0])} run function wl:ui/back {{c:{at[s]}}}
                execute store result score #m {V} if items block ~ ~ ~ container.{at[s]} *
                execute if score #m {V} matches ..{p[s][1] - 1} run function wl:ui/{b}/add_{i}_{s}""" for s in S))
            for s, (k, x) in p.items(): fn(f"ui/{b}/add_{i}_{s}", f"scoreboard players set #n {V} {x}\nexecute store result storage wl:ui f.n int 1 run scoreboard players operation #n {V} -= #m {V}\nfunction wl:ui/{b}/pull_{k} with storage wl:ui f")
        for s, (_, _, a) in S.items():
            for k in a: fn(f"ui/{b}/pull_{k}", f"$execute store result score #n {V} run clear @s {pred(k)} $(n)\nexecute if score #n {V} matches ..0 run return 0\nexecute if score #m {V} matches ..0 run item replace block ~ ~ ~ container.{at[s]} with {arg(k)}\nscoreboard players operation #n {V} += #m {V}\nfunction wl:ui/count {{c:{at[s]}}}")
    # a click in a list. The bench it belongs to has to be close
    fn("bench/click", f"""
    scoreboard players operation #use {V} = @s wl.use
    scoreboard players set @s wl.use 0
    tag @s add wl.click
    function wl:bench/clicked
    tag @s remove wl.click
    """)
    guns_ = U.MAKES["gun_bench"]; fn("bench/clicked", f"""
    execute if score #use {V} matches {CODE + guns_[0][0]}..{CODE + guns_[-1][0]} if entity @e[type=item_display,tag=wl.gwb,distance=..{REACH}] unless entity @e[type=interaction,tag=wl.bench,tag=wl.open,tag=!wl.b,distance=..{REACH}] run return run function wl:gw/picked
    """ + lines(f"execute if score #use {V} matches {CODE + M[0][0]}..{CODE + M[-1][0]} run return run execute at @e[type=interaction,tag=wl.bench,tag=wl.open,{me(b)},distance=..{REACH},limit=1,sort=nearest] positioned ~ ~.5 ~ run function wl:ui/{b}/fill" for b in U.BUILD for M in [U.MAKES[b]]) + "\nfunction wl:bench/chem")
    for b in U.BUILD: fn(f"ui/{b}/fill", lines(f"execute if score #use {V} matches {CODE + i} run return run function wl:ui/{b}/fill_{i}" for i, *_ in U.MAKES[b]))

    # ---------------------------------------------------------------- the Attachment Bench: the gun in the middle, and what is on it in the slots around it. wl.made = the number of the gun that is shown
    b = "attach_bench"; S = U.SLOTS[b]; at = {s: U.cell(q) for s, (_, q, _) in S.items()}; G = at["gun"]; free = [i for i in range(27) if i not in at.values()]; ALL = {**guns.SCOPES, **guns.PARTS}; gun = "*[minecraft:custom_data~{gun:{}}]"
    F = {s: a for s, (_, _, a) in S.items() if s != "gun"}; on = lambda k: shown(B["stack"](k)["id"], "on_" + k, {"text": ALL[k]["name"], "color": "green"}, [{"text": ALL[k]["tip"], "color": "gray"}, {"text": "On your gun. Take it to get it off", "color": "white"}], comps(k))
    fn(f"ui/{b}/tick", f"""
    execute unless entity @s[tag=wl.open] run function wl:ui/open
    """ + lines(f"execute if items block ~ ~ ~ container.{i} * run function wl:ui/{b}/sort {{c:{i}}}" for i in free) + f"""
    execute if items block ~ ~ ~ container.{G} * unless items block ~ ~ ~ container.{G} {gun} run function wl:ui/{b}/sort {{c:{G}}}
    execute unless items block ~ ~ ~ container.{G} * if score @s wl.made matches 0.. run return run function wl:ui/{b}/gone
    execute unless items block ~ ~ ~ container.{G} * run return 0
    scoreboard players set #g {V} -2
    execute store result score #g {V} run data get block ~ ~ ~ Items[{{Slot:{G}b}}].components."minecraft:custom_data".wl_in
    execute unless score #g {V} = @s wl.made run return run function wl:ui/{b}/new
    function wl:ui/{b}/read
    scoreboard players set #new {V} 0
    """ + lines(f"function wl:ui/{b}/look_{s}" for s in F) + f"\nexecute if score #new {V} matches 1 run function wl:ui/{b}/remake")
    fn(f"ui/{b}/read", f'data modify storage wl:gun h set from block ~ ~ ~ Items[{{Slot:{G}b}}].components."minecraft:custom_data".gun\nfunction wl:gun/upgrade')
    wipe = lines(f"execute if items block ~ ~ ~ container.{at[s]} *[{SHOWN}] run item replace block ~ ~ ~ container.{at[s]} with minecraft:air" for s in F)
    fn(f"ui/{b}/gone", f"# the gun was taken out: what was on it goes with it\nscoreboard players set @s wl.made -1\n{wipe}\nclear {near} *[{SHOWN}]")
    show = lines(f'execute if data storage wl:gun h{{{s}:"{k}"}} run item replace block ~ ~ ~ container.{at[s]} with {on(k)}' for s in F for k in F[s])
    fn(f"ui/{b}/new", f"""
    # a gun went in. It gets a number, so another gun is noticed
    {wipe}
    clear {near} *[{SHOWN}]
    function wl:ui/{b}/read
    """ + lines(f'execute unless data storage wl:gun h{{{s}:"none"}} if items block ~ ~ ~ container.{at[s]} * run function wl:ui/back {{c:{at[s]}}}' for s in F) + f"\n{show}\nfunction wl:ui/{b}/number")
    fn(f"ui/{b}/number", f'execute store result score @s wl.made run scoreboard players add #guns {V} 1\nexecute store result block ~ ~ ~ Items[{{Slot:{G}b}}].components."minecraft:custom_data".wl_in int 1 run scoreboard players get @s wl.made')
    fn(f"ui/{b}/remake", f"""
    data modify storage wl:ui keep set from storage wl:gun h
    data modify storage wl:ui old set from block ~ ~ ~ Items[{{Slot:{G}b}}].components
    summon minecraft:armor_stand ~ ~ ~ {{Marker:1b,Invisible:1b,Silent:1b,Tags:["wl.hand"]}}
    execute as @e[type=armor_stand,tag=wl.hand,distance=..1,limit=1] run function wl:gun/make_it
    item replace block ~ ~ ~ container.{G} from entity @e[type=armor_stand,tag=wl.hand,distance=..1,limit=1] weapon.mainhand
    kill @e[type=armor_stand,tag=wl.hand,distance=..1]
    """ + lines(f'execute if data storage wl:ui old."minecraft:{q}" run data modify block ~ ~ ~ Items[{{Slot:{G}b}}].components."minecraft:{q}" set from storage wl:ui old."minecraft:{q}"' for q in ("custom_name", "enchantments")) + f"""
    function wl:ui/{b}/number
    playsound minecraft:block.smithing_table.use block @a ~ ~ ~ .8 1.3
    """)
    fn(f"ui/{b}/sort", lines(f"$execute if items block ~ ~ ~ container.$(c) {pred(k)} run return run function wl:ui/{b}/to {{c:$(c),s:{at[s]}}}" for s in F for k in F[s]) + f"\n$execute if items block ~ ~ ~ container.$(c) {gun} run return run function wl:ui/{b}/to {{c:$(c),s:{G}}}\n$function wl:ui/back {{c:$(c)}}")
    fn(f"ui/{b}/to", "$execute unless items block ~ ~ ~ container.$(s) * run return run function wl:ui/copy {c:$(c),s:$(s)}\n$execute if items block ~ ~ ~ container.$(s) *[" + SHOWN + "] run return run function wl:ui/swap {c:$(c),s:$(s)}\n$function wl:ui/back {c:$(c)}")
    fn("ui/swap", "# a part on top of one that is on the gun: the old one comes off\n$function wl:ui/copy {c:$(c),s:$(s)}\nscoreboard players set #swap " + V + " 1")
    for s, a in F.items():
        c = at[s]; here = f"items block ~ ~ ~ container.{c}"
        fn(f"ui/{b}/look_{s}", lines(f'execute if data storage wl:gun h{{{s}:"{k}"}} if {here} *[minecraft:custom_data~{{uk:"on_{k}"}}] run return 0' for k in a) + "\n" + lines(f'execute if data storage wl:gun h{{{s}:"{k}"}} run function wl:ui/{b}/off_{k}' for k in a)
           + f"\nexecute if {here} *[{SHOWN}] run item replace block ~ ~ ~ container.{c} with minecraft:air\n" + lines(f"execute if {here} {pred(k)} run return run function wl:ui/{b}/on_{k}" for k in a) + f"\nexecute if {here} * run function wl:ui/{b}/sort {{c:{c}}}")
        for k in a:
            fn(f"ui/{b}/off_{k}", f"""
            function wl:ui/who {{uk:"on_{k}"}}
            data modify storage wl:gun h.{s} set value "none"
            scoreboard players set #new {V} 1
            execute as @a[tag=wl.cur,limit=1] run return run item replace entity @s player.cursor with {arg(k)}
            execute if score #took {V} matches 1 run return run give @a[tag=wl.took,limit=1] {arg(k)}
            give @p[distance=..{REACH + 2}] {arg(k)}
            """)
            fn(f"ui/{b}/on_{k}", f"""
            execute store success score #ok {V} run function wl:ui/{b}/ok_{k} with storage wl:gun h
            execute if score #ok {V} matches 0 run title {near} actionbar {T(f"The {ALL[k]['name']} does not fit this gun", "red")}
            execute if score #ok {V} matches 0 run playsound minecraft:block.dispenser.fail block @a ~ ~ ~ .6 1
            execute if score #ok {V} matches 0 run return run function wl:ui/back {{c:{c}}}
            execute store result score #n {V} if {here} *
            scoreboard players remove #n {V} 1
            execute if score #n {V} matches 1.. run function wl:ui/count {{c:{c}}}
            execute if score #n {V} matches 1.. run function wl:ui/back {{c:{c}}}
            item replace block ~ ~ ~ container.{c} with {on(k)}
            data modify storage wl:gun h.{s} set value "{k}"
            scoreboard players set #new {V} 1
            """)
            fn(f"ui/{b}/ok_{k}", f"$return run execute if data storage wl:guns fit.$(id).{k}")

    # ---------------------------------------------------------------- pictures
    import art; A = art.items(); A["gun"] = guns.side(guns.shape("pistol", "none")); prov = [{"type": "space", "advances": {"\ue000": -8, "\ue001": 7 - 171}}]
    for i, k in enumerate(U.SLOTS):
        w(RP, f"assets/{NS}/textures/font/{k}.png", U.picture(k, A)); prov.append({"type": "bitmap", "file": f"{NS}:font/{k}.png", "height": U.H, "ascent": 13, "chars": [chr(0xe010 + i)]})
    w(RP, f"assets/{NS}/font/bench.json", {"providers": prov})
    for k, im in U.icons().items():
        w(RP, f"assets/{NS}/textures/item/{k}.png", im); w(RP, f"assets/{NS}/models/item/{k}.json", {"parent": "minecraft:item/generated", "textures": {"layer0": f"{NS}:item/{k}"}}); w(RP, f"assets/{NS}/items/{k}.json", {"model": {"type": "minecraft:model", "model": f"{NS}:item/{k}"}})
