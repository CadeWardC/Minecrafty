scoreboard players add #foe wl.v 1
execute if score #foe wl.v matches 20.. run scoreboard players set #foe wl.v 0
execute as @e[type=minecraft:zombie,tag=wl.busy] at @s run function wl:boss/busy
execute as @e[type=minecraft:marker,tag=wl.bolt] at @s run function wl:boss/bolt
execute as @e[type=minecraft:item_display,tag=wl.bossbox] at @s run function wl:boss/box
execute if score #foe wl.v matches 1 as @e[type=minecraft:skeleton,tag=wl.gunpost] at @s run function wl:gunpost/think
execute if score #foe wl.v matches 11 as @e[type=minecraft:skeleton,tag=wl.gunpost] at @s run function wl:gunpost/think
execute if score #foe wl.v matches 4 run function wl:foe/second
