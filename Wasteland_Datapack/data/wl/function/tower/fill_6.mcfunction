scoreboard players remove #n wl.v 1
execute unless entity @e[type=minecraft:marker,tag=wl.now,tag=!wl.taken,distance=..70] run tag @e[type=minecraft:marker,tag=wl.now] remove wl.taken
execute as @e[type=minecraft:marker,tag=wl.now,tag=!wl.taken,distance=..70,sort=random,limit=1] at @s run function wl:tower/one_6
execute if score #n wl.v matches 1.. run function wl:tower/fill_6
execute if score #n wl.v matches ..0 run tag @e[type=minecraft:marker,tag=wl.taken] remove wl.taken
