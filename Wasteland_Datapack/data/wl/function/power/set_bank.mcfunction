scoreboard players operation @s wl.store = #each wl.v
execute if score #rest wl.v matches 1.. run scoreboard players add @s wl.store 1
scoreboard players remove #rest wl.v 1
tag @s remove wl.dry
execute if score #dry wl.v matches 1 run tag @s add wl.dry
execute if score @s wl.store matches 1.. run return run function wl:power/on
function wl:power/off
