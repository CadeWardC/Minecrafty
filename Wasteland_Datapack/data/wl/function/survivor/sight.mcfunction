execute unless block ~ ~ ~ #wl:bullet_pass run return 0
execute if entity @e[tag=wl.aimed,distance=..2] run return run scoreboard players set #sight wl.v 1
scoreboard players remove #left wl.v 1
execute if score #left wl.v matches 1.. positioned ^ ^ ^.5 run function wl:survivor/sight
