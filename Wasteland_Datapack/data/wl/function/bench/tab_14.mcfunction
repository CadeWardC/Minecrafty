function wl:bench/count_14
data modify storage wl:ui d.c97 set value "dark_gray"
execute if score #copper wl.v matches 1.. run data modify storage wl:ui d.c97 set value "white"
data modify storage wl:ui d.c98 set value "dark_gray"
execute if score #silicon wl.v matches 1.. if score #copper_wire wl.v matches 3.. if score #redstone wl.v matches 1.. run data modify storage wl:ui d.c98 set value "white"
data modify storage wl:ui d.c99 set value "dark_gray"
execute if score #steel wl.v matches 2.. if score #copper_wire wl.v matches 6.. if score #redstone wl.v matches 2.. run data modify storage wl:ui d.c99 set value "white"
data modify storage wl:ui d.c100 set value "dark_gray"
execute if score #steel wl.v matches 3.. if score #copper_wire wl.v matches 8.. if score #rubber wl.v matches 1.. run data modify storage wl:ui d.c100 set value "white"
data modify storage wl:ui d.c101 set value "dark_gray"
execute if score #uranium wl.v matches 4.. if score #titanium wl.v matches 1.. if score #steel wl.v matches 2.. run data modify storage wl:ui d.c101 set value "white"
function wl:bench/show_14 with storage wl:ui d
