execute unless block ~ ~ ~ #minecraft:replaceable run return run summon minecraft:item ~ ~ ~ {PickupDelay:5,Item:{"id": "minecraft:bat_spawn_egg", "count": 1, "components": {"minecraft:item_name": {"text": "Spotlight"}, "minecraft:item_model": "wl:spotlight", "minecraft:lore": [{"text": "Slows zombies in front of it. Uses 15 W", "color": "gray", "italic": false}], "minecraft:rarity": "common", "minecraft:custom_data": {"wl": "spotlight"}, "minecraft:max_stack_size": 64, "minecraft:entity_data": {"id": "minecraft:marker", "Tags": ["wl.put", "wl.k_spotlight"]}}}}
setblock ~ ~ ~ minecraft:waxed_copper_bulb
summon minecraft:item_display ~ ~.5 ~ {Tags:["wl.dev","wl.d_spotlight","wl.new"],item:{id:"minecraft:music_disc_5",count:1,components:{"minecraft:item_model":"wl:spotlight"}},item_display:"none",transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[1.004f,1.004f,1.004f]}}
scoreboard players set @e[type=minecraft:item_display,tag=wl.new,distance=..1] wl.hp 40
scoreboard players set @e[type=minecraft:item_display,tag=wl.new,distance=..1] wl.pw 0
execute as @e[type=minecraft:item_display,tag=wl.new,distance=..1] at @s run function wl:power/new_spotlight
tag @e[type=minecraft:item_display,tag=wl.new,distance=..1] remove wl.new
playsound minecraft:block.anvil.place block @a ~ ~ ~ .4 1.6
