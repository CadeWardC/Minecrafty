scoreboard players remove @s wl.many 8
execute if score @s wl.many matches ..7 run scoreboard players set @s wl.many 0
summon minecraft:item ~ ~.9 ~ {PickupDelay:5,Motion:[0d,0.1d,0d],Item:{"id": "minecraft:music_disc_5", "count": 1, "components": {"minecraft:item_name": {"text": "Fuel Can"}, "minecraft:item_model": "wl:fuel_can", "minecraft:lore": [{"text": "Fuel for vehicles", "color": "gray", "italic": false}], "minecraft:custom_data": {"wl": "fuel_can"}, "minecraft:max_stack_size": 16, "minecraft:rarity": "common", "!minecraft:jukebox_playable": {}}}}
