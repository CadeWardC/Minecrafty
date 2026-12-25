execute if score #calm wl.v matches 1 run tag @s remove wl.horde
execute if score #calm wl.v matches 1 run return run tag @s remove wl.fresh
function wl:horde/hunt
scoreboard players set @s wl.chase 180
