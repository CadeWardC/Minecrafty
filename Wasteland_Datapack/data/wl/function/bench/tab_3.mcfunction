function wl:bench/count_3
data modify storage wl:ui d.c16 set value "dark_gray"
execute if score #steel wl.v matches 3.. run data modify storage wl:ui d.c16 set value "white"
data modify storage wl:ui d.c17 set value "dark_gray"
execute if score #steel wl.v matches 4.. if score #scrap wl.v matches 2.. run data modify storage wl:ui d.c17 set value "white"
data modify storage wl:ui d.c18 set value "dark_gray"
execute if score #steel wl.v matches 1.. if score #scrap wl.v matches 2.. run data modify storage wl:ui d.c18 set value "white"
data modify storage wl:ui d.c19 set value "dark_gray"
execute if score #stick wl.v matches 6.. if score #leather wl.v matches 1.. run data modify storage wl:ui d.c19 set value "white"
data modify storage wl:ui d.c20 set value "dark_gray"
execute if score #steel wl.v matches 1.. if score #scrap wl.v matches 1.. run data modify storage wl:ui d.c20 set value "white"
data modify storage wl:ui d.c21 set value "dark_gray"
execute if score #glass wl.v matches 2.. if score #copper wl.v matches 1.. run data modify storage wl:ui d.c21 set value "white"
function wl:bench/show_3 with storage wl:ui d
