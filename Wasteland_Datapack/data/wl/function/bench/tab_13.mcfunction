function wl:bench/count_13
data modify storage wl:ui d.c97 set value "dark_gray"
execute if score #bucket wl.v matches 1.. run data modify storage wl:ui d.c97 set value "white"
data modify storage wl:ui d.c98 set value "dark_gray"
execute if score #minecart wl.v matches 1.. run data modify storage wl:ui d.c98 set value "white"
data modify storage wl:ui d.c99 set value "dark_gray"
execute if score #iron_door wl.v matches 1.. run data modify storage wl:ui d.c99 set value "white"
data modify storage wl:ui d.c100 set value "dark_gray"
execute if score #rail wl.v matches 4.. run data modify storage wl:ui d.c100 set value "white"
function wl:bench/show_13 with storage wl:ui d
