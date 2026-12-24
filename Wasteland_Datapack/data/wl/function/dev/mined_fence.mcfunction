kill @e[type=minecraft:item,distance=..2,limit=1,sort=nearest,nbt={Item:{id:"minecraft:barrier"}}]
function wl:power/gone
summon minecraft:item ~ ~ ~ {PickupDelay:5,Item:{"id": "minecraft:bat_spawn_egg", "count": 1, "components": {"minecraft:item_name": {"text": "Electric Fence"}, "minecraft:item_model": "wl:fence", "minecraft:lore": [{"text": "Shocks and stuns zombies. Pieces that touch share power. Uses 2 W", "color": "gray", "italic": false}], "minecraft:rarity": "common", "minecraft:custom_data": {"wl": "fence"}, "minecraft:max_stack_size": 64, "minecraft:entity_data": {"id": "minecraft:marker", "Tags": ["wl.put", "wl.k_fence"]}}}}
kill @s
