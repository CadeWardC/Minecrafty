scoreboard players set #dirty wl.v 0
tag @e[type=minecraft:item_display,tag=wl.seen] remove wl.seen
execute as @e[type=minecraft:item_display,tag=wl.m] at @s run function wl:power/start
