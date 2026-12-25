function wl:bench/count_10
data modify storage wl:ui d.c68 set value "dark_gray"
execute if score #bucket wl.v matches 1.. run data modify storage wl:ui d.c68 set value "white"
data modify storage wl:ui d.c69 set value "dark_gray"
execute if score #minecart wl.v matches 1.. run data modify storage wl:ui d.c69 set value "white"
data modify storage wl:ui d.c70 set value "dark_gray"
execute if score #iron_door wl.v matches 1.. run data modify storage wl:ui d.c70 set value "white"
data modify storage wl:ui d.c71 set value "dark_gray"
execute if score #rail wl.v matches 4.. run data modify storage wl:ui d.c71 set value "white"
function wl:bench/show_10 with storage wl:ui d
