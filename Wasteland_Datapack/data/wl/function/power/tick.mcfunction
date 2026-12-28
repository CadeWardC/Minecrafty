scoreboard players add #pw wl.v 1
execute if score #pw wl.v matches 20.. run scoreboard players set #pw wl.v 0
execute if score #pw wl.v matches 8 run function wl:power/look
execute unless score #machines wl.v matches 1.. run return 0
scoreboard players operation #odd wl.v = #pw wl.v
scoreboard players set #2 wl.v 2
scoreboard players operation #odd wl.v %= #2 wl.v
execute if score #odd wl.v matches 0 at @a as @e[type=minecraft:interaction,tag=wl.tap,distance=..7] at @s run function wl:power/click
execute if score #pw wl.v matches 8 run function wl:power/second
execute if score #pw wl.v matches 2 run function wl:power/hands
execute if score #pw wl.v matches 7 run function wl:power/hands
execute if score #pw wl.v matches 12 run function wl:power/hands
execute if score #pw wl.v matches 17 run function wl:power/hands
execute if score #pw wl.v matches 3 run function wl:oil/rock
execute if score #pw wl.v matches 13 run function wl:oil/rock
