function wl:bench/count_5
execute if score #steel wl.v matches 4.. if score #scrap wl.v matches 2.. run return run function wl:bench/make_46
data modify storage wl:ui d.msg set value "Not enough. Bolt Assembly needs 4 Steel Ingot, 2 Scrap Metal"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_5
