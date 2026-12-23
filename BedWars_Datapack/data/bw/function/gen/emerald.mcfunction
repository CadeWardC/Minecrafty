execute if score #etier bw.v matches 0 run scoreboard players set #et bw.v 70
execute if score #etier bw.v matches 0 run scoreboard players set #cap bw.v 4
execute if score #etier bw.v matches 1 run scoreboard players set #et bw.v 50
execute if score #etier bw.v matches 1 run scoreboard players set #cap bw.v 6
execute if score #etier bw.v matches 2 run scoreboard players set #et bw.v 30
execute if score #etier bw.v matches 2 run scoreboard players set #cap bw.v 8
execute as @e[type=marker,tag=bw.egen] at @s run function bw:gen/emerald_drop
