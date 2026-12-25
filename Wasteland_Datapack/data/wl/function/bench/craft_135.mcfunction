function wl:bench/count_chem
execute if score #steel wl.v matches 2.. if score #gunpowder wl.v matches 2.. if score #copper_wire wl.v matches 4.. if score #acid wl.v matches 1.. run return run function wl:bench/make_135
data modify storage wl:ui d.msg set value "Not enough. Shock Rounds x20 needs 2 Steel Ingot, 2 Gunpowder, 4 Copper Wire, 1 Battery Acid"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_chem
