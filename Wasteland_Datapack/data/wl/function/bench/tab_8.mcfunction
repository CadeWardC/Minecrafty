function wl:bench/count_8
data modify storage wl:ui d.c56 set value "dark_gray"
execute if score #steel wl.v matches 3.. if score #plastic wl.v matches 2.. run data modify storage wl:ui d.c56 set value "white"
data modify storage wl:ui d.c57 set value "dark_gray"
execute if score #magazine wl.v matches 1.. if score #steel wl.v matches 1.. if score #plastic wl.v matches 2.. run data modify storage wl:ui d.c57 set value "white"
data modify storage wl:ui d.c58 set value "dark_gray"
execute if score #lens wl.v matches 1.. if score #glass wl.v matches 1.. if score #copper_wire wl.v matches 2.. if score #plastic wl.v matches 1.. run data modify storage wl:ui d.c58 set value "white"
data modify storage wl:ui d.c59 set value "dark_gray"
execute if score #lens wl.v matches 2.. if score #circuit wl.v matches 1.. if score #copper_wire wl.v matches 2.. if score #plastic wl.v matches 1.. run data modify storage wl:ui d.c59 set value "white"
data modify storage wl:ui d.c60 set value "dark_gray"
execute if score #barrel wl.v matches 2.. if score #trigger wl.v matches 1.. if score #steel wl.v matches 6.. if score #plastic wl.v matches 3.. run data modify storage wl:ui d.c60 set value "white"
function wl:bench/show_8 with storage wl:ui d
