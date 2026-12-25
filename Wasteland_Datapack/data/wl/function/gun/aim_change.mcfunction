execute if score #aiming wl.v matches 0 run return run function wl:gun/aim_off
scoreboard players set @s wl.aim 1
scoreboard players set @s wl.steady 0
function wl:gun/save_slot
function wl:gun/read
function wl:gun/zoom with storage wl:gun s
execute if score #overlay wl.v matches 1 run function wl:gun/overlay
