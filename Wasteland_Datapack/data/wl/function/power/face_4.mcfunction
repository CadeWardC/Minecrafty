scoreboard players set #rot wl.v 0
execute store result score #rot wl.v run data get entity @p[distance=..12] Rotation[0]
scoreboard players add #rot wl.v 405
scoreboard players set #90 wl.v 90
scoreboard players set #4 wl.v 4
scoreboard players operation #rot wl.v /= #90 wl.v
scoreboard players operation #rot wl.v %= #4 wl.v
execute if score #rot wl.v matches 0 run rotate @s 0 0
execute if score #rot wl.v matches 1 run rotate @s 90 0
execute if score #rot wl.v matches 2 run rotate @s 180 0
execute if score #rot wl.v matches 3 run rotate @s 270 0
