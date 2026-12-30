kill @e[type=minecraft:item,distance=..2,limit=1,sort=nearest,nbt={Item:{id:"minecraft:waxed_copper_grate"}}]
function wl:power/gone
summon minecraft:item ~ ~ ~ {PickupDelay:5,Item:{"id": "minecraft:bat_spawn_egg", "count": 1, "components": {"minecraft:item_name": {"text": "Advanced Sorter"}, "minecraft:item_model": "wl:sorter_pro", "minecraft:lore": [{"text": "Use an item on one of its 4 sides and it goes out there. Tells 9 items apart. An empty hand picks the side for all the rest. Uses 20 W", "color": "gray", "italic": false}], "minecraft:rarity": "common", "minecraft:custom_data": {"wl": "sorter_pro"}, "minecraft:max_stack_size": 64, "minecraft:entity_data": {"id": "minecraft:marker", "Tags": ["wl.put", "wl.k_sorter_pro"]}}}}
kill @s
