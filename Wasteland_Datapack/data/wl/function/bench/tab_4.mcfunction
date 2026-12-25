function wl:bench/count_4
data modify storage wl:ui d.c24 set value "dark_gray"
execute if score #coal wl.v matches 1.. if score #bone_meal wl.v matches 2.. if score #flint wl.v matches 1.. run data modify storage wl:ui d.c24 set value "white"
data modify storage wl:ui d.c25 set value "dark_gray"
execute if score #steel wl.v matches 1.. if score #gunpowder wl.v matches 2.. run data modify storage wl:ui d.c25 set value "white"
data modify storage wl:ui d.c26 set value "dark_gray"
execute if score #steel wl.v matches 1.. if score #gunpowder wl.v matches 3.. run data modify storage wl:ui d.c26 set value "white"
data modify storage wl:ui d.c27 set value "dark_gray"
execute if score #scrap wl.v matches 2.. if score #gunpowder wl.v matches 2.. if score #paper wl.v matches 2.. run data modify storage wl:ui d.c27 set value "white"
data modify storage wl:ui d.c28 set value "dark_gray"
execute if score #steel wl.v matches 2.. if score #gunpowder wl.v matches 3.. run data modify storage wl:ui d.c28 set value "white"
function wl:bench/show_4 with storage wl:ui d
