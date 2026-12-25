scoreboard players set #fw wl.v 0
execute if score #gas wl.v matches 1 run scoreboard players set #fw wl.v 1
scoreboard players set #go wl.v 0
execute if score #climb wl.v matches 1 run scoreboard players set #go wl.v 1
execute if score @s wl.fwd matches 0 if score @s wl.again matches 1.. run scoreboard players set #go wl.v 1
execute if score #go wl.v matches 1 if score #fw wl.v matches 1 if score @s wl.nit matches 0 run function wl:car/nitro_go
execute if score @s wl.again matches 1.. run scoreboard players remove @s wl.again 1
execute if score #fw wl.v matches 0 if score @s wl.fwd matches 1 run scoreboard players set @s wl.again 8
scoreboard players operation @s wl.fwd = #fw wl.v
execute if score @s wl.nit matches ..-1 run scoreboard players add @s wl.nit 1
execute if score @s wl.nit matches 1.. run function wl:car/nitro_on
