scoreboard players add #beat wl.v 1
execute as @e[type=minecraft:item_display,tag=wl.belt] at @s run function wl:belt/run
scoreboard players operation #q wl.v = #beat wl.v
scoreboard players operation #q wl.v %= #4 wl.v
execute if score #q wl.v matches 0 run function wl:sort/tick
execute as @a[tag=wl.inlift] unless score @s wl.bt = #beat wl.v run function wl:belt/out
