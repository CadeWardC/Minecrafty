scoreboard players set #wait wl.v 0
execute store result storage wl:car y.yaw float .1 run scoreboard players get @s wl.yaw
function wl:car/ahead_look with storage wl:car y
execute if score #wait wl.v matches 0 run function wl:car/bump
