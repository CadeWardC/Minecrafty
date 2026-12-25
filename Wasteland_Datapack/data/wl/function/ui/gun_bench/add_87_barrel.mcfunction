scoreboard players set #n wl.v 2
execute store result storage wl:ui f.n int 1 run scoreboard players operation #n wl.v -= #m wl.v
function wl:ui/gun_bench/pull_rifled_barrel with storage wl:ui f
