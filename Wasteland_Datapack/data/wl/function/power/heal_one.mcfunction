execute store result score #h wl.v run attribute @s minecraft:max_health get 10
execute store result score #n wl.v run data get entity @s Health 10
execute if score #n wl.v >= #h wl.v run return 0
effect give @s minecraft:regeneration 3 1 true
execute at @s run particle minecraft:heart ~ ~2.1 ~ .2 .1 .2 0 1
