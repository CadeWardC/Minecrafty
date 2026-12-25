function wl:bench/count_6
data modify storage wl:ui d.c47 set value "dark_gray"
execute if score #coal wl.v matches 1.. if score #bone_meal wl.v matches 2.. if score #flint wl.v matches 1.. run data modify storage wl:ui d.c47 set value "white"
data modify storage wl:ui d.c48 set value "dark_gray"
execute if score #steel wl.v matches 1.. if score #gunpowder wl.v matches 2.. run data modify storage wl:ui d.c48 set value "white"
data modify storage wl:ui d.c49 set value "dark_gray"
execute if score #steel wl.v matches 1.. if score #gunpowder wl.v matches 3.. run data modify storage wl:ui d.c49 set value "white"
data modify storage wl:ui d.c50 set value "dark_gray"
execute if score #scrap wl.v matches 2.. if score #gunpowder wl.v matches 2.. if score #paper wl.v matches 2.. run data modify storage wl:ui d.c50 set value "white"
data modify storage wl:ui d.c51 set value "dark_gray"
execute if score #steel wl.v matches 2.. if score #gunpowder wl.v matches 3.. run data modify storage wl:ui d.c51 set value "white"
function wl:bench/show_6 with storage wl:ui d
