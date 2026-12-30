execute as @e[type=minecraft:item_display,tag=wl.sorts,tag=wl.on] at @s run function wl:sort/run
scoreboard players operation #q wl.v = #beat wl.v
scoreboard players operation #q wl.v %= #20 wl.v
execute unless score #q wl.v matches 0 run return 0
execute as @e[type=minecraft:item_display,tag=wl.d_unloader,tag=wl.on] at @s run function wl:sort/unload
# smoke on top: something in front of it has nowhere to go
execute as @e[type=minecraft:item_display,tag=wl.full,tag=wl.on] at @s run particle minecraft:smoke ~ ~.75 ~ .1 .05 .1 .01 5
