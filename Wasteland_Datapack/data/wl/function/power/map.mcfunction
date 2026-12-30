scoreboard players set #dirty wl.v 0
tag @e[type=minecraft:item_display,tag=wl.seen] remove wl.seen
tag @e[type=minecraft:item_display,tag=wl.d_conveyor] add wl.line
tag @e[type=minecraft:item_display,tag=wl.d_elevator] add wl.line
tag @e[type=minecraft:item_display,tag=wl.d_sorter] add wl.line
tag @e[type=minecraft:item_display,tag=wl.d_sorter_pro] add wl.line
tag @e[type=minecraft:item_display,tag=wl.d_unloader] add wl.line
execute as @e[type=minecraft:item_display,tag=wl.m] at @s run function wl:power/start
