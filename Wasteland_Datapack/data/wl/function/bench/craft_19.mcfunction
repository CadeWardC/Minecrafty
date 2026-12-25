function wl:bench/count_2
execute if score #steel wl.v matches 2.. if score #scrap wl.v matches 3.. run return run function wl:bench/make_19
data modify storage wl:ui d.msg set value "Not enough. Repair Kit needs 2 Steel Ingot, 3 Scrap Metal"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_2
