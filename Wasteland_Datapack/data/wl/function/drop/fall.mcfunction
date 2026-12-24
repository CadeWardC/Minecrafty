tp @s ~ ~-.22 ~
execute unless entity @e[type=minecraft:marker,tag=wl.drop,distance=..64] run return run function wl:drop/lost
execute if entity @e[type=minecraft:marker,tag=wl.drop,distance=..0.4] run function wl:drop/down
