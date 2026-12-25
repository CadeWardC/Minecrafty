function wl:bench/count_8
execute if score #steel wl.v matches 6.. if score #battery wl.v matches 1.. if score #circuit wl.v matches 2.. if score #copper_wire wl.v matches 8.. if score #rubber wl.v matches 2.. run return run function wl:bench/make_58
data modify storage wl:ui d.msg set value "Not enough. Charging Station needs 6 Steel Ingot, 1 Car Battery, 2 Circuit Board, 8 Copper Wire, 2 Rubber"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_8
