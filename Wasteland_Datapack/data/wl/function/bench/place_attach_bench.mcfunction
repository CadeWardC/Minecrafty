execute unless block ~ ~ ~ #minecraft:replaceable run return run summon minecraft:item ~ ~.4 ~ {PickupDelay:5,Item:{"id": "minecraft:bat_spawn_egg", "count": 1, "components": {"minecraft:item_name": {"text": "Attachment Bench"}, "minecraft:item_model": "wl:attach_bench", "minecraft:lore": [{"text": "Fits scopes and accessories to your gun", "color": "gray", "italic": false}, {"text": "Place it, then right-click. Mine it to pick it up", "color": "gray", "italic": false}], "minecraft:rarity": "common", "minecraft:custom_data": {"wl": "attach_bench"}, "minecraft:max_stack_size": 16, "minecraft:entity_data": {"id": "minecraft:marker", "Tags": ["wl.place", "wl.b", "wl.b_attach_bench"]}}}}
scoreboard players set #rot wl.v 0
execute store result score #rot wl.v run data get entity @p[distance=..12] Rotation[0]
scoreboard players add #rot wl.v 405
scoreboard players operation #rot wl.v %= #180 wl.v
scoreboard players operation #rot wl.v /= #90 wl.v
setblock ~ ~ ~ minecraft:barrel[facing=up]{CustomName:[{"text": "\ue000\ue014\ue001", "font": "wl:bench", "color": "white"}, {"text": "Attachment Bench", "font": "minecraft:default", "color": "white"}]}
summon minecraft:interaction ~ ~-.01 ~ {width:0f,height:0f,response:false,Tags:["wl.bench","wl.b","wl.b_attach_bench"]}
summon minecraft:item_display ~ ~1 ~ {Tags:["wl.bench_model","wl.new"],item:{id:"minecraft:music_disc_5",count:1,components:{"minecraft:item_model":"wl:attach_bench"}},item_display:"none",transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,-.5f,0f],scale:[1.004f,1.004f,1.004f]}}
execute if score #rot wl.v matches 1 run data modify entity @e[type=item_display,tag=wl.new,distance=..2,limit=1] Rotation set value [90f,0f]
tag @e[type=item_display,tag=wl.new,distance=..2] remove wl.new
playsound minecraft:block.anvil.place block @a ~ ~ ~ .5 1.4
