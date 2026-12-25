"""Java bombs and armor: things that fly in a curve and blow up or burn, and what armor looks like. Called by build_java.py, which passes its helpers."""
import gadgets, gear
from cars import HITS
from gear import MISSILE, BOMBS, THROWN, WAIT, FLY, ARMOR

def build(B):
    w, fn, T, J, DP, RP, pred = (B[k] for k in ("w", "fn", "T", "J", "DP", "RP", "pred")); V = "wl.v"; ALIVE = "gamemode=!creative,gamemode=!spectator,tag=!wl.safe"; lines = lambda f, l: "\n".join(f(x) for x in l)
    NEW = "@e[type=minecraft:item_display,tag=wl.new,distance=..4,limit=1]"; BY = "@a[tag=wl.shooter,limit=1]"
    # ---- throwing: like the guns, this fires every tick while right-click is held
    for k in THROWN:
        w(DP, f"data/wl/advancement/throw_{k}.json", {"criteria": {"use": {"trigger": "minecraft:using_item", "conditions": {"item": {"predicates": {"minecraft:custom_data": {"bomb": k}}}}}}, "rewards": {"function": f"wl:bomb/throw_{k}"}})
        fn(f"bomb/throw_{k}", f"""
        advancement revoke @s only wl:throw_{k}
        execute if score @s wl.th matches 1.. run return 0
        scoreboard players set @s wl.th {WAIT}
        clear @s[gamemode=!creative] {pred(k)} 1
        execute at @s run playsound minecraft:entity.snowball.throw player @a ~ ~ ~ 1 .7
        execute at @s run function wl:bomb/go_{k}
        """)
    def throw(k, d):
        fn(f"bomb/go_{k}", f"""
        execute anchored eyes positioned ^ ^-.1 ^.4 run summon minecraft:item_display ~ ~ ~ {{Tags:["wl.bomb","wl.b_{k}","wl.new"],teleport_duration:1,item:{{id:"minecraft:music_disc_5",count:1,components:{{"minecraft:item_model":"wl:{k}"}}}},transformation:{{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[.55f,.55f,.55f]}}}}
        execute anchored eyes positioned ^ ^-.1 ^.4 run tp {NEW} ~ ~ ~ ~ ~
        scoreboard players set {NEW} wl.age {FLY}
        scoreboard players operation {NEW} wl.pid = @s wl.pid
        tag {NEW} remove wl.new
        """)
        steps = [round(.4 * i, 2) for i in range(1, int(d["speed"] / .4) + 1)] + [d["speed"]]
        fn(f"bomb/fly_{k}", lines(lambda s: f"execute unless block ^ ^ ^{s} #wl:bullet_pass positioned ^ ^ ^{round(s - .4, 2)} run return run function wl:bomb/{'arm' if 'fuse' in d else 'land'}_{k}", steps) + "\n" + lines(lambda s: f"execute positioned ^ ^ ^{s} positioned ~ ~-.9 ~ if entity @e[type=#wl:hostile,tag=!wl.pet,distance=..1.2] positioned ~ ~.9 ~ run return run function wl:bomb/{'arm' if 'fuse' in d else 'land'}_{k}", [round(d["speed"] / 2, 2), d["speed"]] if d["speed"] > 1 else [d["speed"]]) + f"""
        execute store result score #p {V} run data get entity @s Rotation[1]
        execute if score #p {V} matches ..{int(88 - d['drop'])} run return run tp @s ^ ^ ^{d['speed']} ~ ~{d['drop']}
        tp @s ^ ^ ^{d['speed']}
        """)
    for k, d in {**BOMBS, "missile": MISSILE, "rc_car": gadgets.BLAST}.items():
        if "speed" in d: throw(k, d)
        # it lies there, beeps quicker and quicker, zombies run to it, then it goes off. A bat nobody can see is what they are after: they need something alive
        if "fuse" in d:
            fn(f"bomb/arm_{k}", f"""
            tag @s add wl.armed
            scoreboard players set @s wl.age {d['fuse']}
            tp @s ~ ~ ~ ~ 0
            summon minecraft:bat ~ ~ ~ {{Tags:["wl.lure"],NoAI:1b,NoGravity:1b,Silent:1b,PersistenceRequired:1b,Health:20f,DeathLootTable:"minecraft:empty",active_effects:[{{id:"minecraft:invisibility",amplifier:0b,duration:-1,show_particles:0b}},{{id:"minecraft:resistance",amplifier:127b,duration:-1,show_particles:0b}}]}}
            """)
            fn(f"bomb/fuse_{k}", f"""
            execute if score @s wl.age matches ..0 run kill @e[type=minecraft:bat,tag=wl.lure,distance=..2]
            execute if score @s wl.age matches ..0 run return run function wl:bomb/land_{k}
            execute if block ~ ~-.4 ~ #wl:bullet_pass run tp @s ~ ~-.4 ~
            execute unless block ~ ~-.4 ~ #wl:bullet_pass if block ~ ~-.15 ~ #wl:bullet_pass run tp @s ~ ~-.1 ~
            execute at @s run tp @e[type=minecraft:bat,tag=wl.lure,distance=..2,limit=1,sort=nearest] ~ ~ ~
            scoreboard players set #12 {V} 12
            scoreboard players operation #r {V} = @s wl.age
            execute if score @s wl.age matches 51.. run scoreboard players operation #r {V} %= #12 {V}
            execute if score @s wl.age matches 21..50 run scoreboard players operation #r {V} %= #6 {V}
            execute if score @s wl.age matches ..20 run scoreboard players operation #r {V} %= #3 {V}
            execute if score #r {V} matches 0 run playsound minecraft:block.note_block.bit player @a ~ ~ ~ 2 2
            execute if score #r {V} matches 0 run particle minecraft:dust{{color:[1f,.1f,.1f],scale:1.2f}} ~ ~.4 ~ .05 .05 .05 0 3
            scoreboard players operation #r {V} = @s wl.age
            scoreboard players operation #r {V} %= #10 {V}
            execute if score #r {V} matches 0 as @e[type=#wl:diggers,tag=wl.z,tag=!wl.asleep,distance=..{d['lure']},limit={d['crowd']},sort=nearest] run function wl:bomb/lure
            execute if score #r {V} matches 5 as @e[type=#wl:diggers,tag=wl.lured,distance=..{d['lure'] + 6}] run function wl:bomb/lured
            """)
        burns = "last" in d
        fn(f"bomb/land_{k}", f"""
        scoreboard players operation #pid {V} = @s wl.pid
        execute as @a if score @s wl.pid = #pid {V} run tag @s add wl.shooter
        """ + (f"""
        playsound minecraft:block.glass.break player @a ~ ~ ~ 1.5 .8
        playsound minecraft:item.firecharge.use player @a ~ ~ ~ 1.5 .7
        summon minecraft:marker ~ ~ ~ {{Tags:["wl.fire","wl.new"]}}
        scoreboard players set @e[type=minecraft:marker,tag=wl.new,distance=..1] wl.age {d['last']}
        scoreboard players operation @e[type=minecraft:marker,tag=wl.new,distance=..1] wl.pid = #pid {V}
        tag @e[type=minecraft:marker,tag=wl.new,distance=..1] remove wl.new
        """ if burns else f"""
        particle minecraft:explosion_emitter ~ ~.3 ~
        playsound minecraft:entity.generic.explode player @a ~ ~ ~ 4 .9
        scoreboard players set #gx {V} 0
        execute as @e[type=#wl:hostile,tag=!wl.pet,distance=..{d['radius'] / 2}] run function wl:bomb/hit {{n:{d['near']}}}
        execute as @e[type=#wl:hostile,tag=!wl.pet,distance={d['radius'] / 2}..{d['radius']}] run function wl:bomb/hit {{n:{d['far']}}}
        execute as @a[distance=..{d['radius'] / 2},{ALIVE}] run damage @s {d['self']} wl:blast
        execute as @a[distance={d['radius'] / 2}..{d['radius']},{ALIVE}] run damage @s {d['self'] // 2} wl:blast
        execute as @e[type=minecraft:pig,tag=wl.car,distance=..{d['radius']}] run scoreboard players remove @s wl.hp {HITS['blast']}
        execute if score #gx {V} matches 1.. as {BY} run function wl:skill/shot
        """) + f"""
        scoreboard players set #noise {V} {d['heard']}
        execute as {BY} at @s run function wl:gun/noise
        tag @a[tag=wl.shooter] remove wl.shooter
        kill @s
        """)
    fn("bomb/hit", f"""
    execute unless data entity @s {{DeathTime:0s}} run return 0
    execute store result score #h {V} run data get entity @s Health 100
    $scoreboard players set #d {V} $(n)
    scoreboard players operation #d {V} *= #100 {V}
    execute if score #h {V} > #d {V} run scoreboard players operation #h {V} = #d {V}
    scoreboard players operation #gx {V} += #h {V}
    # a blast knocks the shield out of the way
    execute if entity @s[tag=wl.riot] run function wl:mob/shock
    $execute if entity {BY} run return run damage @s $(n) wl:blast by {BY}
    $damage @s $(n) wl:blast
    """)
    F = BOMBS["molotov"]
    # a zombie hears the beeping. mob/think leaves it alone while it has the tag
    # whoever it is after has to go out of its mind first: for a moment it sees nothing, then the bat is what hurt it
    fn("bomb/lure", f"""
    effect give @s minecraft:speed 1 1 true
    execute if entity @s[tag=!wl.lured] run attribute @s minecraft:follow_range base set 0
    tag @s add wl.lured
    """)
    fn("bomb/lured", f"""
    scoreboard players set #seen {V} 0
    execute on target if entity @s[type=minecraft:bat,tag=wl.lure] run scoreboard players set #seen {V} 1
    execute if score #seen {V} matches 1 run return 0
    attribute @s minecraft:follow_range base set 64
    damage @s 0.01 wl:nudge by @e[type=minecraft:bat,tag=wl.lure,limit=1,sort=nearest]
    """)
    fn("bomb/tick", f"""
    scoreboard players remove @s wl.age 1
    """ + lines(lambda k: f"execute if entity @s[tag=wl.armed,tag=wl.b_{k}] run return run function wl:bomb/fuse_{k}", [k for k, d in BOMBS.items() if "fuse" in d]) + f"""
    execute if score @s wl.age matches ..0 run return run kill @s
    particle minecraft:smoke ~ ~ ~ 0 0 0 .01 1
    """ + lines(lambda k: f"execute if entity @s[tag=wl.b_{k}] run return run function wl:bomb/fly_{k}", [*BOMBS, "missile"]))
    fn("bomb/burn", f"""
    scoreboard players remove @s wl.age 1
    execute if score @s wl.age matches ..0 run return run kill @s
    execute if block ~ ~-1 ~ #wl:walk_through run tp @s ~ ~-1 ~
    execute align y run particle minecraft:flame ~ ~.2 ~ {F['radius'] / 2.4:.1f} .1 {F['radius'] / 2.4:.1f} .02 40
    execute align y run particle minecraft:smoke ~ ~.8 ~ {F['radius'] / 2.4:.1f} .3 {F['radius'] / 2.4:.1f} .01 12
    playsound minecraft:block.fire.ambient player @a ~ ~ ~ 1 1
    scoreboard players operation #pid {V} = @s wl.pid
    execute as @a if score @s wl.pid = #pid {V} run tag @s add wl.shooter
    execute positioned ~ ~-.5 ~ as @e[type=#wl:hostile,tag=!wl.pet,distance=..{F['radius']}] run function wl:bomb/scorch
    execute positioned ~ ~-.5 ~ as @a[distance=..{F['radius']},{ALIVE}] run damage @s {F['self']} minecraft:on_fire
    tag @a[tag=wl.shooter] remove wl.shooter
    """)
    fn("bomb/scorch", f"""
    execute unless data entity @s {{DeathTime:0s}} run return 0
    data modify entity @s Fire set value {F['burn'] * 20}s
    execute if entity {BY} run return run damage @s {F['hurt']} wl:trap by {BY}
    damage @s {F['hurt']} wl:trap
    """)
    fn("kit_oil", "# testing: bombs, special ammo, armor and medicine\n" + lines(lambda q: f"give @s {B['arg'](q[0])} {q[1]}", gear.KIT.items()))

    # ---- armor
    for a in ARMOR:
        for legs, layer in ((0, "humanoid"), (1, "humanoid_leggings")): w(RP, f"assets/wl/textures/entity/equipment/{layer}/{a}_armor.png", gear.worn(a, legs))
        w(RP, f"assets/wl/equipment/{a}_armor.json", {"layers": {l: [{"texture": f"wl:{a}_armor"}] for l in ("humanoid", "humanoid_leggings")}})
