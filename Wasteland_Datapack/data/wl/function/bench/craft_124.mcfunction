function wl:bench/count_16
execute if score #steel wl.v matches 3.. if score #circuit wl.v matches 2.. if score #battery wl.v matches 1.. if score #copper_wire wl.v matches 4.. run return run function wl:bench/make_124
data modify storage wl:ui d.msg set value "Not enough. Radio needs 3 Steel Ingot, 2 Circuit Board, 1 Car Battery, 4 Copper Wire"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_16
