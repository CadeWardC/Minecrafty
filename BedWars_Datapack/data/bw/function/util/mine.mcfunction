# Tags the markers that belong to @s's team with bw.my, and copies the team info to storage
tag @e[type=marker,tag=bw.my] remove bw.my
scoreboard players operation #mt bw.v = @s bw.team
execute as @e[type=marker,tag=bw.home] if score @s bw.team = #mt bw.v run tag @s add bw.my
data modify storage bw:tmp tm set from entity @e[type=marker,tag=bw.my,tag=bw.base,limit=1] data
