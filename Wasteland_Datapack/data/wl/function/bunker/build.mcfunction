execute unless score #bk wl.v matches 1 run return 0
execute if entity @e[type=minecraft:item_display,tag=wl.dev,distance=..24] run return run function wl:bunker/move
execute if entity @e[type=minecraft:marker,tag=wl.haven,distance=..60] run return run function wl:bunker/move
scoreboard players set #bk wl.v 2
execute positioned ~-6 ~-15 ~-6 run place template wl:locked_bunker ~ ~ ~
tellraw @a[distance=..64] {"text": "There it is: the mast of the locked bunker.", "color": "gold"}
