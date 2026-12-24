scoreboard players set @s wl.acc 0
scoreboard players set #w wl.v 0
execute if score @s wl.spd matches 1.. run scoreboard players set #w wl.v 1
execute if score #w wl.v matches 1 run scoreboard players operation @s wl.spd -= #a wl.v
execute if score #w wl.v matches 1 if score @s wl.spd matches ..-1 run scoreboard players set @s wl.spd 0
execute if score #w wl.v matches 0 run scoreboard players operation @s wl.spd += #a wl.v
execute if score #w wl.v matches 0 if score @s wl.spd matches 1.. run scoreboard players set @s wl.spd 0
