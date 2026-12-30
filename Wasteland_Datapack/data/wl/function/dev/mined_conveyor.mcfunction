kill @e[type=minecraft:item,distance=..2,limit=1,sort=nearest,nbt={Item:{id:"minecraft:petrified_oak_slab"}}]
function wl:power/gone
summon minecraft:item ~ ~ ~ {PickupDelay:5,Item:{"id": "minecraft:bat_spawn_egg", "count": 1, "components": {"minecraft:item_name": {"text": "Conveyor Belt"}, "minecraft:item_model": "wl:conveyor", "minecraft:lore": [{"text": "Carries players, mobs and items the way you look when you place it. Tap to turn it, tap it with another one to go on. Hands power on to what touches it", "color": "gray", "italic": false}], "minecraft:rarity": "common", "minecraft:custom_data": {"wl": "conveyor"}, "minecraft:max_stack_size": 64, "minecraft:entity_data": {"id": "minecraft:marker", "Tags": ["wl.put", "wl.k_conveyor"]}}}}
kill @s
