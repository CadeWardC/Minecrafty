execute store result score @s wl.fl run data get entity @s Pos[1]
scoreboard players operation @s wl.fl -= #y wl.v
scoreboard players add @s wl.fl 3
scoreboard players set #k wl.v 6
scoreboard players operation @s wl.fl /= #k wl.v
