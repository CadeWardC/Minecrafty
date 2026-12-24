execute if score #h_shots wl.v matches 1.. facing entity @e[type=minecraft:player,tag=wl.hprey,limit=1] eyes run return run function wl:hunter/fire
scoreboard players set #sight wl.v 0
scoreboard players set #left wl.v 88
tag @e[type=minecraft:player,tag=wl.hprey,limit=1] add wl.prey
execute facing entity @e[type=minecraft:player,tag=wl.hprey,limit=1] eyes run function wl:mob/sight
tag @a remove wl.prey
scoreboard players set #h_wait wl.v 10
execute if score #sight wl.v matches 0 run return 0
scoreboard players set #h_seen wl.v 60
scoreboard players set #h_shots wl.v 6
scoreboard players set #h_wait wl.v 1
