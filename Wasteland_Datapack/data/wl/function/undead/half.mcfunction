execute store result score #grief wl.v run gamerule mob_griefing
execute as @e[type=#wl:diggers,tag=wl.z] at @s run function wl:mob/think
execute as @e[type=minecraft:marker,tag=wl.pool] at @s run function wl:mob/pool
execute as @e[type=minecraft:marker,tag=wl.fire] at @s run function wl:bomb/burn
execute as @e[type=minecraft:item_display,tag=wl.crack] at @s run function wl:mob/crack_age
