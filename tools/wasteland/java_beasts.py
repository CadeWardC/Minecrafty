"""Java zombie dogs (wolves that hate everybody) and zombie birds (a phantom nobody sees that carries the bird). Called by build_java.py."""
import os
from PIL import Image
import beasts
from beasts import BEASTS, WILD, BODY, WING, HINGE, SIZE, swatch

def build(B):
    w, fn, T, J, DP, RP = (B[k] for k in ("w", "fn", "T", "J", "DP", "RP")); V = "wl.v"; ALIVE = "gamemode=!creative,gamemode=!spectator,tag=!wl.safe"
    DOG, BIRD, LOOK = "@e[type=minecraft:wolf,tag=wl.dog", "@e[type=minecraft:phantom,tag=wl.bird", "@e[type=minecraft:item_display,tag=wl.birdlook"
    D, F = BEASTS["dog"], BEASTS["bird"]
    # every tick: the bird on top looks where the phantom flies. A wolf that is not ours is somebody's friend: guns, traps and turrets let it be
    fn("beast/tick", f"""
    tag @e[type=minecraft:wolf,tag=!wl.dog,tag=!wl.pet] add wl.pet
    execute as {BIRD}] at @s on passengers run rotate @s ~ 0
    """)
    fn("beast/half", f"""
    execute as {DOG}] at @s run function wl:beast/dog
    execute as {BIRD}] at @s unless entity @a[distance=..{WILD['leave']}] run function wl:beast/gone
    # a bird without its phantom falls apart
    tag {LOOK}] add wl.lost
    execute as {BIRD}] on passengers run tag @s remove wl.lost
    kill {LOOK},tag=wl.lost]
    """)
    fn("beast/dog", f"""
    execute unless entity @a[distance=..{WILD['leave']}] run return run function wl:beast/gone
    scoreboard players set #t {V} 0
    execute on target run scoreboard players set #t {V} 1
    execute if score #t {V} matches 1 run return 0
    damage @s 0.01 wl:nudge by @p[distance=..{WILD['sees']},{ALIVE}]
    """)
    fn("beast/gone", "execute on passengers run kill @s\ndata remove entity @s CustomName\ntp @s ~ -600 ~\nkill @s")
    fn("beast/peace", f"execute as {DOG}] run function wl:beast/gone\nexecute as {BIRD}] run function wl:beast/gone")
    # ---- one of each. The game sets the health of wolves and the strength of phantoms anew whenever they load, so what differs is added on top
    loot = lambda k: f"wl:entities/{k}"
    dog = J({"Tags": ["wl.dog", "wl.beast", "wl.new_beast"], "variant": "wl:zombie", "Age": 0, "DeathLootTable": loot("dog"), "CustomName": {"text": D["name"]}, "attributes": [{"id": "minecraft:max_health", "base": 8, "modifiers": [{"id": "wl:beast", "amount": D["hp"] - 8, "operation": "add_value"}]}, {"id": "minecraft:movement_speed", "base": D["speed"]}, {"id": "minecraft:attack_damage", "base": D["damage"]}, {"id": "minecraft:follow_range", "base": WILD["sees"]}], "Health": D["hp"]})
    fn("spawn/dog", f"summon minecraft:wolf ~ ~ ~ {dog}")
    # without any data the game gives it a place to circle around
    fn("spawn/bird", "summon minecraft:phantom ~ ~ ~\nexecute as @e[type=minecraft:phantom,tag=!wl.bird,distance=..1,limit=1,sort=nearest] at @s run function wl:beast/make_bird")
    # whatever sits on its head keeps the sun off
    fn("beast/make_bird", f"""
    tag @s add wl.bird
    tag @s add wl.beast
    data merge entity @s {J({"size": 0, "DeathLootTable": loot("bird"), "CustomName": {"text": F["name"]}, "equipment": {"head": {"id": "minecraft:stone_button", "count": 1}}, "drop_chances": {"head": 0.0}})}
    effect give @s minecraft:invisibility infinite 0 true
    attribute @s minecraft:max_health base set {F['hp']}
    attribute @s minecraft:attack_damage base set 6
    attribute @s minecraft:attack_damage modifier add wl:beast {F['damage'] - 6} add_value
    data modify entity @s Health set value {F['hp']}f
    summon minecraft:item_display ~ ~ ~ {{Tags:["wl.birdlook","wl.new"],teleport_duration:2,item:{{id:"minecraft:music_disc_5",count:1,components:{{"minecraft:item_model":"wl:zombie_bird"}}}},item_display:"none",transformation:{{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,-.1f,0f],scale:[{SIZE}f,{SIZE}f,{SIZE}f]}}}}
    ride @e[type=minecraft:item_display,tag=wl.new,distance=..2,limit=1] mount @s
    tag @e[type=minecraft:item_display,tag=wl.new,distance=..2] remove wl.new
    """)
    for root in ("", B["OV"] + "/"):
        for k, m in BEASTS.items(): w(DP, f"{root}data/wl/loot_table/entities/{k}.json", {"type": "minecraft:entity", "pools": [B["pool"](i, c, a, b, bool(root)) for i, c, a, b in m["loot"]]})
    # ---- a pack for whoever runs this
    fn("beast/dogs", f"""
    execute store result score #n {V} run random value {D['pack'][0]}..{D['pack'][1]}
    execute store result storage wl:mob b.yaw int 1 run random value 0..359
    function wl:beast/dogs_at with storage wl:mob b
    execute at @s run playsound minecraft:entity.wolf.growl hostile @s ~ ~ ~ 1 .6
    """)
    fn("beast/dogs_at", f"$execute rotated $(yaw) 0 positioned ^ ^ ^{WILD['distance']} run function wl:beast/dogs_fill")
    fn("beast/dogs_fill", f"""
    execute if score #n {V} matches ..0 run return run function wl:beast/dogs_spread
    scoreboard players remove #n {V} 1
    function wl:spawn/dog
    function wl:beast/dogs_fill
    """)
    fn("beast/dogs_spread", f"""
    execute store success score #ok {V} run spreadplayers ~ ~ 1 5 false @e[tag=wl.new_beast]
    execute if score #ok {V} matches 0 as @e[tag=wl.new_beast] run function wl:beast/gone
    tag @e[tag=wl.new_beast] remove wl.new_beast
    """)
    # they circle above whoever they came for: only somebody close below gets their attention
    fn("beast/birds", f"""
    execute store result score #bx {V} run data get entity @s Pos[0]
    execute store result score #by {V} run data get entity @s Pos[1]
    execute store result score #bz {V} run data get entity @s Pos[2]
    scoreboard players add #by {V} {WILD['high']}
    execute store result score #n {V} run random value {F['pack'][0]}..{F['pack'][1]}
    execute store result storage wl:mob b.yaw int 1 run random value 0..359
    function wl:beast/birds_at with storage wl:mob b
    execute at @s run playsound minecraft:entity.phantom.ambient hostile @s ~ ~ ~ 1 .6
    """)
    fn("beast/birds_at", f"$execute rotated $(yaw) 0 positioned ^ ^{WILD['high']} ^{WILD['distance'] - 8} run function wl:beast/birds_fill")
    fn("beast/birds_fill", f"""
    execute if score #n {V} matches ..0 run return 0
    scoreboard players remove #n {V} 1
    execute if block ~ ~ ~ #minecraft:air run function wl:spawn/bird
    execute as @n[type=minecraft:phantom,tag=wl.bird,distance=..1] run function wl:beast/over
    execute positioned ~2 ~1 ~1 run function wl:beast/birds_fill
    """)
    fn("beast/over", "\n".join(f"execute store result entity @s anchor_pos[{i}] int 1 run scoreboard players get #b{a} {V}" for i, a in enumerate("xyz")))
    # ---- when they come: once a second, only in the Overworld and not on Peaceful
    fn("beast/second", f"""
    scoreboard players add #wild {V} 1
    execute if score #wild {V} matches ..{WILD['every'] - 1} run return 0
    scoreboard players set #wild {V} 0
    execute store result score #n {V} run gamerule spawn_mobs
    execute if score #n {V} matches 0 run return 0
    execute as @a[{ALIVE},predicate=wl:overworld] at @s run function wl:beast/maybe
    """)
    fn("beast/maybe", f"""
    execute store result score #r {V} run random value 1..100
    execute if score #night {V} matches 0 if score #r {V} matches {WILD['day'] + 1}.. run return 0
    execute if score #r {V} matches {WILD['night'] + 1}.. run return 0
    function wl:beast/room
    execute if score #n {V} matches {WILD['most']}.. run return 0
    execute store result score #r {V} run random value 1..10
    execute if score #r {V} matches ..6 run return run function wl:beast/dogs
    function wl:beast/birds
    """)
    fn("beast/room", f"execute store result score #n {V} if entity @e[tag=wl.beast,distance=..{WILD['near']}]")
    fn("beast/horde", f"""
    execute store result score #r {V} run random value 1..100
    execute if score #r {V} matches {WILD['horde'] + 1}.. run return 0
    function wl:beast/room
    execute if score #n {V} matches ..{WILD['most'] - 1} run function wl:beast/dogs
    """)
    # ---- looks
    w(DP, "data/wl/wolf_variant/zombie.json", {**{a: {q: "wl:entity/zombie_dog" for q in ("angry", "tame", "wild")} for a in ("assets", "baby_assets")}, "spawn_conditions": []})
    def png(path, im): p = os.path.join(RP, path); os.makedirs(os.path.dirname(p), exist_ok=True); im.save(p)
    png("assets/wl/textures/entity/zombie_dog.png", beasts.dog()); sheet = beasts.feathers(); png("assets/wl/textures/item/zombie_bird.png", sheet)
    png("assets/minecraft/textures/entity/phantom/phantom_eyes.png", Image.new("RGBA", (64, 64)))        # they would float in front of the bird
    # the wings: the same ones at four angles, each on a picture that only shows them when it is their turn
    N = 4; TURN = (24, 8, -16, 2); els = []
    for i in range(N):
        im = Image.new("RGBA", (32, 32 * N)); im.paste(sheet, (0, 32 * i)); png(f"assets/wl/textures/item/zombie_wing_{i}.png", im); w(RP, f"assets/wl/textures/item/zombie_wing_{i}.png.mcmeta", {"animation": {"frametime": 2}})
    def el(a, b, c, tex, turn=None):
        u, v = swatch(c); face = {"texture": tex, "uv": [u / 2, v / 2, u / 2 + 4, v / 2 + 4]}; x = sorted((a[0], b[0]))
        els.append({"from": [round(8 + x[0], 2), round(8 + a[1], 2), round(8 + a[2], 2)], "to": [round(8 + x[1], 2), round(8 + b[1], 2), round(8 + b[2], 2)], **({"rotation": turn} if turn else {}), "faces": {q: face for q in ("north", "south", "east", "west", "up", "down")}})
    for a, b, c in BODY: el(a, b, c, "#body")
    for i, t in enumerate(TURN):
        for m in (1, -1):
            for a, b, c in WING: el((a[0] * m, *a[1:]), (b[0] * m, *b[1:]), c, f"#wing{i}", {"origin": [8 + HINGE[0] * m, 8 + HINGE[1], 8], "axis": "z", "angle": t * m})
    w(RP, "assets/wl/models/item/zombie_bird.json", {"textures": {"body": "wl:item/zombie_bird", "particle": "wl:item/zombie_bird", **{f"wing{i}": f"wl:item/zombie_wing_{i}" for i in range(N)}}, "elements": els})
    w(RP, "assets/wl/items/zombie_bird.json", {"model": {"type": "minecraft:model", "model": "wl:item/zombie_bird"}})
