function wl:bench/count_17
execute if score #steel wl.v matches 2.. if score #copper_wire wl.v matches 6.. if score #rubber wl.v matches 1.. run return run function wl:bench/make_130
data modify storage wl:ui d.msg set value "Not enough. Zip Line needs 2 Steel Ingot, 6 Copper Wire, 1 Rubber"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_17
