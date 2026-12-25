function wl:bench/count_14
data modify storage wl:ui d.c80 set value "dark_gray"
execute if score #copper wl.v matches 1.. run data modify storage wl:ui d.c80 set value "white"
data modify storage wl:ui d.c81 set value "dark_gray"
execute if score #silicon wl.v matches 1.. if score #copper_wire wl.v matches 3.. if score #redstone wl.v matches 1.. run data modify storage wl:ui d.c81 set value "white"
data modify storage wl:ui d.c82 set value "dark_gray"
execute if score #steel wl.v matches 2.. if score #copper_wire wl.v matches 6.. if score #redstone wl.v matches 2.. run data modify storage wl:ui d.c82 set value "white"
data modify storage wl:ui d.c83 set value "dark_gray"
execute if score #steel wl.v matches 3.. if score #copper_wire wl.v matches 8.. if score #rubber wl.v matches 1.. run data modify storage wl:ui d.c83 set value "white"
function wl:bench/show_14 with storage wl:ui d
