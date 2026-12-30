kill @e[type=minecraft:item,distance=..2,limit=1,sort=nearest,nbt={Item:{id:"minecraft:waxed_copper_grate"}}]
function wl:power/gone
summon minecraft:item ~ ~ ~ {PickupDelay:5,Item:{"id": "minecraft:bat_spawn_egg", "count": 1, "components": {"minecraft:item_name": {"text": "Soul Altar"}, "minecraft:item_model": "wl:altar", "minecraft:lore": [{"text": "Trade Human Souls for a fight with a boss. The more you call, the harder they get", "color": "gray", "italic": false}], "minecraft:rarity": "common", "minecraft:custom_data": {"wl": "altar"}, "minecraft:max_stack_size": 64, "minecraft:entity_data": {"id": "minecraft:marker", "Tags": ["wl.put", "wl.k_altar"]}}}}
kill @s
