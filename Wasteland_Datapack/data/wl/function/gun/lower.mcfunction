scoreboard players remove @s wl.up 1
execute if score @s wl.up matches 0 run return run function wl:gun/down
execute store result storage wl:gun u.n int 1 run scoreboard players get @s wl.up
function wl:gun/show_up with storage wl:gun u
