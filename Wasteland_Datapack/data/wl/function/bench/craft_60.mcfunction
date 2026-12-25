function wl:bench/count_8
execute if score #steel wl.v matches 8.. if score #glass wl.v matches 6.. if score #circuit wl.v matches 1.. if score #copper_wire wl.v matches 4.. run return run function wl:bench/make_60
data modify storage wl:ui d.msg set value "Not enough. Chemistry Station needs 8 Steel Ingot, 6 Glass, 1 Circuit Board, 4 Copper Wire"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_8
