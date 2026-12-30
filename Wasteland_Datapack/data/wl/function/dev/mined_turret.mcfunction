kill @e[type=minecraft:item,distance=..2,limit=1,sort=nearest,nbt={Item:{id:"minecraft:barrel"}}]
execute positioned ~ ~.8 ~ run kill @e[type=minecraft:item_display,tag=wl.head,distance=..0.4]
function wl:power/gone
summon minecraft:item ~ ~ ~ {PickupDelay:5,Item:{"id": "minecraft:bat_spawn_egg", "count": 1, "components": {"minecraft:item_name": {"text": "Auto Turret"}, "minecraft:item_model": "wl:turret_item", "minecraft:lore": [{"text": "Shoots zombies. Needs 20 W: run a cable to it. Open it and put in Pistol Ammo", "color": "gray", "italic": false}], "minecraft:rarity": "common", "minecraft:custom_data": {"wl": "turret"}, "minecraft:max_stack_size": 16, "minecraft:entity_data": {"id": "minecraft:marker", "Tags": ["wl.put", "wl.k_turret"]}}}}
kill @s
