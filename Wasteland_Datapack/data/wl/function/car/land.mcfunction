execute if entity @s[tag=wl.u_nitro] run function wl:car/nitro
execute if block ~ ~.3 ~ minecraft:water if score #max wl.v matches 151.. run scoreboard players set #max wl.v 150
execute if block ~ ~-.2 ~ minecraft:water if score #max wl.v matches 151.. run scoreboard players set #max wl.v 150
execute if entity @s[tag=wl.went] run function wl:car/bump
execute if entity @s[tag=wl.drill] run function wl:car/drill
execute if score @s wl.spd matches 1.. run function wl:car/nose
# slows down for a sharp turn
execute if score #gas wl.v matches 1 if score #turn wl.v matches 0 if score @s wl.spd matches 451.. run function wl:car/corner
execute if score #gas wl.v matches 1 run function wl:car/gas
execute if score #gas wl.v matches -1 run function wl:car/reverse
execute if score #gas wl.v matches 0 run function wl:car/roll
execute if score @s wl.spd > #max wl.v run scoreboard players remove @s wl.spd 20
execute if score @s wl.spd matches 0 run scoreboard players set @s wl.str 0
execute unless score @s wl.spd matches 0 run function wl:car/steer
function wl:car/push
