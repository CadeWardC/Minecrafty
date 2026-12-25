function wl:bench/count_8
data modify storage wl:ui d.c60 set value "dark_gray"
execute if score #steel wl.v matches 10.. if score #scrap wl.v matches 6.. run data modify storage wl:ui d.c60 set value "white"
data modify storage wl:ui d.c61 set value "dark_gray"
execute if score #steel wl.v matches 16.. if score #rubber wl.v matches 2.. run data modify storage wl:ui d.c61 set value "white"
data modify storage wl:ui d.c62 set value "dark_gray"
execute if score #steel wl.v matches 4.. if score #acid wl.v matches 2.. if score #gunpowder wl.v matches 6.. if score #copper_wire wl.v matches 2.. run data modify storage wl:ui d.c62 set value "white"
data modify storage wl:ui d.c63 set value "dark_gray"
execute if score #steel wl.v matches 8.. if score #barrel wl.v matches 2.. if score #receiver wl.v matches 1.. if score #trigger wl.v matches 1.. if score #circuit wl.v matches 1.. run data modify storage wl:ui d.c63 set value "white"
function wl:bench/show_8 with storage wl:ui d
