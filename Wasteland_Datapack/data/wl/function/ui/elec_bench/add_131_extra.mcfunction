scoreboard players set #n wl.v 8
execute store result storage wl:ui f.n int 1 run scoreboard players operation #n wl.v -= #m wl.v
function wl:ui/elec_bench/pull_gunpowder with storage wl:ui f
