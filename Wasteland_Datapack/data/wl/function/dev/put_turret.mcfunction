execute unless block ~ ~ ~ #minecraft:replaceable run return run summon minecraft:item ~ ~ ~ {PickupDelay:5,Item:{"id": "minecraft:bat_spawn_egg", "count": 1, "components": {"minecraft:item_name": {"text": "Auto Turret"}, "minecraft:item_model": "wl:turret_item", "minecraft:lore": [{"text": "Shoots zombies. Open it and put in Pistol Ammo", "color": "gray", "italic": false}], "minecraft:rarity": "common", "minecraft:custom_data": {"wl": "turret"}, "minecraft:max_stack_size": 16, "minecraft:entity_data": {"id": "minecraft:marker", "Tags": ["wl.put", "wl.k_turret"]}}}}
setblock ~ ~ ~ minecraft:barrel{CustomName:"Auto Turret: put in Pistol Ammo"}
summon minecraft:item_display ~ ~.5 ~ {Tags:["wl.dev","wl.d_turret","wl.new"],item:{id:"minecraft:music_disc_5",count:1,components:{"minecraft:item_model":"wl:empty"}},item_display:"none",transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[1.004f,1.004f,1.004f]}}
scoreboard players set @e[type=minecraft:item_display,tag=wl.new,distance=..1] wl.hp 100
scoreboard players set @e[type=minecraft:item_display,tag=wl.new,distance=..1] wl.pw 0
tag @e[type=minecraft:item_display,tag=wl.new,distance=..1] remove wl.new
summon minecraft:item_display ~ ~1.5 ~ {Tags:["wl.head"],teleport_duration:3,item:{id:"minecraft:music_disc_5",count:1,components:{"minecraft:item_model":"wl:turret_head"}},item_display:"none"}
summon minecraft:item_display ~ ~1.05 ~ {Tags:["wl.head","wl.shell"],item:{id:"minecraft:music_disc_5",count:1,components:{"minecraft:item_model":"wl:turret"}},item_display:"none",transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,-.55f,0f],scale:[1.004f,1.004f,1.004f]}}
playsound minecraft:block.anvil.place block @a ~ ~ ~ .4 1.6
