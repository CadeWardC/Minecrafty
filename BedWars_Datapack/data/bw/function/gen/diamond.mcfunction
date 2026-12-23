execute if score #dtier bw.v matches 0 run scoreboard players set #dt bw.v 30
execute if score #dtier bw.v matches 0 run scoreboard players set #cap bw.v 4
execute if score #dtier bw.v matches 1 run scoreboard players set #dt bw.v 24
execute if score #dtier bw.v matches 1 run scoreboard players set #cap bw.v 6
execute if score #dtier bw.v matches 2 run scoreboard players set #dt bw.v 12
execute if score #dtier bw.v matches 2 run scoreboard players set #cap bw.v 8
execute as @e[type=marker,tag=bw.dgen] at @s run function bw:gen/diamond_drop
