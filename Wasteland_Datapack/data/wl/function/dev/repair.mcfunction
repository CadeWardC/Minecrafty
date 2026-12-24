advancement revoke @s only wl:repair
scoreboard players set #left wl.v 50
scoreboard players set #fixed wl.v 0
execute at @s anchored eyes positioned ^ ^ ^ run function wl:dev/repair_ray
execute if score #fixed wl.v matches 1 run function wl:skill/repair
execute if score #fixed wl.v matches 1 run return run title @s actionbar {"text": "Repaired", "color": "green"}
give @s minecraft:music_disc_5[minecraft:consumable={"consume_seconds": 1, "animation": "none", "sound": "minecraft:block.anvil.hit", "has_consume_particles": false},minecraft:item_name={"text": "Repair Kit"},minecraft:item_model="wl:repair_kit",minecraft:lore=[{"text": "Repairs barricades, machines and vehicles", "color": "gray", "italic": false}],minecraft:custom_data={"wl": "repair_kit"},minecraft:max_stack_size=16,minecraft:rarity="common",!minecraft:jukebox_playable]
title @s actionbar {"text": "Aim at a damaged barricade, machine or car", "color": "yellow"}
