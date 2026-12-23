scoreboard players set @s wl.aim 0
attribute @s minecraft:movement_speed modifier remove wl:aim
execute unless score @s wl.over matches 1 run return 0
scoreboard players set @s wl.over 0
title @s clear
title @s reset
