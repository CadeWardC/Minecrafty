kill @e[type=minecraft:item,distance=..2,limit=1,sort=nearest,nbt={Item:{id:"minecraft:waxed_copper_grate"}}]
function wl:power/gone
summon minecraft:item ~ ~ ~ {PickupDelay:5,Item:{"id": "minecraft:bat_spawn_egg", "count": 1, "components": {"minecraft:item_name": {"text": "Chest Unloader"}, "minecraft:item_model": "wl:unloader", "minecraft:lore": [{"text": "Takes items out of a chest or barrel next to it and puts them on a belt, into a Sorter or another chest. Uses 10 W", "color": "gray", "italic": false}], "minecraft:rarity": "common", "minecraft:custom_data": {"wl": "unloader"}, "minecraft:max_stack_size": 64, "minecraft:entity_data": {"id": "minecraft:marker", "Tags": ["wl.put", "wl.k_unloader"]}}}}
kill @s
