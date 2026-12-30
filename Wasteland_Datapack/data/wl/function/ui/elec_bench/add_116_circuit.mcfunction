scoreboard players set #n wl.v 1
execute store result storage wl:ui f.n int 1 run scoreboard players operation #n wl.v -= #m wl.v
function wl:ui/elec_bench/pull_control_panel with storage wl:ui f
