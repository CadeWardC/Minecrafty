execute as @a[scores={wl.left=1..}] run function wl:gad/rejoin
execute as @a[tag=wl.remote] at @s run function wl:gad/player
execute as @e[type=minecraft:item_display,tag=wl.zseat] at @s run function wl:zip/fly
scoreboard players add #gd wl.v 1
execute if score #gd wl.v matches 100.. as @e[tag=wl.gadget] run function wl:gad/stray
execute if score #gd wl.v matches 100.. run scoreboard players set #gd wl.v 0
