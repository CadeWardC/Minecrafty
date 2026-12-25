function wl:bench/count_1
execute if score #plastic wl.v matches 4.. if score #steel wl.v matches 1.. if score #leather wl.v matches 1.. run return run function wl:bench/make_12
data modify storage wl:ui d.msg set value "Not enough. Plastic Boots needs 4 Plastic, 1 Steel Ingot, 1 Leather"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_1
