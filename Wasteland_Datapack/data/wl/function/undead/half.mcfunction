execute store result score #grief wl.v run gamerule mob_griefing
execute as @e[type=#wl:diggers,tag=wl.z] unless score @s wl.turn matches 0.. run function wl:mob/turn
execute as @e[type=minecraft:marker,tag=wl.pool] at @s run function wl:mob/pool
execute as @e[type=minecraft:marker,tag=wl.fire] at @s run function wl:bomb/burn
execute as @e[type=minecraft:bat,tag=wl.lure] at @s unless entity @e[type=minecraft:item_display,tag=wl.bomb,distance=..3] run tp @s ~ -600 ~
execute as @e[type=minecraft:bat,tag=wl.lure,y=-700,dy=200] run kill @s
execute as @e[type=minecraft:item_display,tag=wl.crack] at @s run function wl:mob/crack_age
