function wl:bench/count_8
data modify storage wl:ui d.c57 set value "dark_gray"
execute if score #bucket wl.v matches 1.. run data modify storage wl:ui d.c57 set value "white"
data modify storage wl:ui d.c58 set value "dark_gray"
execute if score #minecart wl.v matches 1.. run data modify storage wl:ui d.c58 set value "white"
data modify storage wl:ui d.c59 set value "dark_gray"
execute if score #iron_door wl.v matches 1.. run data modify storage wl:ui d.c59 set value "white"
data modify storage wl:ui d.c60 set value "dark_gray"
execute if score #rail wl.v matches 4.. run data modify storage wl:ui d.c60 set value "white"
function wl:bench/show_8 with storage wl:ui d
