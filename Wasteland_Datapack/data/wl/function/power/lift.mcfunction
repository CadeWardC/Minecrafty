scoreboard players set #lifted wl.v 0
scoreboard players operation #gas wl.v = @s wl.tank
scoreboard players set #pumped wl.v 0
execute as @e[type=minecraft:pig,tag=wl.car,distance=..5,scores={wl.spd=0},sort=nearest] at @s if score #lifted wl.v matches 0 run function wl:power/service
scoreboard players operation @s wl.tank -= #pumped wl.v
