function wl:bench/count_chem
execute if score #steel wl.v matches 2.. if score #gunpowder wl.v matches 5.. if score #copper_wire wl.v matches 1.. run return run function wl:bench/make_138
data modify storage wl:ui d.msg set value "Not enough. Pipe Bomb x2 needs 2 Steel Ingot, 5 Gunpowder, 1 Copper Wire"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_chem
