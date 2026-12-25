scoreboard players add @s wl.up 1
execute store result storage wl:gun u.n int 1 run scoreboard players get @s wl.up
function wl:gun/show_up with storage wl:gun u
execute unless score @s wl.up matches 4 run return 0
function wl:gun/read
execute if score #overlay wl.v matches 1 run function wl:gun/overlay
execute if score #overlay wl.v matches 2 run function wl:gun/overlay_compact
execute if score #overlay wl.v matches 3 run function wl:gun/overlay_sniper4
