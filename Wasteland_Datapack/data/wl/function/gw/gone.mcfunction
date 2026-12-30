execute positioned ^-1.5 ^0.5 ^0.05 as @e[type=minecraft:item_display,tag=wl.gs_barrel,distance=..0.3,limit=1] at @s run function wl:gw/spill
execute positioned ^-0.5 ^0.5 ^0.05 as @e[type=minecraft:item_display,tag=wl.gs_bolt,distance=..0.3,limit=1] at @s run function wl:gw/spill
execute positioned ^0.5 ^0.5 ^0.05 as @e[type=minecraft:item_display,tag=wl.gs_receiver,distance=..0.3,limit=1] at @s run function wl:gw/spill
execute positioned ^-0.5 ^-0.5 ^0.05 as @e[type=minecraft:item_display,tag=wl.gs_magazine,distance=..0.3,limit=1] at @s run function wl:gw/spill
execute positioned ^0.5 ^-0.5 ^0.05 as @e[type=minecraft:item_display,tag=wl.gs_trigger,distance=..0.3,limit=1] at @s run function wl:gw/spill
execute positioned ^1.5 ^0.5 ^0.05 as @e[type=minecraft:item_display,tag=wl.gs_stock,distance=..0.3,limit=1] at @s run function wl:gw/spill
execute positioned ^-1.5 ^-0.5 ^0.05 as @e[type=minecraft:item_display,tag=wl.gs_extra,distance=..0.3,limit=1] at @s run function wl:gw/spill
execute at @a[tag=wl.who,limit=1] run summon minecraft:item ~ ~ ~ {PickupDelay:0,Item:{"id": "minecraft:bat_spawn_egg", "count": 1, "components": {"minecraft:item_name": {"text": "Gunsmithing Wall"}, "minecraft:item_model": "wl:gun_wall", "minecraft:lore": [{"text": "Right-click a wall 4 blocks wide and 2 high. Every part of a gun has a frame there", "color": "gray", "italic": false}], "minecraft:rarity": "common", "minecraft:custom_data": {"wl": "gun_wall"}, "minecraft:max_stack_size": 16, "minecraft:entity_data": {"id": "minecraft:marker", "Tags": ["wl.gwput"]}}}}
execute unless entity @a[tag=wl.who,limit=1] positioned ^ ^ ^.5 run summon minecraft:item ~ ~ ~ {PickupDelay:5,Item:{"id": "minecraft:bat_spawn_egg", "count": 1, "components": {"minecraft:item_name": {"text": "Gunsmithing Wall"}, "minecraft:item_model": "wl:gun_wall", "minecraft:lore": [{"text": "Right-click a wall 4 blocks wide and 2 high. Every part of a gun has a frame there", "color": "gray", "italic": false}], "minecraft:rarity": "common", "minecraft:custom_data": {"wl": "gun_wall"}, "minecraft:max_stack_size": 16, "minecraft:entity_data": {"id": "minecraft:marker", "Tags": ["wl.gwput"]}}}}
execute positioned ^-1.5 ^0.04999999999999999 ^.16 run kill @e[type=minecraft:interaction,tag=wl.gwi,distance=..0.3]
execute positioned ^-0.5 ^0.04999999999999999 ^.16 run kill @e[type=minecraft:interaction,tag=wl.gwi,distance=..0.3]
execute positioned ^0.5 ^0.04999999999999999 ^.16 run kill @e[type=minecraft:interaction,tag=wl.gwi,distance=..0.3]
execute positioned ^1.5 ^0.04999999999999999 ^.16 run kill @e[type=minecraft:interaction,tag=wl.gwi,distance=..0.3]
execute positioned ^-1.5 ^-0.95 ^.16 run kill @e[type=minecraft:interaction,tag=wl.gwi,distance=..0.3]
execute positioned ^-0.5 ^-0.95 ^.16 run kill @e[type=minecraft:interaction,tag=wl.gwi,distance=..0.3]
execute positioned ^0.5 ^-0.95 ^.16 run kill @e[type=minecraft:interaction,tag=wl.gwi,distance=..0.3]
execute positioned ^1.5 ^-0.95 ^.16 run kill @e[type=minecraft:interaction,tag=wl.gwi,distance=..0.3]
execute positioned ^-1.5 ^0.5 ^0.05 run kill @e[type=minecraft:item_display,tag=wl.gs_barrel,distance=..0.3,limit=1]
execute positioned ^-0.5 ^0.5 ^0.05 run kill @e[type=minecraft:item_display,tag=wl.gs_bolt,distance=..0.3,limit=1]
execute positioned ^0.5 ^0.5 ^0.05 run kill @e[type=minecraft:item_display,tag=wl.gs_receiver,distance=..0.3,limit=1]
execute positioned ^-0.5 ^-0.5 ^0.05 run kill @e[type=minecraft:item_display,tag=wl.gs_magazine,distance=..0.3,limit=1]
execute positioned ^0.5 ^-0.5 ^0.05 run kill @e[type=minecraft:item_display,tag=wl.gs_trigger,distance=..0.3,limit=1]
execute positioned ^1.5 ^0.5 ^0.05 run kill @e[type=minecraft:item_display,tag=wl.gs_stock,distance=..0.3,limit=1]
execute positioned ^-1.5 ^-0.5 ^0.05 run kill @e[type=minecraft:item_display,tag=wl.gs_extra,distance=..0.3,limit=1]
execute positioned ^1.5 ^-0.5 ^0.05 run kill @e[type=minecraft:item_display,tag=wl.gs_result,distance=..0.3,limit=1]
execute positioned ^ ^-.08 ^.06 run kill @e[type=minecraft:text_display,tag=wl.gwt,distance=..0.3]
execute if entity @s[tag=wl.gwbusy] run function wl:gw/clear
playsound minecraft:block.anvil.break block @a ~ ~ ~ .5 1.4
kill @s
