scoreboard players operation @s wl.face = #rot wl.v
execute rotated as @s positioned ^ ^ ^-1 if block ~ ~ ~ #wl:boxes unless entity @e[type=minecraft:interaction,tag=wl.bench,distance=..0.6] run return 0
scoreboard players set #to wl.v -1
execute if score #to wl.v matches -1 positioned ~0 ~ ~1 if block ~ ~ ~ #wl:boxes unless entity @e[type=minecraft:interaction,tag=wl.bench,distance=..0.6] run scoreboard players set #to wl.v 2
execute if score #to wl.v matches -1 positioned ~-1 ~ ~0 if block ~ ~ ~ #wl:boxes unless entity @e[type=minecraft:interaction,tag=wl.bench,distance=..0.6] run scoreboard players set #to wl.v 3
execute if score #to wl.v matches -1 positioned ~0 ~ ~-1 if block ~ ~ ~ #wl:boxes unless entity @e[type=minecraft:interaction,tag=wl.bench,distance=..0.6] run scoreboard players set #to wl.v 0
execute if score #to wl.v matches -1 positioned ~1 ~ ~0 if block ~ ~ ~ #wl:boxes unless entity @e[type=minecraft:interaction,tag=wl.bench,distance=..0.6] run scoreboard players set #to wl.v 1
execute if score #to wl.v matches 0.. run scoreboard players operation @s wl.face = #to wl.v
execute if score @s wl.face matches 0 run rotate @s 0 0
execute if score @s wl.face matches 1 run rotate @s 90 0
execute if score @s wl.face matches 2 run rotate @s 180 0
execute if score @s wl.face matches 3 run rotate @s 270 0
