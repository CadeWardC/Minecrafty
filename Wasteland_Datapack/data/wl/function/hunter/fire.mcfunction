scoreboard players remove #h_shots wl.v 1
scoreboard players set #h_wait wl.v 4
execute if score #h_shots wl.v matches 0 run scoreboard players set #h_wait wl.v 60
playsound wl:rifle hostile @a ~ ~ ~ 4 .8
particle minecraft:smoke ^ ^ ^1 .03 .03 .03 .01 3
particle minecraft:crit ^ ^ ^2 0 0 0 0 1
particle minecraft:crit ^ ^ ^4 0 0 0 0 1
particle minecraft:crit ^ ^ ^6 0 0 0 0 1
particle minecraft:crit ^ ^ ^8 0 0 0 0 1
# whoever got behind something in the meantime is safe
scoreboard players set #sight wl.v 0
scoreboard players set #left wl.v 88
tag @e[type=minecraft:player,tag=wl.hprey,limit=1] add wl.prey
function wl:mob/sight
tag @a remove wl.prey
execute store result score #r wl.v run random value 1..100
execute if score #sight wl.v matches 1 if score #r wl.v matches ..45 run return run damage @e[type=minecraft:player,tag=wl.hprey,limit=1] 3 wl:raid by @e[type=minecraft:ravager,tag=wl.hunter,distance=..16,limit=1]
execute at @e[type=minecraft:player,tag=wl.hprey,limit=1] run particle minecraft:dust_plume ~ ~.1 ~ 1 0 1 0 4
execute at @e[type=minecraft:player,tag=wl.hprey,limit=1] run playsound minecraft:block.stone.hit hostile @a ~ ~ ~ .8 1.6
