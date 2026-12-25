function wl:bench/count_15
execute if score #engine wl.v matches 1.. if score #steel wl.v matches 6.. if score #copper_wire wl.v matches 6.. if score #rubber wl.v matches 2.. run return run function wl:bench/make_103
data modify storage wl:ui d.msg set value "Not enough. Fuel Generator needs 1 Engine, 6 Steel Ingot, 6 Copper Wire, 2 Rubber"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_15
