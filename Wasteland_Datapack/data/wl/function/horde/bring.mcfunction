execute unless entity @e[type=minecraft:item_display,tag=wl.m,tag=wl.d_alarm,tag=wl.on,distance=..48] run return run function wl:horde/start
scoreboard players set @s wl.near 30
execute as @e[type=minecraft:item_display,tag=wl.m,tag=wl.d_alarm,tag=wl.on,distance=..48] at @s run function wl:power/ring
tellraw @a[distance=..80] {"text": "The alarm! A horde will be here in 30 seconds.", "color": "red"}
