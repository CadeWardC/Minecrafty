scoreboard players remove @s wl.age 1
execute if score @s wl.age matches 1.. run return 0
execute if block ~ ~ ~ minecraft:light run setblock ~ ~ ~ minecraft:air
kill @s
