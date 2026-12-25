function wl:bench/count_15
execute if score #glass wl.v matches 2.. if score #copper_wire wl.v matches 2.. if score #steel wl.v matches 1.. run return run function wl:bench/make_108
data modify storage wl:ui d.msg set value "Not enough. Lamp x2 needs 2 Glass, 2 Copper Wire, 1 Steel Ingot"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_15
