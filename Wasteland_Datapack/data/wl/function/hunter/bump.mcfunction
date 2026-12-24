scoreboard players operation #h_side wl.v *= #-1 wl.v
scoreboard players set #h_up wl.v 25
execute at @s if block ~ ~2.6 ~ #wl:bullet_pass run tp @s ~ ~.3 ~
execute at @s run tp @e[type=minecraft:ravager,tag=wl.hunter,distance=..16,limit=1] ~ ~ ~
