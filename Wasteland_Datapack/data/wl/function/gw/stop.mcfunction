tag @s remove wl.gwbusy
function wl:gw/clear
execute positioned ^-1.5 ^0.5 ^0.05 as @e[type=minecraft:item_display,tag=wl.gs_barrel,distance=..0.3,limit=1] run data modify entity @s view_range set value 1f
execute positioned ^-0.5 ^0.5 ^0.05 as @e[type=minecraft:item_display,tag=wl.gs_bolt,distance=..0.3,limit=1] run data modify entity @s view_range set value 1f
execute positioned ^0.5 ^0.5 ^0.05 as @e[type=minecraft:item_display,tag=wl.gs_receiver,distance=..0.3,limit=1] run data modify entity @s view_range set value 1f
execute positioned ^-0.5 ^-0.5 ^0.05 as @e[type=minecraft:item_display,tag=wl.gs_magazine,distance=..0.3,limit=1] run data modify entity @s view_range set value 1f
execute positioned ^0.5 ^-0.5 ^0.05 as @e[type=minecraft:item_display,tag=wl.gs_trigger,distance=..0.3,limit=1] run data modify entity @s view_range set value 1f
execute positioned ^1.5 ^0.5 ^0.05 as @e[type=minecraft:item_display,tag=wl.gs_stock,distance=..0.3,limit=1] run data modify entity @s view_range set value 1f
execute positioned ^-1.5 ^-0.5 ^0.05 as @e[type=minecraft:item_display,tag=wl.gs_extra,distance=..0.3,limit=1] run data modify entity @s view_range set value 1f
execute positioned ^1.5 ^-0.5 ^0.05 as @e[type=minecraft:item_display,tag=wl.gs_result,distance=..0.3,limit=1] run data modify entity @s view_range set value 1f
scoreboard players set @s wl.made -99
function wl:gw/look
