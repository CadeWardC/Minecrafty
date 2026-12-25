function wl:car/stats
execute if score @s wl.fuel >= #tank wl.v run return 0
scoreboard players set #lifted wl.v 1
function wl:power/pump
