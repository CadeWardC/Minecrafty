function wl:bench/count_13
data modify storage wl:ui d.c91 set value "dark_gray"
execute if score #steel wl.v matches 6.. if score #leather wl.v matches 2.. if score #stick wl.v matches 4.. run data modify storage wl:ui d.c91 set value "white"
data modify storage wl:ui d.c92 set value "dark_gray"
execute if score #steel wl.v matches 5.. if score #scrap wl.v matches 2.. run data modify storage wl:ui d.c92 set value "white"
data modify storage wl:ui d.c93 set value "dark_gray"
execute if score #steel wl.v matches 12.. if score #copper wl.v matches 4.. run data modify storage wl:ui d.c93 set value "white"
data modify storage wl:ui d.c94 set value "dark_gray"
execute if score #engine wl.v matches 1.. if score #steel wl.v matches 8.. if score #copper wl.v matches 4.. run data modify storage wl:ui d.c94 set value "white"
data modify storage wl:ui d.c95 set value "dark_gray"
execute if score #wheel wl.v matches 2.. if score #steel wl.v matches 3.. run data modify storage wl:ui d.c95 set value "white"
data modify storage wl:ui d.c96 set value "dark_gray"
execute if score #circuit wl.v matches 1.. if score #copper_wire wl.v matches 4.. if score #glass wl.v matches 2.. if score #steel wl.v matches 1.. run data modify storage wl:ui d.c96 set value "white"
function wl:bench/show_13 with storage wl:ui d
