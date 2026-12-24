summon minecraft:item ~ ~ ~ {PickupDelay:5,Item:{"id": "minecraft:music_disc_5", "count": 1, "components": {"minecraft:item_name": {"text": "Fuel Can"}, "minecraft:item_model": "wl:fuel_can", "minecraft:lore": [{"text": "Fuel for vehicles", "color": "gray", "italic": false}], "minecraft:custom_data": {"wl": "fuel_can"}, "minecraft:max_stack_size": 16, "minecraft:rarity": "common", "!minecraft:jukebox_playable": {}}}}
scoreboard players remove @s wl.tank 600
execute if score @s wl.tank matches 600.. run function wl:power/cans
