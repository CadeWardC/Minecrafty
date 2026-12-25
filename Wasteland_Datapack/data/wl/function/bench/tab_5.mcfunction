function wl:bench/count_5
data modify storage wl:ui d.c29 set value "dark_gray"
execute if score #steel wl.v matches 3.. run data modify storage wl:ui d.c29 set value "white"
data modify storage wl:ui d.c30 set value "dark_gray"
execute if score #steel wl.v matches 4.. if score #scrap wl.v matches 2.. run data modify storage wl:ui d.c30 set value "white"
data modify storage wl:ui d.c31 set value "dark_gray"
execute if score #steel wl.v matches 1.. if score #scrap wl.v matches 2.. run data modify storage wl:ui d.c31 set value "white"
data modify storage wl:ui d.c32 set value "dark_gray"
execute if score #stick wl.v matches 6.. if score #leather wl.v matches 1.. run data modify storage wl:ui d.c32 set value "white"
data modify storage wl:ui d.c33 set value "dark_gray"
execute if score #steel wl.v matches 1.. if score #scrap wl.v matches 1.. run data modify storage wl:ui d.c33 set value "white"
data modify storage wl:ui d.c34 set value "dark_gray"
execute if score #glass wl.v matches 2.. if score #copper wl.v matches 1.. run data modify storage wl:ui d.c34 set value "white"
function wl:bench/show_5 with storage wl:ui d
