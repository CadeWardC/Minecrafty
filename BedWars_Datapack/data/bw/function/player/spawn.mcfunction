function bw:util/mine
title @s clear
execute if score @e[type=marker,tag=bw.my,tag=bw.base,limit=1] bw.dead matches 1 run return run function bw:player/spectate
scoreboard players set @s bw.state 1
scoreboard players set @s bw.lht 0
scoreboard players set @s bw.deaths 0
scoreboard players set @s bw.utnt 0
scoreboard players set @s bw.ufb 0
scoreboard players set @s bw.ugo 0
scoreboard players set @s bw.uto 0
scoreboard players set @s bw.umi 0
function bw:util/join
tp @s @e[type=marker,tag=bw.my,tag=bw.spawn,limit=1]
gamemode adventure @s
clear @s
effect clear @s
effect give @s instant_health 1 5 true
effect give @s resistance 3 4 true
function bw:gear/armor
function bw:gear/sync
title @s times 5 20 10
