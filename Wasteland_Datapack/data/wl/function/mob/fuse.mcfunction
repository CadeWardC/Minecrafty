scoreboard players remove @s wl.age 1
particle minecraft:smoke ~ ~1.4 ~ .3 .3 .3 .02 4
execute if score @s wl.age matches 1.. run return 0
tag @s add wl.boomed
execute store result score #grief wl.v run gamerule mob_griefing
execute if score #grief wl.v matches 1 run function wl:mob/wreck
function wl:mob/blast
kill @s
