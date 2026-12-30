execute store result score #f wl.v run data get entity @s Pos[0] 1000
scoreboard players operation #f wl.v %= #1000 wl.v
scoreboard players remove #f wl.v 500
execute store result storage wl:belt m[0] double -0.0003 run scoreboard players get #f wl.v
