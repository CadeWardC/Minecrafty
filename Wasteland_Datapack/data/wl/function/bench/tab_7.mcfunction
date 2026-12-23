function wl:bench/count_7
data modify storage wl:ui d.c46 set value "dark_gray"
execute if score #bucket wl.v matches 1.. run data modify storage wl:ui d.c46 set value "white"
data modify storage wl:ui d.c47 set value "dark_gray"
execute if score #minecart wl.v matches 1.. run data modify storage wl:ui d.c47 set value "white"
data modify storage wl:ui d.c48 set value "dark_gray"
execute if score #iron_door wl.v matches 1.. run data modify storage wl:ui d.c48 set value "white"
data modify storage wl:ui d.c49 set value "dark_gray"
execute if score #rail wl.v matches 4.. run data modify storage wl:ui d.c49 set value "white"
function wl:bench/show_7 with storage wl:ui d
