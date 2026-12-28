summon minecraft:item ~ ~ ~ {PickupDelay:5,Item:{"id": "minecraft:music_disc_5", "count": 1, "components": {"minecraft:item_name": {"text": "Fuel Rod"}, "minecraft:item_model": "wl:uranium_rod", "minecraft:lore": [{"text": "Runs a Reactor for an hour. Safe to carry", "color": "gray", "italic": false}], "minecraft:custom_data": {"wl": "uranium_rod"}, "minecraft:max_stack_size": 16, "minecraft:rarity": "common", "!minecraft:jukebox_playable": {}}}}
scoreboard players remove @s wl.tank 3600
execute if score @s wl.tank matches 3600.. run function wl:reactor/rods
