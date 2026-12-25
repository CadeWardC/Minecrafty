function wl:bench/count_0
execute if score #steel wl.v matches 4.. if score #scrap wl.v matches 4.. if score #stick wl.v matches 8.. run return run function wl:bench/make_0
data modify storage wl:ui d.msg set value "Not enough. Gunsmithing Bench needs 4 Steel Ingot, 4 Scrap Metal, 8 Stick"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_0
