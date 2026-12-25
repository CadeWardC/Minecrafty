execute as @e[type=minecraft:item_display,tag=wl.m,tag=wl.d_alarm,tag=wl.on] at @s if entity @e[type=#wl:diggers,tag=!wl.tread,distance=..24,scores={wl.chase=1..}] run function wl:power/ring
