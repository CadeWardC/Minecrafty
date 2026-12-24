# run by dev/mined and dev/gone. Its cables and whole cans of fuel drop
execute positioned ~ ~-.51 ~ run kill @e[type=minecraft:interaction,tag=wl.tap,distance=..0.3]
execute unless entity @s[tag=wl.m] run return 0
execute as @e[type=minecraft:marker,tag=wl.end,distance=..0.4] run function wl:power/lose
execute if score @s wl.tank matches 600.. run function wl:power/cans
scoreboard players set #dirty wl.v 1
