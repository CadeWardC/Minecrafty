execute if block ~ ~.3 ~ minecraft:water if score #max wl.v matches 151.. run scoreboard players set #max wl.v 150
execute if block ~ ~-.2 ~ minecraft:water if score #max wl.v matches 151.. run scoreboard players set #max wl.v 150
execute if entity @s[tag=wl.went] run function wl:car/bump
execute if score @s wl.spd matches 1.. run function wl:car/nose
execute if score #gas wl.v matches 1 run function wl:car/gas
execute if score #gas wl.v matches -1 run function wl:car/reverse
execute if score #gas wl.v matches 0 run function wl:car/roll
execute if score @s wl.spd > #max wl.v run scoreboard players remove @s wl.spd 30
execute unless score @s wl.spd matches 0 run function wl:car/steer
function wl:car/push
