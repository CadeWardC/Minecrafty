scoreboard players set #to wl.v 0
execute if score #turn wl.v matches 0 if score #driver wl.v matches 1 run function wl:car/look
function wl:car/wheel
