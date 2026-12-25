function wl:bench/count_8
execute if score #steel wl.v matches 4.. if score #plastic wl.v matches 1.. run return run function wl:bench/make_65
data modify storage wl:ui d.msg set value "Not enough. Bipod needs 4 Steel Ingot, 1 Plastic"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_8
