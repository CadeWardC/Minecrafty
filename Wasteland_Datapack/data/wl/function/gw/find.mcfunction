execute positioned ^-0.5 ^0.5 ^ if function wl:gw/room rotated ~180 0 run return run function wl:gw/make
execute positioned ^0.5 ^0.5 ^ if function wl:gw/room rotated ~180 0 run return run function wl:gw/make
execute positioned ^-0.5 ^-0.5 ^ if function wl:gw/room rotated ~180 0 run return run function wl:gw/make
execute positioned ^0.5 ^-0.5 ^ if function wl:gw/room rotated ~180 0 run return run function wl:gw/make
execute positioned ^-1.5 ^0.5 ^ if function wl:gw/room rotated ~180 0 run return run function wl:gw/make
execute positioned ^1.5 ^0.5 ^ if function wl:gw/room rotated ~180 0 run return run function wl:gw/make
execute positioned ^-1.5 ^-0.5 ^ if function wl:gw/room rotated ~180 0 run return run function wl:gw/make
execute positioned ^1.5 ^-0.5 ^ if function wl:gw/room rotated ~180 0 run return run function wl:gw/make
summon minecraft:item ~ ~ ~ {PickupDelay:5,Item:{"id": "minecraft:bat_spawn_egg", "count": 1, "components": {"minecraft:item_name": {"text": "Gunsmithing Wall"}, "minecraft:item_model": "wl:gun_wall", "minecraft:lore": [{"text": "Right-click a wall 4 blocks wide and 2 high. Every part of a gun has a frame there", "color": "gray", "italic": false}], "minecraft:rarity": "common", "minecraft:custom_data": {"wl": "gun_wall"}, "minecraft:max_stack_size": 16, "minecraft:entity_data": {"id": "minecraft:marker", "Tags": ["wl.gwput"]}}}}
title @p[distance=..12] actionbar {"text": "Needs a wall 4 blocks wide and 2 high, with nothing in front of it", "color": "yellow"}
