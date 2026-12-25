execute if score #n wl.v matches ..0 run return 0
scoreboard players remove #n wl.v 1
execute if block ~ ~ ~ #minecraft:air run function wl:spawn/bird
execute as @n[type=minecraft:phantom,tag=wl.bird,distance=..1] run function wl:beast/over
execute positioned ~2 ~1 ~1 run function wl:beast/birds_fill
