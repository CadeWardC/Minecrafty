function wl:bench/count_3
data modify storage wl:ui d.c20 set value "dark_gray"
execute if score #bucket wl.v matches 1.. run data modify storage wl:ui d.c20 set value "white"
data modify storage wl:ui d.c21 set value "dark_gray"
execute if score #minecart wl.v matches 1.. run data modify storage wl:ui d.c21 set value "white"
data modify storage wl:ui d.c22 set value "dark_gray"
execute if score #iron_door wl.v matches 1.. run data modify storage wl:ui d.c22 set value "white"
data modify storage wl:ui d.c23 set value "dark_gray"
execute if score #rail wl.v matches 4.. run data modify storage wl:ui d.c23 set value "white"
function wl:bench/show_3 with storage wl:ui d
