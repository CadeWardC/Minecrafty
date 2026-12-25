scoreboard players set #n wl.v 10
execute store result storage wl:ui f.n int 1 run scoreboard players operation #n wl.v -= #m wl.v
function wl:ui/air_bench/pull_titanium with storage wl:ui f
