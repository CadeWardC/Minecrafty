execute unless block ~ ~ ~ #wl:walk_through align xyz positioned ~.5 ~.5 ~.5 run return run execute as @e[type=minecraft:item_display,tag=wl.dev,distance=..0.4,limit=1] at @s run function wl:dev/fix
scoreboard players remove #left wl.v 1
execute if score #left wl.v matches 1.. positioned ^ ^ ^.1 run function wl:dev/repair_ray
