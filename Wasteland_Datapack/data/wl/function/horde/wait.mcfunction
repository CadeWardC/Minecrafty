scoreboard players remove @s wl.near 1
execute if score @s wl.near matches 15 as @e[type=minecraft:item_display,tag=wl.m,tag=wl.d_alarm,tag=wl.on,distance=..48] at @s run function wl:power/ring
execute if score @s wl.near matches 0 if entity @s[gamemode=!creative,gamemode=!spectator,tag=!wl.safe] run function wl:horde/start
