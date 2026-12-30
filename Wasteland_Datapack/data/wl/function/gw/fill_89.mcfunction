scoreboard players set @s wl.want 89
execute positioned ^-1.5 ^0.5 ^0.05 as @e[type=minecraft:item_display,tag=wl.gs_barrel,distance=..0.3,limit=1] at @s run function wl:gw/add_89_barrel
execute positioned ^-0.5 ^0.5 ^0.05 as @e[type=minecraft:item_display,tag=wl.gs_bolt,distance=..0.3,limit=1] at @s run function wl:gw/add_89_bolt
execute positioned ^0.5 ^0.5 ^0.05 as @e[type=minecraft:item_display,tag=wl.gs_receiver,distance=..0.3,limit=1] at @s run function wl:gw/add_89_receiver
execute positioned ^-0.5 ^-0.5 ^0.05 as @e[type=minecraft:item_display,tag=wl.gs_magazine,distance=..0.3,limit=1] at @s run function wl:gw/add_89_magazine
execute positioned ^0.5 ^-0.5 ^0.05 as @e[type=minecraft:item_display,tag=wl.gs_trigger,distance=..0.3,limit=1] at @s run function wl:gw/add_89_trigger
execute positioned ^1.5 ^0.5 ^0.05 as @e[type=minecraft:item_display,tag=wl.gs_stock,distance=..0.3,limit=1] at @s run function wl:gw/add_89_stock
execute positioned ^-1.5 ^-0.5 ^0.05 as @e[type=minecraft:item_display,tag=wl.gs_extra,distance=..0.3,limit=1] at @s run function wl:gw/spill
