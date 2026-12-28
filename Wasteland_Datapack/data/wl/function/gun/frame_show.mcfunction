scoreboard players set #n wl.v 10
scoreboard players operation #n wl.v += @s wl.rf
execute store result storage wl:gun u.n int 1 run scoreboard players get #n wl.v
function wl:gun/show_up with storage wl:gun u
