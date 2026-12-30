scoreboard players add #beat wl.v 1
execute as @e[type=minecraft:item_display,tag=wl.belt] at @s run function wl:belt/run
execute as @a[tag=wl.inlift] unless score @s wl.bt = #beat wl.v run function wl:belt/out
