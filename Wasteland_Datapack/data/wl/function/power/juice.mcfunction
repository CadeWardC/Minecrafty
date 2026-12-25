function wl:car/stats
execute if score @s wl.fuel >= #tank wl.v run return 0
scoreboard players set #lifted wl.v 1
scoreboard players set #k wl.v 180
scoreboard players operation #t wl.v = #tank wl.v
scoreboard players operation #t wl.v /= #k wl.v
scoreboard players add #t wl.v 1
scoreboard players operation @s wl.fuel += #t wl.v
execute if score @s wl.fuel > #tank wl.v run scoreboard players operation @s wl.fuel = #tank wl.v
particle minecraft:electric_spark ~ ~1 ~ .5 .4 .5 .05 4
execute if score #beat wl.v matches 0 run playsound minecraft:block.beacon.ambient block @a ~ ~ ~ .5 1.8
