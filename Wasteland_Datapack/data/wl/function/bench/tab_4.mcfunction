function wl:bench/count_4
data modify storage wl:ui d.c22 set value "dark_gray"
execute if score #stick wl.v matches 8.. if score #scrap wl.v matches 2.. run data modify storage wl:ui d.c22 set value "white"
data modify storage wl:ui d.c23 set value "dark_gray"
execute if score #steel wl.v matches 3.. if score #scrap wl.v matches 2.. run data modify storage wl:ui d.c23 set value "white"
data modify storage wl:ui d.c24 set value "dark_gray"
execute if score #steel wl.v matches 1.. if score #scrap wl.v matches 4.. run data modify storage wl:ui d.c24 set value "white"
data modify storage wl:ui d.c25 set value "dark_gray"
execute if score #steel wl.v matches 1.. if score #scrap wl.v matches 2.. run data modify storage wl:ui d.c25 set value "white"
data modify storage wl:ui d.c26 set value "dark_gray"
execute if score #steel wl.v matches 1.. if score #gunpowder wl.v matches 4.. if score #redstone wl.v matches 1.. run data modify storage wl:ui d.c26 set value "white"
data modify storage wl:ui d.c27 set value "dark_gray"
execute if score #steel wl.v matches 8.. if score #barrel wl.v matches 1.. if score #receiver wl.v matches 1.. if score #trigger wl.v matches 1.. if score #redstone wl.v matches 4.. run data modify storage wl:ui d.c27 set value "white"
function wl:bench/show_4 with storage wl:ui d
