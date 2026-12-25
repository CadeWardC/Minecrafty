execute if score @s wl.tank matches ..4799 run scoreboard players add @s wl.busy 1
execute if score @s wl.busy matches 180.. run scoreboard players add @s wl.tank 600
execute if score @s wl.busy matches 180.. run scoreboard players set @s wl.busy 0
execute if score @s wl.tank matches 4800.. run scoreboard players set @s wl.tank 4800
execute unless score @s wl.tank matches 1.. run return 0
scoreboard players set #lifted wl.v 0
scoreboard players set #pumped wl.v 0
scoreboard players operation #gas wl.v = @s wl.tank
execute as @e[type=minecraft:pig,tag=wl.car,tag=!wl.ev,tag=!wl.broken,distance=..4,scores={wl.spd=0},sort=nearest] at @s if score #lifted wl.v matches 0 run function wl:power/top_up
scoreboard players operation @s wl.tank -= #pumped wl.v
