execute store result score #h wl.v run data get entity @s Health 10
execute store result score #m wl.v run attribute @s minecraft:max_health get 10
scoreboard players operation #q wl.v = #m wl.v
scoreboard players set #100 wl.v 100
scoreboard players operation #q wl.v /= #100 wl.v
scoreboard players operation #h wl.v += #q wl.v
scoreboard players operation #h wl.v < #m wl.v
execute store result entity @s Health float .1 run scoreboard players get #h wl.v
particle minecraft:heart ~ ~2.5 ~ .4 .3 .4 0 2
