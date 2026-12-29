scoreboard players set #keep wl.v 1
execute if block ~ ~-1 ~ #minecraft:replaceable run scoreboard players set #keep wl.v 0
execute unless block ~ ~ ~ #minecraft:air unless block ~ ~ ~ minecraft:fire run scoreboard players set #keep wl.v 0
execute if entity @a[distance=..8,scores={wl.dewire=1..}] run scoreboard players set #keep wl.v 0
execute if entity @a[distance=..8,gamemode=creative] run scoreboard players set #keep wl.v 0
execute if score #keep wl.v matches 1 run return run function wl:dev/keep_wire
kill @e[type=minecraft:item,distance=..2,limit=1,sort=nearest,nbt={Item:{id:"minecraft:gray_carpet"}}]
summon minecraft:item ~ ~ ~ {PickupDelay:5,Item:{"id": "minecraft:bat_spawn_egg", "count": 1, "components": {"minecraft:item_name": {"text": "Barbed Wire"}, "minecraft:item_model": "wl:wire", "minecraft:lore": [{"text": "Slows and cuts zombies. Nothing they do can break it", "color": "gray", "italic": false}], "minecraft:rarity": "common", "minecraft:custom_data": {"wl": "wire"}, "minecraft:max_stack_size": 64, "minecraft:entity_data": {"id": "minecraft:marker", "Tags": ["wl.put", "wl.k_wire"]}}}}
kill @s
