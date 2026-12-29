"""Java: bandits, their camps, human souls, the Soul Altar, bosses and zombie towers. Called by build_java.py, which passes its helpers."""
import json, os
import foes as F, undead as U
from undead import MOBS

def build(B):
    w, fn, T, J, DP, RP, OV, stack, arg, pred = (B[k] for k in ("w", "fn", "T", "J", "DP", "RP", "OV", "stack", "arg", "pred")); dialog, btn = B["dialog"], B["btn"]
    V = "wl.v"; ALIVE = "gamemode=!creative,gamemode=!spectator,tag=!wl.safe"; lines = lambda f, xs: "\n".join(f(x) for x in xs); free = "#wl:walk_through"
    PREY = "@a[tag=wl.prey,limit=1]"; NEAR = lambda r: f"@a[distance=..{r}]"
    say = lambda who, *t: f"tellraw {who} [{','.join(t)}]"; bar = lambda who, t, c: f"title {who} actionbar {T(t, c)}"
    roll = lambda name, lo, hi: f"execute store result score {name} {V} run random value {lo}..{hi}"
    invisible = lambda slot: {"id": "minecraft:music_disc_5", "count": 1, "components": {"minecraft:equippable": {"slot": slot, "damage_on_hurt": False}, "!minecraft:jukebox_playable": {}, "minecraft:item_model": "wl:empty"}}
    fn("foe/load", "\n".join(f"scoreboard objectives add wl.{o} dummy" for o in ("mt", "mv", "fl", "bar", "stage", "left", "wave", "hearts", "pack")) + "\n" + "\n".join(f"bossbar add wl:b{i} {T('Boss', 'red')}\nbossbar set wl:b{i} color red\nbossbar set wl:b{i} visible false" for i in range(4)) + f"\nscoreboard players add #summoned {V} 0\nscoreboard players add #foe {V} 0")
    fn("foe/tick", f"""
    scoreboard players add #foe {V} 1
    execute if score #foe {V} matches 20.. run scoreboard players set #foe {V} 0
    execute as @e[type=minecraft:zombie,tag=wl.busy] at @s run function wl:boss/busy
    execute as @e[type=minecraft:marker,tag=wl.bolt] at @s run function wl:boss/bolt
    execute as @e[type=minecraft:item_display,tag=wl.bossbox] at @s run function wl:boss/box
    """ + lines(lambda i: f"execute if score #foe {V} matches {i} as @e[type=minecraft:skeleton,tag=wl.gunpost] at @s run function wl:gunpost/think", range(1, 20, F.GUNPOST["wait"])) + f"""
    execute if score #foe {V} matches 4 run function wl:foe/second
    """)
    fn("foe/second", f"""
    execute as @e[type=minecraft:marker,tag=wl.camp] at @s if entity @a[distance=..{F.CAMP['near']}] run function wl:camp/second
    execute as @e[type=minecraft:marker,tag=wl.tower] at @s if entity @a[distance=..{F.TOWER['near']}] run function wl:tower/second
    execute as @e[type=minecraft:item_display,tag=wl.head,tag=wl.posthead] at @s unless entity @e[type=minecraft:skeleton,tag=wl.gunpost,distance=..2.2] run function wl:gunpost/gone
    execute as @a unless score @s wl.hearts matches 0.. run scoreboard players set @s wl.hearts 0
    execute as @a[scores={{wl.hearts=1..}}] run function wl:boss/keep
    """ + lines(lambda i: f"execute unless entity @e[type=minecraft:zombie,tag=wl.boss,scores={{wl.bar={i}}}] run bossbar set wl:b{i} visible false", range(4)))

    # ------------------------------------------------------------ the turret of the bandits: an unseen skeleton takes the bullets
    G = F.GUNPOST; head = '{Tags:["wl.head","wl.posthead"],teleport_duration:3,item:{id:"minecraft:music_disc_5",count:1,components:{"minecraft:item_model":"wl:turret_head"}},item_display:"none"}'
    fn("spawn/gunpost", "summon minecraft:skeleton ~ ~ ~ " + J({"Tags": ["wl.gunpost", "wl.foe", "wl.fresh_foe"], "NoAI": True, "Silent": True, "PersistenceRequired": True, "CustomName": G["name"], "DeathLootTable": "wl:entities/gunpost", "Health": float(G["hp"]), "equipment": {"head": invisible("head")}, "drop_chances": {"head": 0.0},
            "active_effects": [{"id": "minecraft:invisibility", "duration": -1, "amplifier": 0, "show_particles": False}], "attributes": [{"id": "minecraft:max_health", "base": G["hp"]}, {"id": "minecraft:scale", "base": .8}, {"id": "minecraft:knockback_resistance", "base": 1}]})
        + '\nsummon minecraft:item_display ~ ~1 ~ ' + head + '\nsummon minecraft:item_display ~ ~.55 ~ {Tags:["wl.head","wl.shell","wl.postshell"],item:{id:"minecraft:music_disc_5",count:1,components:{"minecraft:item_model":"wl:turret"}},item_display:"none",transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,-.05f,0f],scale:[1.004f,1.004f,1.004f]}}')
    fn("gunpost/gone", "particle minecraft:explosion ~ ~ ~\nparticle minecraft:large_smoke ~ ~ ~ .3 .3 .3 .02 20\nplaysound minecraft:entity.generic.explode block @a ~ ~ ~ 1 1.4\nkill @e[type=minecraft:item_display,tag=wl.postshell,distance=..1.2]\nkill @s")
    fn("gunpost/think", f"""
    execute unless entity @a[distance=..{G['range']},{ALIVE}] run return 0
    tag @p[distance=..{G['range']},{ALIVE}] add wl.prey
    scoreboard players set #sight {V} 0
    scoreboard players set #left {V} {G['range'] * 2 + 4}
    execute positioned ~ ~1.1 ~ facing entity {PREY} eyes run function wl:mob/sight
    execute if score #sight {V} matches 1 positioned ~ ~1 ~ facing entity {PREY} eyes run function wl:gunpost/shoot
    tag @a[tag=wl.prey] remove wl.prey
    """)
    fn("gunpost/shoot", f"""
    execute as @e[type=minecraft:item_display,tag=wl.posthead,distance=..1.2,limit=1] at @s run rotate @s facing entity {PREY} eyes
    particle minecraft:smoke ^ ^ ^1 .03 .03 .03 .01 3
    playsound wl:turret hostile @a ~ ~ ~ 1.6 .8
    {roll('#r', 1, 100)}
    execute if score #r {V} matches ..{G['hit']} run return run damage {PREY} {G['damage']} wl:raid by @s
    execute at {PREY} run playsound minecraft:block.stone.hit hostile @a ~ ~ ~ .5 1.8
    """)
    # somebody with a sword: a skeleton that has one fights with it by itself
    for who, R in F.BANDITS.items():
        if not R.get("melee"): continue
        worn = lambda s: {"id": "minecraft:music_disc_5", "count": 1, "components": {"minecraft:equippable": {"slot": s, "asset_id": f"wl:{who}", "damage_on_hurt": False}, "!minecraft:jukebox_playable": {}}}
        fn(f"spawn/{who}", "summon minecraft:skeleton ~ ~ ~ " + J({"Tags": ["wl.foe", "wl." + who], "Silent": True, "CanPickUpLoot": False, "PersistenceRequired": True, "CustomName": R["name"], "DeathLootTable": f"wl:entities/{who}", "Health": float(R["hp"]), "equipment": {**{s: worn(s) for s in ("head", "chest", "legs")}, "mainhand": {"id": "minecraft:iron_sword", "count": 1}}, "drop_chances": {s: 0.0 for s in ("head", "chest", "legs", "mainhand")},
            "attributes": [{"id": "minecraft:" + a, "base": b} for a, b in dict(max_health=R["hp"], movement_speed=R["speed"], attack_damage=R["damage"] - 5, follow_range=32, knockback_resistance=R["knock"], armor=round(R["tough"] * 32), armor_toughness=8).items()]}))
    for who, R in {**F.BANDITS, "gunpost": G}.items():
        for root in ("", OV + "/"): w(DP, f"{root}data/wl/loot_table/entities/{who}.json", {"type": "minecraft:entity", "pools": [B["pool"](*x, bool(root)) for x in R["loot"]]})

    # ------------------------------------------------------------ the camp. A marker in its middle runs it, others say who stands where. wl.stage: 0 asleep, 1 fighting, 2 help came, 3 taken
    C = F.CAMP; mine = f"@e[type=minecraft:skeleton,tag=wl.camper,distance=..{C['reach'] + 30}]"
    fn("camp/second", f"""
    execute unless score @s wl.stage matches 0.. run scoreboard players set @s wl.stage 0
    execute store result score #diff {V} run difficulty
    execute if score #diff {V} matches 0 run return 0
    execute if score @s wl.stage matches 3 run return run function wl:camp/empty
    execute if score @s wl.stage matches 0 run function wl:camp/wake
    execute as @a[distance=..{C['title']},tag=!wl.camped,{ALIVE}] run function wl:camp/hello
    tag @a[distance={C['near'] - 6}..] remove wl.camped
    execute unless entity @a[distance=..{C['title'] + 8},{ALIVE}] run return 0
    execute store result score #n {V} if entity {mine}
    execute if score @s wl.stage matches 1 if score #n {V} matches ..{C['help']} run return run function wl:camp/help
    execute if score @s wl.stage matches 2 if score #n {V} matches 0 run return run function wl:camp/taken
    execute if score @s wl.stage matches 2 if score #n {V} matches 1.. as @a[distance=..{C['title']}] run title @s actionbar [{T('Bandits left: ', 'gray')},{{score:{{name:"#n",objective:"{V}"}},color:"red"}}]
    """)
    fn("camp/hello", f"tag @s add wl.camped\ntitle @s times 10 50 15\ntitle @s subtitle {T('Everybody in here has a gun, a sword or a turret', 'gray')}\ntitle @s title {T(C['name'], 'red')}")
    fn("camp/wake", "scoreboard players set @s wl.stage 1\n" + lines(lambda k: f"execute at @e[type=minecraft:marker,tag=wl.p_{k},distance=..{C['reach']}] run function wl:spawn/{k}", (*F.BANDITS, "gunpost")) + f"""
    execute as @e[type=minecraft:skeleton,tag=wl.foe,tag=!wl.camper,distance=..{C['reach']}] at @s run function wl:camp/join
    """)
    # whoever stands on a wall or a tower stays there
    fn("camp/join", f"tag @s add wl.camper\nexecute if entity @s[tag=!wl.gunpost] unless block ~ ~-1 ~ minecraft:dirt unless block ~ ~-1 ~ minecraft:coarse_dirt unless block ~ ~-1 ~ minecraft:gravel unless block ~ ~-1 ~ minecraft:tuff unless block ~ ~-1 ~ minecraft:cobbled_deepslate unless block ~ ~-1 ~ minecraft:dark_oak_planks run function wl:camp/post")
    fn("camp/post", "tag @s add wl.sentry\nattribute @s minecraft:movement_speed base set 0")
    fn("camp/help", f"""
    scoreboard players set @s wl.stage 2
    playsound minecraft:event.raid.horn hostile @a ~ ~ ~ 60 1.1
    {say(NEAR(C['near']), T('The horn! More of them are coming.', 'dark_red'))}
    execute at @e[type=minecraft:marker,tag=wl.p_gunhelp,distance=..{C['reach']}] run function wl:spawn/bandit
    execute at @e[type=minecraft:marker,tag=wl.p_gunhelp,distance=..{C['reach']},limit=3] run function wl:spawn/swordsman
    tag @e[type=minecraft:skeleton,tag=wl.foe,distance=..{C['reach'] + 10}] add wl.camper
    execute as @e[type=minecraft:skeleton,tag=wl.camper,tag=!wl.gunpost,distance=..{C['reach'] + 10}] run attribute @s minecraft:follow_range base set 64
    """)
    fn("camp/taken", f"""
    scoreboard players set @s wl.stage 3
    execute store result score @s wl.left run time query gametime
    scoreboard players add @s wl.left {C['back'] * 20}
    execute at @e[type=minecraft:marker,tag=wl.p_stash,distance=..{C['reach']}] run setblock ~ ~ ~ minecraft:barrel[facing=up]{{LootTable:"wl:cache/bandit"}}
    execute at @e[type=minecraft:marker,tag=wl.p_stash,distance=..{C['reach']}] run particle minecraft:totem_of_undying ~ ~1.2 ~ .3 .5 .3 .1 30
    playsound minecraft:ui.toast.challenge_complete master @a[distance=..{C['near']}] ~ ~ ~ 60 1
    title @a[distance=..{C['near']}] times 10 60 20
    title @a[distance=..{C['near']}] subtitle {T('Their stash is in the big hall', 'gray')}
    title @a[distance=..{C['near']}] title {T('The camp is yours', 'gold')}
    {say(NEAR(C['near']), T('They come back in ' + str(C['back'] // 60) + ' minutes, unless an Auto Turret of yours stands here.', 'gray'))}
    scoreboard players set #xp {V} {C['xp']}
    execute as @a[distance=..{C['near']},{ALIVE}] at @s run function wl:skill/gain_gunplay
    """)
    fn("camp/empty", f"""
    execute if entity @a[distance=..{C['title'] + 10}] run return 0
    execute if entity @e[type=minecraft:item_display,tag=wl.d_turret,distance=..{C['reach']}] run return 0
    execute store result score #now {V} run time query gametime
    execute if score #now {V} < @s wl.left run return 0
    scoreboard players set @s wl.stage 0
    """)

    # ------------------------------------------------------------ bosses. #rank = how many were summoned before this one
    R, A, X = F.RANK, F.AURA, F.MOVES; tr = list(F.TRAITS)
    for k, b in F.BOSSES.items():
        worn = lambda slot: {"id": "minecraft:music_disc_5", "count": 1, "components": {"minecraft:equippable": {"slot": slot, "asset_id": f"wl:{k}", "damage_on_hurt": False}, "!minecraft:jukebox_playable": {}}}
        fn(f"spawn/{k}", f'summon minecraft:zombie ~ ~ ~ {{Tags:["wl.fresh","wl.typed","wl.z","wl.boss","wl.hard","wl.b_{k}"],PersistenceRequired:1b}}\nexecute as @e[type=minecraft:zombie,tag=wl.fresh,distance=..2] run function wl:mob/new_typed\nexecute as @e[type=minecraft:zombie,tag=wl.fresh,distance=..2] at @s run function wl:boss/make_{k}\ntag @e[tag=wl.fresh,distance=..2] remove wl.fresh')
        fn(f"boss/make_{k}", f"""
        data merge entity @s {J({"DeathLootTable": "minecraft:empty", "equipment": {s: worn(s) for s in ("head", "chest", "legs")}, "drop_chances": {s: 0.0 for s in ("head", "chest", "legs")}, "IsBaby": False, "CanPickUpLoot": False, "CanBreakDoors": False})}
        scoreboard players set #hp {V} {b['hp']}
        scoreboard players set #dmg {V} {b['damage'] * 10}
        scoreboard players set #souls {V} {b['souls']}
        attribute @s minecraft:movement_speed base set {b['speed']}
        attribute @s minecraft:scale base set {b['scale']}
        attribute @s minecraft:step_height base set 1.6
        attribute @s minecraft:knockback_resistance base set 1
        attribute @s minecraft:attack_knockback base set 1.5
        attribute @s minecraft:follow_range base set 64
        scoreboard players set @s wl.dig {b['dig']}
        scoreboard players set @s wl.mv 0
        scoreboard players set @s wl.pw 6
        data modify storage wl:boss n set value {{name:{T(b['name'], 'red', bold=True)},t0:{{text:""}},t1:{{text:""}},t2:{{text:""}}}}
        function wl:boss/rank
        """)
        # every move has its turn. One that makes no sense from here is skipped
        fn(f"boss/next_{k}", f"scoreboard players add @s wl.mv 1\nexecute if score @s wl.mv matches {len(b['moves']) + 1}.. run scoreboard players set @s wl.mv 1\nscoreboard players set @s wl.pw 1\n" + "\n".join(f"execute if score @s wl.mv matches {i} run return run function wl:boss/try_{m} {{wait:{b['wait']}}}" for i, m in enumerate(b["moves"], 1)))
    grow = lambda what, per, most: f"scoreboard players set #k {V} {per}\nscoreboard players operation #m {V} = #rank {V}\nexecute if score #m {V} matches {most + 1}.. run scoreboard players set #m {V} {most}\nscoreboard players operation #m {V} *= #k {V}\nscoreboard players add #m {V} 100\nscoreboard players operation {what} {V} *= #m {V}\nscoreboard players operation {what} {V} /= #100 {V}\n"
    fn("boss/rank", f"""
    scoreboard players set #100 {V} 100
    scoreboard players operation #rank {V} = #summoned {V}
    {grow('#hp', R['hp'], R['most'])}{grow('#dmg', R['damage'], R['top'])}
    execute store result storage wl:boss s.hp int 1 run scoreboard players get #hp {V}
    execute store result storage wl:boss s.dmg double .1 run scoreboard players get #dmg {V}
    function wl:boss/strong with storage wl:boss s
    # what it hits with, in tenths, and what it cost
    scoreboard players operation @s wl.max = #dmg {V}
    scoreboard players operation @s wl.fl = #souls {V}
    scoreboard players operation @s wl.wave = #rank {V}
    scoreboard players set #res {V} -1
    """ + lines(lambda i: f"execute if score #rank {V} matches {R['tough'][i]}.. run scoreboard players set #res {V} {i}", range(len(R["tough"]))) + "\n" + "\n".join(f"execute if score #rank {V} matches {r}.. run function wl:boss/trait {{n:{i}}}" for i, r in enumerate(R["traits"])) + f"""
    execute if entity @s[tag=wl.t_armored] run scoreboard players add #res {V} 1
    """ + lines(lambda i: f"execute if score #res {V} matches {i} run effect give @s minecraft:resistance infinite {i} true", range(3)) + f"""
    execute if entity @s[tag=wl.t_fast] run attribute @s minecraft:movement_speed modifier add wl:fast {A['fast'] / 100} add_multiplied_base
    execute if entity @s[tag=wl.t_burning] run effect give @s minecraft:fire_resistance infinite 0 true
    function wl:boss/name with storage wl:boss n
    """ + "\n".join(f"scoreboard players set #bar{i} {V} 0\nexecute if entity @e[type=minecraft:zombie,tag=wl.boss,scores={{wl.bar={i}}}] run scoreboard players set #bar{i} {V} 1" for i in range(4)) + "\nscoreboard players set @s wl.bar -1\n" + "\n".join(f"execute if score @s wl.bar matches -1 if score #bar{i} {V} matches 0 run function wl:boss/bar_{i}" for i in range(4)) + f"""
    summon minecraft:item_display ~ ~ ~ {{Tags:["wl.bossbox","wl.new"]}}
    ride @e[type=minecraft:item_display,tag=wl.bossbox,tag=wl.new,distance=..1,limit=1] mount @s
    """ + "\n".join(f"scoreboard players operation @e[type=minecraft:item_display,tag=wl.bossbox,tag=wl.new,distance=..6,limit=1] wl.{o} = @s wl.{o}" for o in ("fl", "wave")) + "\n" + lines(lambda k: f"execute if entity @s[tag=wl.b_{k}] run tag @e[type=minecraft:item_display,tag=wl.bossbox,tag=wl.new,distance=..6,limit=1] add wl.b_{k}", F.BOSSES) + """
    execute if entity @s[tag=wl.ontop] run tag @e[type=minecraft:item_display,tag=wl.bossbox,tag=wl.new,distance=..6,limit=1] add wl.ontop
    tag @e[type=minecraft:item_display,tag=wl.bossbox,tag=wl.new,distance=..6] remove wl.new
    playsound wl:roar hostile @a ~ ~ ~ 5 .7
    particle minecraft:soul ~ ~1 ~ .8 1.4 .8 .1 80
    """)
    fn("boss/strong", "$attribute @s minecraft:max_health base set $(hp)\n$attribute @s minecraft:attack_damage base set $(dmg)\n$data modify entity @s Health set value $(hp)f")
    for i in range(4): fn(f"boss/bar_{i}", f"scoreboard players set @s wl.bar {i}\nexecute store result bossbar wl:b{i} max run scoreboard players get #hp {V}\nbossbar set wl:b{i} visible true\nfunction wl:boss/bar_name_{i} with storage wl:boss n"); fn(f"boss/bar_name_{i}", f"$bossbar set wl:b{i} name [$(name),$(t0),$(t1),$(t2)]")
    fn("boss/name", "$data modify entity @s CustomName set value [$(name)]")
    # three rolls at most, never the same one twice
    fn("boss/trait", f"{roll('#r', 0, len(tr) - 1)}\n" + "\n".join(f"$execute if score #r {V} matches {i} if entity @s[tag=!wl.t_{t}] run return run function wl:boss/trait_{t} {{n:$(n)}}" for i, t in enumerate(tr)) + "\n$function wl:boss/trait {n:$(n)}")
    for t, (name, col) in F.TRAITS.items(): fn(f"boss/trait_{t}", f"tag @s add wl.t_{t}\n$data modify storage wl:boss n.t$(n) set value {T('  ' + name, col)}")

    # ---- twice a second, from mob/think. The player it is after has the tag wl.prey
    fn("boss/think", f"""
    execute if score @s wl.mt matches 1.. run return 0
    execute if entity @s[tag=wl.swing] run return run function wl:boss/hooked
    execute if score @s wl.pw matches 1.. run return 0
    execute if entity @s[tag=wl.roping] run return 0
    """ + lines(lambda k: f"execute if entity @s[tag=wl.b_{k}] run return run function wl:boss/next_{k}", F.BOSSES))
    ready = lambda m: f"execute unless entity @a[tag=wl.prey,distance={X[m]['low']}..{X[m]['high']}] run return 0\n$scoreboard players set @s wl.pw $(wait)\nexecute store result score #h {V} run data get entity @s Health\nexecute store result score #m {V} run attribute @s minecraft:max_health get .5\nexecute if score #h {V} < #m {V} run scoreboard players remove @s wl.pw 2\n"
    seen = f"scoreboard players set #sight {V} 0\nscoreboard players set #left {V} 80\nexecute anchored eyes positioned ^ ^ ^ facing entity {PREY} eyes run function wl:mob/sight\nexecute if score #sight {V} matches 0 run return 0\n"
    hold = "attribute @s minecraft:movement_speed modifier remove wl:busy\nattribute @s minecraft:movement_speed modifier add wl:busy -1 add_multiplied_total\n"
    fn("boss/try_hook", seen + ready("hook") + f"execute if entity @a[tag=wl.prey,tag=wl.roped] run return 0\ntag @s add wl.swing\nplaysound minecraft:block.chain.place hostile @a ~ ~ ~ 2 .6")
    fn("boss/hooked", "scoreboard players operation #keep V = @s wl.pw\nfunction wl:rope/throw\nscoreboard players operation @s wl.pw = #keep V".replace(" V", " " + V))
    fn("boss/try_charge", ready("charge") + hold + f"tag @s add wl.busy\ntag @s add wl.m_charge\nscoreboard players set @s wl.mt {X['charge']['windup'] + X['charge']['time']}\nplaysound wl:roar hostile @a ~ ~ ~ 3 1.1\nrotate @s facing entity {PREY} feet")
    fn("boss/try_slam", ready("slam") + hold + f"tag @s add wl.busy\ntag @s add wl.m_slam\nscoreboard players set @s wl.mt {X['slam']['windup']}\nplaysound minecraft:entity.warden.sonic_charge hostile @a ~ ~ ~ 3 .6")
    room = f"execute store result score #near {V} if entity @e[type=#wl:diggers,distance=..32]\nexecute if score #near {V} matches {X['births']['most']}.. run return 0\n"
    fn("boss/try_births", room + ready("births") + "playsound minecraft:entity.zombie_villager.converted hostile @a ~ ~ ~ 2 .6\nparticle minecraft:item_slime ~ ~1 ~ .8 .8 .8 .1 60\n" + "\n".join(f"execute positioned ~{x} ~.2 ~{z} if block ~ ~ ~ {free} run function wl:boss/birth" for x, z in ((1.6, 0), (-1.6, 0), (0, 1.6), (0, -1.6))[:X["births"]["n"]]))
    fn("boss/birth", f"{roll('#r', 1, 10)}\nexecute if score #r {V} matches ..5 run function wl:spawn/walker\nexecute if score #r {V} matches 6..8 run function wl:spawn/runner\nexecute if score #r {V} matches 9 run function wl:spawn/spitter\nexecute if score #r {V} matches 10 run function wl:spawn/bomber\nexecute as @e[type=minecraft:zombie,distance=..1.2,tag=!wl.boss,tag=!wl.brood] run function wl:boss/child")
    fn("boss/child", f"tag @s add wl.brood\nattribute @s minecraft:follow_range base set 64\nscoreboard players set @s wl.chase {U.CHASE * 3}\ndamage @s 0.01 wl:nudge by {PREY}")
    for m, kind, item, scale, snd in (("acid", "spitter", "minecraft:slime_ball", 1, "minecraft:entity.llama.spit hostile @a ~ ~ ~ 2 .4"), ("rocks", "tank", "minecraft:cobblestone", 1.5, "minecraft:entity.iron_golem.attack hostile @a ~ ~ ~ 2 .5")):
        fn(f"boss/try_{m}", seen + ready(m) + f"playsound {snd}\n" + "\n".join(f'execute anchored eyes positioned ^ ^ ^ facing entity {PREY} {"feet" if m == "acid" else "eyes"} rotated ~{a} ~ run summon minecraft:item_display ~ ~ ~ {{Tags:["wl.shot","wl.shot_{kind}","wl.new"],item:{{id:"{item}",count:1}},teleport_duration:1,transformation:{{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[{scale}f,{scale}f,{scale}f]}}}}\nexecute anchored eyes positioned ^ ^ ^ facing entity {PREY} {"feet" if m == "acid" else "eyes"} rotated ~{a} ~ run rotate @e[type=minecraft:item_display,tag=wl.shot,tag=wl.new,distance=..1,limit=1] ~ ~\nscoreboard players set @e[type=minecraft:item_display,tag=wl.new,distance=..8] wl.age 44\ntag @e[type=minecraft:item_display,tag=wl.new,distance=..8] remove wl.new' for a in (-14, 0, 14)))
    Q = X["storm"]
    fn("boss/try_storm", ready("storm") + f"playsound minecraft:entity.lightning_bolt.thunder hostile @a ~ ~ ~ 3 1.6\nexecute at @a[distance=..{Q['high']},{ALIVE}] run function wl:boss/clouds")
    fn("boss/clouds", f'summon minecraft:marker ~ ~ ~ {{Tags:["wl.bolt"]}}\n' + "\n".join(f"{roll('#x', -Q['spread'] * 10, Q['spread'] * 10)}\n{roll('#z', -Q['spread'] * 10, Q['spread'] * 10)}\nexecute store result storage wl:boss c.x double .1 run scoreboard players get #x {V}\nexecute store result storage wl:boss c.z double .1 run scoreboard players get #z {V}\nfunction wl:boss/cloud with storage wl:boss c" for _ in range(Q["n"] - 1)))
    fn("boss/cloud", '$summon minecraft:marker ~$(x) ~ ~$(z) {Tags:["wl.bolt"]}')
    fn("boss/bolt", f"""
    scoreboard players add @s wl.age 1
    particle minecraft:electric_spark ~ ~.1 ~ {Q['range'] / 2.4:.2f} .05 {Q['range'] / 2.4:.2f} .01 6
    execute if score @s wl.age matches ..{Q['windup'] - 1} run return 0
    """ + "\n".join(f"particle minecraft:end_rod ~ ~{y} ~ .06 .4 .06 0 6 force" for y in range(0, 16, 1)) + f"""
    particle minecraft:flash{{color:[.8,.95,1,1]}} ~ ~1 ~
    playsound minecraft:entity.lightning_bolt.impact hostile @a ~ ~ ~ 2 1
    execute as @a[distance=..{Q['range']},{ALIVE}] run damage @s {Q['damage']} wl:boss
    kill @s
    """)
    fn("boss/try_blink", ready("blink") + f"particle minecraft:reverse_portal ~ ~1 ~ .5 1 .5 .1 60\nplaysound minecraft:entity.enderman.teleport hostile @a ~ ~ ~ 2 .6\nexecute at {PREY} rotated ~ 0 positioned ^ ^.1 ^-2.6 if block ~ ~ ~ {free} if block ~ ~1 ~ {free} if block ~ ~2 ~ {free} run tp @s ~ ~ ~\nexecute at @s run particle minecraft:reverse_portal ~ ~1 ~ .5 1 .5 .1 60\nexecute at @s run playsound minecraft:entity.enderman.teleport hostile @a ~ ~ ~ 2 .8")
    # ---- moves that take a while, every tick
    c, s = X["charge"], X["slam"]; hurt = lambda share: f"execute store result storage wl:boss d.n double {share / 10:.3f} run scoreboard players get @s wl.max\n"
    fn("boss/busy", f"""
    scoreboard players remove @s wl.mt 1
    execute if entity @s[tag=wl.m_charge] run function wl:boss/charge
    execute if entity @s[tag=wl.m_slam] run function wl:boss/slam
    execute if score @s wl.mt matches 1.. run return 0
    tag @s remove wl.busy
    tag @s remove wl.m_charge
    tag @s remove wl.m_slam
    tag @a[tag=wl.rammed] remove wl.rammed
    attribute @s minecraft:movement_speed modifier remove wl:busy
    """)
    fn("boss/charge", f"""
    execute if score @s wl.mt matches {c['time']}.. run particle minecraft:dust{{color:[1,.1,.1],scale:2}} ~ ~2.4 ~ .5 .5 .5 0 4
    execute if score @s wl.mt matches {c['time']}.. facing entity @p[distance=..{c['high'] + 8},{ALIVE}] feet run return run rotate @s ~ 0
    particle minecraft:campfire_cosy_smoke ~ ~.2 ~ .3 .1 .3 .02 3
    execute store result score #grief {V} run gamerule mob_griefing
    execute if score #grief {V} matches 1 run function wl:boss/plough
    execute rotated ~ 0 if block ^ ^ ^1.4 {free} if block ^ ^1 ^1.4 {free} run tp @s ^ ^ ^{c['speed']}
    execute rotated ~ 0 unless block ^ ^ ^1.4 {free} if block ^ ^1 ^1.4 {free} if block ^ ^2 ^1.4 {free} run tp @s ^ ^1.02 ^{c['speed']}
    {hurt(1.1)}execute at @s as @a[distance=..{c['hit']},tag=!wl.rammed,{ALIVE}] run function wl:boss/rammed
    """)
    fn("boss/rammed", f"tag @s add wl.rammed\nfunction wl:boss/hit with storage wl:boss d\neffect give @s minecraft:levitation 1 6 true\nplaysound minecraft:entity.player.attack.knockback hostile @a ~ ~ ~ 2 .6")
    fn("boss/hit", "$damage @s $(n) wl:boss by @e[type=minecraft:zombie,tag=wl.boss,distance=..12,sort=nearest,limit=1]")
    fn("boss/plough", f"scoreboard players set #pow {V} 25\n" + "\n".join(f"scoreboard players set #dug {V} 0\nexecute rotated ~ 0 positioned ^{x} ^{y} ^1.4 run function wl:mob/try" for y in (0.1, 1, 2, 3) for x in (-.7, .7)))
    fn("boss/slam", f"""
    execute if score @s wl.mt matches 1.. run return run particle minecraft:dust{{color:[1,.5,.1],scale:2}} ~ ~.2 ~ {s['range'] / 2.6:.1f} .05 {s['range'] / 2.6:.1f} 0 24
    particle minecraft:explosion ~ ~.4 ~ {s['range'] / 3:.1f} .1 {s['range'] / 3:.1f} 0 18
    particle minecraft:block{{block_state:"minecraft:stone"}} ~ ~.3 ~ {s['range'] / 2.6:.1f} .2 {s['range'] / 2.6:.1f} .2 160
    playsound minecraft:entity.generic.explode hostile @a ~ ~ ~ 3 .5
    {hurt(s['share'])}# who jumps in time is fine
    execute as @a[distance=..{s['range']},{ALIVE}] at @s unless block ~ ~-.3 ~ {free} run function wl:boss/shaken
    """)
    fn("boss/shaken", "function wl:boss/hit with storage wl:boss d\neffect give @s minecraft:levitation 1 14 true\neffect give @s minecraft:slowness 3 1 true")

    # ---- the box on its shoulders: dying mobs can't be found by commands, but whatever rides them can ask how they are
    fn("boss/box", f"""
    scoreboard players set #ride {V} 0
    execute on vehicle run scoreboard players set #ride {V} 1
    execute if score #ride {V} matches 0 run return run kill @s
    execute on vehicle unless data entity @s {{DeathTime:0s}} run scoreboard players set #ride {V} 2
    execute if score #ride {V} matches 2 run return run function wl:boss/died
    execute if score #foe {V} matches 6 on vehicle at @s run function wl:boss/second
    execute if score #foe {V} matches 16 on vehicle at @s run function wl:boss/show
    """)
    fn("boss/show", "\n".join(f"execute if score @s wl.bar matches {i} store result bossbar wl:b{i} value run data get entity @s Health\nexecute if score @s wl.bar matches {i} run bossbar set wl:b{i} players @a[distance=..70]" for i in range(4)))
    fn("boss/second", f"""
    function wl:boss/show
    execute if entity @s[tag=wl.t_burning] run particle minecraft:flame ~ ~1.4 ~ .6 .9 .6 .03 20
    execute if entity @s[tag=wl.t_burning] as @a[distance=..{A['range']},{ALIVE}] run damage @s {A['fire']} minecraft:on_fire
    execute if entity @s[tag=wl.t_poison] run particle minecraft:item_slime ~ ~1.4 ~ .6 .9 .6 .03 8
    execute if entity @s[tag=wl.t_poison] as @a[distance=..{A['range']},{ALIVE}] run effect give @s minecraft:poison {A['poison'] // 20} 0
    execute if entity @s[tag=wl.t_healing] run function wl:boss/mend
    execute if entity @s[tag=wl.t_leader] run scoreboard players add @s wl.pack 1
    execute if entity @s[tag=wl.t_leader] if score @s wl.pack matches {A['pack']}.. run function wl:boss/pack
    """)
    fn("boss/mend", f"""
    execute store result score #h {V} run data get entity @s Health 10
    execute store result score #m {V} run attribute @s minecraft:max_health get 10
    scoreboard players operation #q {V} = #m {V}
    scoreboard players set #100 {V} 100
    scoreboard players operation #q {V} /= #100 {V}
    scoreboard players operation #h {V} += #q {V}
    scoreboard players operation #h {V} < #m {V}
    execute store result entity @s Health float .1 run scoreboard players get #h {V}
    particle minecraft:heart ~ ~2.5 ~ .4 .3 .4 0 2
    """)
    fn("boss/pack", "scoreboard players set @s wl.pack 0\nplaysound wl:horde hostile @a ~ ~ ~ 1 1.2\nexecute unless entity @a[distance=..40] run return 0\ntag @p[distance=..40] add wl.prey\nexecute positioned ~2 ~.2 ~ run function wl:boss/runner\nexecute positioned ~-2 ~.2 ~ run function wl:boss/runner\nexecute positioned ~ ~.2 ~2 run function wl:boss/runner\ntag @a[tag=wl.prey] remove wl.prey")
    fn("boss/runner", f"execute unless block ~ ~ ~ {free} run return 0\nfunction wl:spawn/runner\nexecute as @e[type=minecraft:zombie,distance=..1.2,tag=!wl.boss,tag=!wl.brood] run function wl:boss/child")
    # ---- what you get: rolls, a gun nobody can build, a Dead Heart, and experience. More with every rank
    L = lambda t: f"loot spawn ~ ~1 ~ loot wl:cache/{t}"
    fn("boss/died", f"""
    execute if entity @s[tag=wl.done] run return 0
    tag @s add wl.done
    {L('boss')}
    scoreboard players operation #n {V} = @s wl.wave
    scoreboard players set #k {V} {R['loot']}
    scoreboard players operation #n {V} /= #k {V}
    execute if score #n {V} matches {R['extra'] + 1}.. run scoreboard players set #n {V} {R['extra']}
    scoreboard players operation #q {V} = @s wl.fl
    scoreboard players set #k {V} 5
    scoreboard players operation #q {V} /= #k {V}
    scoreboard players operation #n {V} += #q {V}
    execute if score #n {V} matches 1.. run function wl:boss/more
    """ + lines(lambda k: f"{roll('#r', 1, 100)}\nexecute if entity @s[tag=wl.b_{k}] if score #r {V} matches ..{F.BOSSES[k]['found']} run {L('boss_gun')}\n{roll('#r', 1, 100)}\nexecute if entity @s[tag=wl.b_{k}] if score #r {V} matches ..{F.BOSSES[k]['heart']} run loot spawn ~ ~1 ~ loot wl:cache/heart", F.BOSSES) + f"""
    scoreboard players operation #xp {V} = @s wl.fl
    scoreboard players set #k {V} {F.BOSS_XP // 3}
    scoreboard players operation #xp {V} *= #k {V}
    execute as @a[distance=..64,{ALIVE}] at @s run function wl:skill/gain_gunplay
    execute as @a[distance=..64,{ALIVE}] run experience add @s 200 points
    playsound minecraft:entity.ender_dragon.death hostile @a ~ ~ ~ 3 1.4
    playsound minecraft:ui.toast.challenge_complete master @a[distance=..64] ~ ~ ~ 60 .8
    particle minecraft:soul ~ ~1.4 ~ 1 1.4 1 .12 160
    particle minecraft:explosion_emitter ~ ~1 ~
    """ + lines(lambda k: f"execute if entity @s[tag=wl.b_{k}] run {say('@a[distance=..200]', T(F.BOSSES[k]['name'] + ' is dead.', 'gold'))}", F.BOSSES) + "\nkill @s")
    fn("boss/more", f"scoreboard players remove #n {V} 1\n{L('boss_one')}\nexecute if score #n {V} matches 1.. run function wl:boss/more")

    # ------------------------------------------------------------ the Soul Altar
    ALT = "@e[type=minecraft:item_display,tag=wl.d_altar,distance=..7,limit=1,sort=nearest]"
    fn("boss/open", f"execute store result score #n {V} run clear @s {pred('soul')} 0\nexecute store result storage wl:boss u.n int 1 run scoreboard players get #n {V}\nexecute store result storage wl:boss u.r int 1 run scoreboard players get #summoned {V}\nfunction wl:boss/menu with storage wl:boss u")
    body = [f"[{T('You carry ', 'gray')},{T('$(n) Human Souls', 'aqua')}]", T("Bandits carry them. Raiders sometimes do too.", "gray"), f"[{T('Bosses summoned so far: ', 'gray')},{T('$(r)', 'red')},{T('. Every one makes the next one harder, and what it leaves behind better.', 'gray')}]"]
    fn("boss/menu", "$" + dialog(T("Soul Altar", "dark_aqua", bold=True), body, [btn(T(f"{b['name']}: {b['souls']} Souls", "red"), 900 + i, T(b["tell"], "gray"), 240) for i, b in enumerate(F.BOSSES.values())], 1, "{label:" + T("Close") + "}", "close"))
    fn("boss/click", f"""
    scoreboard players operation #use {V} = @s wl.use
    scoreboard players set @s wl.use 0
    execute unless entity {ALT} run return 0
    execute store result score #diff {V} run difficulty
    execute if score #diff {V} matches 0 run return run {bar('@s', 'Nothing answers on Peaceful', 'yellow')}
    execute at {ALT} if entity @e[type=minecraft:zombie,tag=wl.boss,tag=wl.called,distance=..100] run return run {bar('@s', 'One at a time', 'yellow')}
    execute at {ALT} if entity @e[type=minecraft:marker,tag=wl.rite,distance=..100] run return run {bar('@s', 'One at a time', 'yellow')}
    execute store result score #n {V} run clear @s {pred('soul')} 0
    """ + "\n".join(f"execute if score #use {V} matches {900 + i} if score #n {V} matches ..{b['souls'] - 1} if entity @s[gamemode=!creative] run return run {bar('@s', 'You need ' + str(b['souls']) + ' Human Souls', 'red')}\nexecute if score #use {V} matches {900 + i} at {ALT} run function wl:boss/rite_{k}" for i, (k, b) in enumerate(F.BOSSES.items())))
    for k, b in F.BOSSES.items(): fn(f"boss/rite_{k}", f"""
        clear @s[gamemode=!creative] {pred('soul')} {b['souls']}
        summon minecraft:marker ~ ~1 ~ {{Tags:["wl.rite","wl.r_{k}"]}}
        {say('@a[distance=..100]', T(b['name'] + ' is coming.', 'dark_red', bold=True))}
        playsound minecraft:block.end_portal.spawn hostile @a ~ ~ ~ 3 .6
        schedule function wl:boss/rite 1t replace
        """)
    fn("boss/rite", f"execute as @e[type=minecraft:marker,tag=wl.rite] at @s run function wl:boss/riting\nexecute if entity @e[type=minecraft:marker,tag=wl.rite] run schedule function wl:boss/rite 2t replace")
    fn("boss/riting", f"""
    scoreboard players add @s wl.age 1
    particle minecraft:soul_fire_flame ~ ~ ~ .5 .3 .5 .04 6
    particle minecraft:soul ~ ~1 ~ 2 1 2 .06 6
    execute if score @s wl.age matches ..39 run return 0
    execute positioned ~ ~ ~3 if block ~ ~ ~ {free} if block ~ ~1 ~ {free} if block ~ ~2 ~ {free} run return run function wl:boss/come
    execute positioned ~3 ~ ~ if block ~ ~ ~ {free} if block ~ ~1 ~ {free} if block ~ ~2 ~ {free} run return run function wl:boss/come
    execute positioned ~-3 ~ ~ if block ~ ~ ~ {free} if block ~ ~1 ~ {free} if block ~ ~2 ~ {free} run return run function wl:boss/come
    execute positioned ~ ~ ~-3 if block ~ ~ ~ {free} if block ~ ~1 ~ {free} if block ~ ~2 ~ {free} run return run function wl:boss/come
    function wl:boss/come
    """)
    fn("boss/come", lines(lambda k: f"execute if entity @s[tag=wl.r_{k}] run function wl:spawn/{k}", F.BOSSES) + f"""
    scoreboard players add #summoned {V} 1
    tag @e[type=minecraft:zombie,tag=wl.boss,distance=..3] add wl.called
    particle minecraft:sonic_boom ~ ~1 ~
    execute if entity @a[distance=..64,{ALIVE}] run tag @p[distance=..64,{ALIVE}] add wl.hunted
    execute as @e[type=minecraft:zombie,tag=wl.called,distance=..3] run function wl:horde/hunt
    tag @a[tag=wl.hunted] remove wl.hunted
    kill @s
    """)
    # ---- a Dead Heart: more health for good. The game keeps the attribute, a new life brings it back
    H = F.HEART
    w(DP, "data/wl/advancement/heart.json", {"criteria": {"use": {"trigger": "minecraft:consume_item", "conditions": {"item": {"predicates": {"minecraft:custom_data": {"wl": "dead_heart"}}}}}}, "rewards": {"function": "wl:boss/heart"}})
    fn("boss/heart", f"""
    advancement revoke @s only wl:heart
    execute if score @s wl.hearts matches {H['most']}.. run give @s {arg('dead_heart')}
    execute if score @s wl.hearts matches {H['most']}.. run return run {bar('@s', 'Your body takes no more than ' + str(H['most']), 'yellow')}
    scoreboard players add @s wl.hearts 1
    function wl:boss/hearts
    effect give @s minecraft:instant_health 1 3 true
    playsound minecraft:entity.warden.heartbeat player @a ~ ~ ~ 2 1
    title @s actionbar {T('Two more hearts, for good', 'red')}
    """)
    fn("boss/hearts", "attribute @s minecraft:max_health modifier remove wl:hearts\n" + "\n".join(f"execute if score @s wl.hearts matches {i} run attribute @s minecraft:max_health modifier add wl:hearts {i * H['each']} add_value" for i in range(1, H["most"] + 1)))
    fn("boss/keep", f"scoreboard players set #ok {V} 0\nexecute store success score #ok {V} run attribute @s minecraft:max_health modifier value get wl:hearts\nexecute if score #ok {V} matches 0 run function wl:boss/hearts")

    # ------------------------------------------------------------ the tower. The marker in its first room runs it, one score for every floor: 0 quiet, 1 to 3 waves, 9 done
    W = F.TOWER; S_, N = F.S, W["floors"]; foe = f"@e[type=#wl:diggers,tag=wl.inside,distance=..70]"
    fs = [f"wl.f{i}" for i in range(N)]
    fn("tower/load", "\n".join(f"scoreboard objectives add {o} dummy" for o in fs))
    fn("tower/second", f"""
    execute unless score @s wl.stage matches 0.. run function wl:tower/new
    execute store result score #diff {V} run difficulty
    execute if score #diff {V} matches 0 run return 0
    execute if score @s wl.stage matches 2 run return run function wl:tower/empty
    execute as @a[distance=..26,tag=!wl.towered,{ALIVE}] run function wl:tower/hello
    tag @a[distance={W['near'] - 6}..] remove wl.towered
    tag @s add wl.this
    """ + "\n".join(f"execute unless score @s {fs[i]} matches 9 run function wl:tower/floor_{i}" for i in range(N)) + "\ntag @s remove wl.this")
    fn("tower/hello", f"tag @s add wl.towered\ntitle @s times 10 50 15\ntitle @s subtitle {T('Eight floors. Clear one and the stairs open', 'gray')}\ntitle @s title {T(W['name'], 'dark_red')}")
    fn("tower/new", "scoreboard players set @s wl.stage 1\n" + "\n".join(f"scoreboard players set @s {o} 0" for o in fs) + f"\nexecute store result score #y {V} run data get entity @s Pos[1]\nexecute as @e[type=minecraft:marker,tag=wl.tpost,distance=..70] run function wl:tower/level")
    fn("tower/level", f"execute store result score @s wl.fl run data get entity @s Pos[1]\nscoreboard players operation @s wl.fl -= #y {V}\nscoreboard players add @s wl.fl 3\nscoreboard players set #k {V} {S_}\nscoreboard players operation @s wl.fl /= #k {V}")
    # who is in there: a player close to one of its posts on that floor
    for i in range(N - 1):
        lv, dy = W["levels"][i], i * S_ - 2; posts = f"@e[type=minecraft:marker,tag=wl.p_tower_zombie,distance=..70,scores={{wl.fl={i}}}]"
        fn(f"tower/floor_{i}", f"""
        scoreboard players set #in {V} 0
        execute at {posts} positioned ~-3.5 ~-.5 ~-3.5 if entity @a[dx=6,dy=3,dz=6,{ALIVE}] run scoreboard players set #in {V} 1
        execute if score @s {fs[i]} matches 0 if score #in {V} matches 0 run return 0
        execute if score @s {fs[i]} matches 0 run return run function wl:tower/wave_{i}
        execute store result score #n {V} if entity @e[type=#wl:diggers,tag=wl.in{i},distance=..70]
        execute if score #n {V} matches 1..3 run scoreboard players add @s wl.left 1
        execute if score #n {V} matches 1..3 run effect give @e[type=#wl:diggers,tag=wl.in{i},distance=..70] minecraft:glowing 3 0 true
        # the last ones may not hide
        execute if score @s wl.left matches 40.. if score #in {V} matches 1 as @e[type=#wl:diggers,tag=wl.in{i},distance=..70] at @e[type=minecraft:marker,tag=wl.p_tower_zombie,distance=..70,scores={{wl.fl={i}}},sort=random,limit=1] run tp @s ~ ~ ~
        execute if score @s wl.left matches 40.. run scoreboard players set @s wl.left 0
        execute if score #n {V} matches 1.. if score #in {V} matches 1 run return run title @a[distance=..40,tag=wl.towered] actionbar [{T(f'Floor {i + 1}   ', 'gold')},{{score:{{name:"#n",objective:"{V}"}},color:"red"}},{T(' left', 'gray')}]
        execute if score #n {V} matches 1.. run return 0
        execute if score @s {fs[i]} matches ..{len(lv['waves']) - 1} if score #in {V} matches 1 run return run function wl:tower/wave_{i}
        execute if score @s {fs[i]} matches {len(lv['waves'])}.. run function wl:tower/clear_{i}
        """)
        fn(f"tower/wave_{i}", f"scoreboard players add @s {fs[i]} 1\nscoreboard players set @s wl.left 0\n" + "\n".join(f"execute if score @s {fs[i]} matches {j} run scoreboard players set #n {V} {n}" for j, n in enumerate(lv["waves"], 1)) + f"""
        # friends bring more of them
        execute store result score #m {V} if entity @a[distance=..40,tag=wl.towered,{ALIVE}]
        scoreboard players remove #m {V} 1
        execute if score #m {V} matches 1.. run scoreboard players operation #n {V} += #m {V}
        execute if score #m {V} matches 1.. run scoreboard players operation #n {V} += #m {V}
        execute as {posts} run tag @s add wl.now
        function wl:tower/fill_{i}
        tag @e[tag=wl.now] remove wl.now
        playsound wl:horde hostile @a[distance=..40] ~ ~{dy} ~ 2 1.1
        """)
        fn(f"tower/fill_{i}", f"scoreboard players remove #n {V} 1\nexecute unless entity @e[type=minecraft:marker,tag=wl.now,tag=!wl.taken,distance=..70] run tag @e[type=minecraft:marker,tag=wl.now] remove wl.taken\nexecute as @e[type=minecraft:marker,tag=wl.now,tag=!wl.taken,distance=..70,sort=random,limit=1] at @s run function wl:tower/one_{i}\nexecute if score #n {V} matches 1.. run function wl:tower/fill_{i}\nexecute if score #n {V} matches ..0 run tag @e[type=minecraft:marker,tag=wl.taken] remove wl.taken")
        fn(f"tower/one_{i}", f"tag @s add wl.taken\n{roll('#r', 1, 100)}\n{roll('#k', 0, len(lv['kinds']) - 1)}\nexecute if score #r {V} matches {F.KIND + 1}.. run function wl:spawn/walker\n" + "\n".join(f"execute if score #r {V} matches ..{F.KIND} if score #k {V} matches {j} run function wl:spawn/{k}" for j, k in enumerate(lv["kinds"])) + f"\nexecute as @e[type=#wl:diggers,distance=..1.2,tag=!wl.inside] run function wl:tower/member\ntag @e[type=#wl:diggers,distance=..1.2,tag=wl.inside,tag=!wl.placed] add wl.in{i}\ntag @e[type=#wl:diggers,distance=..1.2,tag=wl.inside] add wl.placed\nparticle minecraft:large_smoke ~ ~1 ~ .3 .6 .3 .02 12")
        fn(f"tower/clear_{i}", f"""
        scoreboard players set @s {fs[i]} 9
        execute at @e[type=minecraft:marker,tag=wl.p_tower_door,distance=..70,scores={{wl.fl={i}}}] run setblock ~ ~ ~ minecraft:air destroy
        execute at @e[type=minecraft:marker,tag=wl.p_tower_loot,distance=..70,scores={{wl.fl={i}}}] run setblock ~ ~ ~ minecraft:barrel[facing=up]{{LootTable:"wl:cache/tower"}}
        execute at @e[type=minecraft:marker,tag=wl.p_tower_door,distance=..70,scores={{wl.fl={i}}},limit=1] run playsound minecraft:block.iron_door.open block @a ~ ~ ~ 3 .6
        title @a[distance=..60,tag=wl.towered] times 5 40 10
        title @a[distance=..60,tag=wl.towered] subtitle {T('The stairs are open, and there is a barrel for you', 'gray')}
        title @a[distance=..60,tag=wl.towered] title {T(f'Floor {i + 1} is clear', 'gold')}
        scoreboard players set #xp {V} {W['xp']}
        execute as @a[distance=..60,tag=wl.towered,{ALIVE}] at @s run function wl:skill/gain_gunplay
        """)
    fn("tower/member", "tag @s add wl.inside\ndata merge entity @s {PersistenceRequired:1b,IsBaby:0b}\nattribute @s minecraft:follow_range base set 40")
    top = f"wl.f{N - 1}"; low = " ".join(f"if score @s {o} matches 9" for o in fs[:-1]); post = "@e[type=minecraft:marker,tag=wl.p_tower_boss,distance=..70,limit=1]"
    fn(f"tower/floor_{N - 1}", f"""
    execute if score @s {top} matches 1 at {post} unless entity @e[type=minecraft:zombie,tag=wl.ontop,distance=..80] run return run execute as @e[type=minecraft:marker,tag=wl.this,distance=..80,limit=1] at @s run function wl:tower/won
    execute if score @s {top} matches 1 run return 0
    scoreboard players set #in {V} 0
    execute at {post} positioned ~-10 ~-1 ~-10 if entity @a[dx=19,dy=8,dz=19,{ALIVE}] run scoreboard players set #in {V} 1
    execute if score #in {V} matches 0 run return 0
    scoreboard players set #ok {V} 0
    execute {low} run scoreboard players set #ok {V} 1
    execute if score #ok {V} matches 0 run return run title @a[distance=..70,tag=wl.towered] actionbar {T('It waits until the floors below are clear', 'yellow')}
    scoreboard players set @s {top} 1
    {roll('#r', 0, 3)}
    """ + "\n".join(f"execute if score #r {V} matches {i} at {post} run function wl:spawn/{k}" for i, k in enumerate(list(F.BOSSES)[:4])) + f"""
    execute at {post} run tag @e[type=minecraft:zombie,tag=wl.boss,distance=..4] add wl.ontop
    execute as @e[type=minecraft:zombie,tag=wl.ontop,distance=..80] run function wl:mob/remember
    {say(NEAR(70), T('You are not alone up here.', 'dark_red', bold=True))}
    """)
    fn("tower/won", f"""
    scoreboard players set @s {top} 9
    scoreboard players set @s wl.stage 2
    execute store result score @s wl.left run time query gametime
    scoreboard players add @s wl.left {W['back'] * 20}
    execute at @e[type=minecraft:marker,tag=wl.p_tower_top,distance=..70] run setblock ~ ~ ~ minecraft:barrel[facing=up]{{LootTable:"wl:cache/tower_top"}}
    title @a[distance=..70] times 10 60 20
    title @a[distance=..70] subtitle {T('What it guarded stands at its throne', 'gray')}
    title @a[distance=..70] title {T('The tower is yours', 'gold')}
    scoreboard players set #xp {V} {W['top']}
    execute as @a[distance=..70,{ALIVE}] at @s run function wl:skill/gain_gunplay
    """)
    fn("tower/empty", f"""
    execute if entity @a[distance=..40] run return 0
    execute store result score #now {V} run time query gametime
    execute if score #now {V} < @s wl.left run return 0
    function wl:tower/new
    execute at @e[type=minecraft:marker,tag=wl.p_tower_door,distance=..70] run setblock ~ ~ ~ minecraft:reinforced_deepslate
    """)

    # ------------------------------------------------------------ files
    w(DP, "data/wl/damage_type/boss.json", {"message_id": "wl.boss", "scaling": "never", "exhaustion": 0.1})
    p = os.path.join(RP, "assets/wl/lang/en_us.json"); s = json.load(open(p)); s.update({"death.attack.wl.boss": "%1$s was crushed", "death.attack.wl.boss.player": "%1$s was crushed by %2$s"}); w(RP, "assets/wl/lang/en_us.json", s)
    skins = {k: F.boss_skin(k, U.faces) for k in F.BOSSES}
    for k, im in skins.items():
        for layer in ("humanoid", "humanoid_leggings"): w(RP, f"assets/wl/textures/entity/equipment/{layer}/{k}.png", im)
        w(RP, f"assets/wl/equipment/{k}.json", {"layers": {l: [{"texture": f"wl:{k}"}] for l in ("humanoid", "humanoid_leggings")}})
    fn("kit_souls", f"# testing: souls and an altar\ngive @s {arg('soul')} 64\ngive @s {arg('altar')}\ngive @s {arg('dead_heart')} 2")
