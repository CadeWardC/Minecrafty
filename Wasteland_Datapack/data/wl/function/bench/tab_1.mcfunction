function wl:bench/count_1
data modify storage wl:ui d.c8 set value "dark_gray"
execute if score #steel wl.v matches 1.. if score #lens wl.v matches 1.. if score #redstone wl.v matches 2.. run data modify storage wl:ui d.c8 set value "white"
data modify storage wl:ui d.c9 set value "dark_gray"
execute if score #steel wl.v matches 2.. if score #lens wl.v matches 2.. run data modify storage wl:ui d.c9 set value "white"
data modify storage wl:ui d.c10 set value "dark_gray"
execute if score #steel wl.v matches 3.. if score #lens wl.v matches 4.. run data modify storage wl:ui d.c10 set value "white"
function wl:bench/show_1 with storage wl:ui d
