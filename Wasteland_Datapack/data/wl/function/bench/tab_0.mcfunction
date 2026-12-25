function wl:bench/count_0
data modify storage wl:ui d.c0 set value "dark_gray"
execute if score #steel wl.v matches 4.. if score #scrap wl.v matches 4.. if score #stick wl.v matches 8.. run data modify storage wl:ui d.c0 set value "white"
data modify storage wl:ui d.c1 set value "dark_gray"
execute if score #steel wl.v matches 4.. if score #lens wl.v matches 1.. if score #stick wl.v matches 8.. run data modify storage wl:ui d.c1 set value "white"
data modify storage wl:ui d.c2 set value "dark_gray"
execute if score #steel wl.v matches 8.. if score #scrap wl.v matches 10.. run data modify storage wl:ui d.c2 set value "white"
data modify storage wl:ui d.c3 set value "dark_gray"
execute if score #steel wl.v matches 5.. if score #copper wl.v matches 6.. if score #redstone wl.v matches 4.. run data modify storage wl:ui d.c3 set value "white"
data modify storage wl:ui d.c4 set value "dark_gray"
execute if score #steel wl.v matches 12.. if score #scrap wl.v matches 8.. if score #circuit wl.v matches 1.. run data modify storage wl:ui d.c4 set value "white"
function wl:bench/show_0 with storage wl:ui d
