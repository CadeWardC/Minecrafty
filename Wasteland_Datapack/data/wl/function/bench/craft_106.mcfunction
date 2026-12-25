function wl:bench/count_15
execute if score #stick wl.v matches 8.. if score #steel wl.v matches 1.. if score #copper_wire wl.v matches 2.. run return run function wl:bench/make_106
data modify storage wl:ui d.msg set value "Not enough. Power Pole x4 needs 8 Stick, 1 Steel Ingot, 2 Copper Wire"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_15
