function wl:bench/count_13
execute if score #circuit wl.v matches 1.. if score #copper_wire wl.v matches 4.. if score #glass wl.v matches 2.. if score #steel wl.v matches 1.. run return run function wl:bench/make_87
data modify storage wl:ui d.msg set value "Not enough. Control Panel needs 1 Circuit Board, 4 Copper Wire, 2 Glass, 1 Steel Ingot"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_13
