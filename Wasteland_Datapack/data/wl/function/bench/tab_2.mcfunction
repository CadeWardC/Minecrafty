function wl:bench/count_2
data modify storage wl:ui d.c11 set value "dark_gray"
execute if score #coal wl.v matches 1.. if score #bone_meal wl.v matches 2.. if score #flint wl.v matches 1.. run data modify storage wl:ui d.c11 set value "white"
data modify storage wl:ui d.c12 set value "dark_gray"
execute if score #steel wl.v matches 1.. if score #gunpowder wl.v matches 2.. run data modify storage wl:ui d.c12 set value "white"
data modify storage wl:ui d.c13 set value "dark_gray"
execute if score #steel wl.v matches 1.. if score #gunpowder wl.v matches 3.. run data modify storage wl:ui d.c13 set value "white"
data modify storage wl:ui d.c14 set value "dark_gray"
execute if score #scrap wl.v matches 2.. if score #gunpowder wl.v matches 2.. if score #paper wl.v matches 2.. run data modify storage wl:ui d.c14 set value "white"
data modify storage wl:ui d.c15 set value "dark_gray"
execute if score #steel wl.v matches 2.. if score #gunpowder wl.v matches 3.. run data modify storage wl:ui d.c15 set value "white"
function wl:bench/show_2 with storage wl:ui d
