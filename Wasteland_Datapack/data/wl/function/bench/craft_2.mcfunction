function wl:bench/count_0
execute if score #steel wl.v matches 8.. if score #scrap wl.v matches 10.. run return run function wl:bench/make_2
data modify storage wl:ui d.msg set value "Not enough. Garage Bench needs 8 Steel Ingot, 10 Scrap Metal"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_0
