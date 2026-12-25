function wl:bench/count_2
execute if score #stick wl.v matches 8.. if score #scrap wl.v matches 2.. run return run function wl:bench/make_21
data modify storage wl:ui d.msg set value "Not enough. Wooden Barricade x2 needs 8 Stick, 2 Scrap Metal"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_2
