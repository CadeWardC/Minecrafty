function wl:bench/count_17
data modify storage wl:ui d.c128 set value "dark_gray"
execute if score #steel wl.v matches 2.. if score #wheel wl.v matches 1.. if score #motor wl.v matches 1.. if score #battery wl.v matches 1.. if score #circuit wl.v matches 1.. if score #gunpowder wl.v matches 8.. run data modify storage wl:ui d.c128 set value "white"
data modify storage wl:ui d.c129 set value "dark_gray"
execute if score #titanium wl.v matches 2.. if score #plastic wl.v matches 4.. if score #motor wl.v matches 2.. if score #battery wl.v matches 1.. if score #circuit wl.v matches 2.. if score #lens wl.v matches 1.. run data modify storage wl:ui d.c129 set value "white"
data modify storage wl:ui d.c130 set value "dark_gray"
execute if score #steel wl.v matches 2.. if score #copper_wire wl.v matches 6.. if score #rubber wl.v matches 1.. run data modify storage wl:ui d.c130 set value "white"
function wl:bench/show_17 with storage wl:ui d
