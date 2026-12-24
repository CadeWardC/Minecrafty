kill @e[type=minecraft:item,distance=..2,limit=1,sort=nearest,nbt={Item:{id:"minecraft:waxed_lightning_rod"}}]
function wl:power/gone
summon minecraft:item ~ ~ ~ {PickupDelay:5,Item:{"id": "minecraft:bat_spawn_egg", "count": 1, "components": {"minecraft:item_name": {"text": "Power Pole"}, "minecraft:item_model": "wl:pole", "minecraft:lore": [{"text": "Carries cables. Stack a few and zombies can't reach", "color": "gray", "italic": false}], "minecraft:rarity": "common", "minecraft:custom_data": {"wl": "pole"}, "minecraft:max_stack_size": 64, "minecraft:entity_data": {"id": "minecraft:marker", "Tags": ["wl.put", "wl.k_pole"]}}}}
kill @s
