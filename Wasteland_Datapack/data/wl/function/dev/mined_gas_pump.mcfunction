kill @e[type=minecraft:item,distance=..2,limit=1,sort=nearest,nbt={Item:{id:"minecraft:red_concrete"}}]
function wl:power/gone
summon minecraft:item ~ ~ ~ {PickupDelay:5,Item:{"id": "minecraft:music_disc_otherside", "count": 3, "components": {"minecraft:item_name": {"text": "Steel Ingot"}, "minecraft:item_model": "wl:steel", "minecraft:lore": [{"text": "Guns, cars and walls start here", "color": "gray", "italic": false}], "minecraft:custom_data": {"wl": "steel"}, "minecraft:max_stack_size": 64, "minecraft:rarity": "common", "!minecraft:jukebox_playable": {}}}}
kill @s
