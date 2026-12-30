kill @e[type=minecraft:item_display,tag=wl.gs_result,tag=!wl.gw2,distance=..2.5]
execute as @e[type=minecraft:item_display,tag=wl.gws,tag=!wl.gw2,distance=..2.5] at @s run function wl:gw/spill
kill @e[type=minecraft:item_display,tag=wl.gws,tag=!wl.gw2,distance=..2.5]
kill @e[type=minecraft:interaction,tag=wl.gwi,tag=!wl.gw2,distance=..2.7]
kill @e[type=minecraft:text_display,tag=wl.gwt,tag=!wl.gw2,distance=..2.7]
execute positioned ^ ^ ^.5 run summon minecraft:item ~ ~ ~ {PickupDelay:5,Item:{"id": "minecraft:bat_spawn_egg", "count": 1, "components": {"minecraft:item_name": {"text": "Gunsmithing Wall"}, "minecraft:item_model": "wl:gun_wall", "minecraft:lore": [{"text": "Right-click a wall 4 blocks wide and 2 high. Every part of a gun has a frame there", "color": "gray", "italic": false}], "minecraft:rarity": "common", "minecraft:custom_data": {"wl": "gun_wall"}, "minecraft:max_stack_size": 16, "minecraft:entity_data": {"id": "minecraft:marker", "Tags": ["wl.gwput"]}}}}
kill @s
