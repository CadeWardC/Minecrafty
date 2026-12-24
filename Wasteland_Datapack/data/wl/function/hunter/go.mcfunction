scoreboard players set #went wl.v 1
# something is in the way: up and the other way round
execute unless block ~ ~ ~ #wl:bullet_pass run return run function wl:hunter/bump
execute unless block ~ ~1.5 ~ #wl:bullet_pass run return run function wl:hunter/bump
execute store result score #y wl.v run data get entity @s Pos[1] 10
execute store result score #want wl.v run data get entity @e[type=minecraft:player,tag=wl.hprey,limit=1] Pos[1] 10
scoreboard players add #want wl.v 130
scoreboard players operation #want wl.v -= #y wl.v
execute unless block ~ ~-1 ~ #wl:bullet_pass run scoreboard players set #want wl.v 30
execute unless block ~ ~-3 ~ #wl:bullet_pass run scoreboard players set #want wl.v 30
execute unless block ~ ~-5 ~ #wl:bullet_pass run scoreboard players set #want wl.v 30
execute if score #h_up wl.v matches 1.. run scoreboard players set #want wl.v 30
scoreboard players remove #h_up wl.v 1
execute if score #want wl.v matches ..-5 run tp @s ~ ~-.25 ~ ~ 8
execute if score #want wl.v matches -4..4 run tp @s ~ ~ ~ ~ 8
execute if score #want wl.v matches 5.. run tp @s ~ ~.3 ~ ~ 8
execute at @s run tp @e[type=minecraft:ravager,tag=wl.hunter,distance=..16,limit=1] ~ ~ ~ ~ 0
