scoreboard players set #n wl.v 4
execute store result storage wl:ui f.n int 1 run scoreboard players operation #n wl.v -= #m wl.v
function wl:ui/elec_bench/pull_copper_wire with storage wl:ui f
