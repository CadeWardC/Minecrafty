function wl:bench/count_7
data modify storage wl:ui d.c52 set value "dark_gray"
execute if score #steel wl.v matches 1.. if score #lens wl.v matches 1.. if score #redstone wl.v matches 2.. run data modify storage wl:ui d.c52 set value "white"
data modify storage wl:ui d.c53 set value "dark_gray"
execute if score #steel wl.v matches 2.. if score #lens wl.v matches 2.. run data modify storage wl:ui d.c53 set value "white"
data modify storage wl:ui d.c54 set value "dark_gray"
execute if score #steel wl.v matches 3.. if score #lens wl.v matches 4.. run data modify storage wl:ui d.c54 set value "white"
data modify storage wl:ui d.c55 set value "dark_gray"
execute if score #glass wl.v matches 2.. if score #copper wl.v matches 1.. run data modify storage wl:ui d.c55 set value "white"
function wl:bench/show_7 with storage wl:ui d
