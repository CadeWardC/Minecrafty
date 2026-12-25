function wl:bench/count_2
data modify storage wl:ui d.c11 set value "dark_gray"
execute if score #steel wl.v matches 3.. if score #plastic wl.v matches 2.. run data modify storage wl:ui d.c11 set value "white"
data modify storage wl:ui d.c12 set value "dark_gray"
execute if score #magazine wl.v matches 1.. if score #steel wl.v matches 1.. if score #plastic wl.v matches 2.. run data modify storage wl:ui d.c12 set value "white"
data modify storage wl:ui d.c13 set value "dark_gray"
execute if score #lens wl.v matches 1.. if score #glass wl.v matches 1.. if score #copper_wire wl.v matches 2.. if score #plastic wl.v matches 1.. run data modify storage wl:ui d.c13 set value "white"
data modify storage wl:ui d.c14 set value "dark_gray"
execute if score #lens wl.v matches 2.. if score #circuit wl.v matches 1.. if score #copper_wire wl.v matches 2.. if score #plastic wl.v matches 1.. run data modify storage wl:ui d.c14 set value "white"
data modify storage wl:ui d.c15 set value "dark_gray"
execute if score #barrel wl.v matches 2.. if score #trigger wl.v matches 1.. if score #steel wl.v matches 6.. if score #plastic wl.v matches 3.. run data modify storage wl:ui d.c15 set value "white"
function wl:bench/show_2 with storage wl:ui d
