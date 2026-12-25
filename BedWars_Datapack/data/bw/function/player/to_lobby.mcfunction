tag @s add bw.in
scoreboard players set @s bw.state 0
scoreboard players set @s bw.team 0
scoreboard players set @s bw.deaths 0
team leave @s
gamemode adventure @s
effect clear @s
effect give @s instant_health 1 5 true
title @s times 5 40 10
execute in bw:arena run spawnpoint @s 0 101 -496
execute in bw:arena run tp @s 0.5 101 -495.5 180 0
