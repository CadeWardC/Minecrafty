scoreboard players set @s wl.stage 1
scoreboard players set @s wl.f0 0
scoreboard players set @s wl.f1 0
scoreboard players set @s wl.f2 0
scoreboard players set @s wl.f3 0
scoreboard players set @s wl.f4 0
scoreboard players set @s wl.f5 0
scoreboard players set @s wl.f6 0
scoreboard players set @s wl.f7 0
execute store result score #y wl.v run data get entity @s Pos[1]
execute as @e[type=minecraft:marker,tag=wl.tpost,distance=..70] run function wl:tower/level
