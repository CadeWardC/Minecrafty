function wl:bench/count_11
execute if score #steel wl.v matches 4.. if score #acid wl.v matches 2.. if score #gunpowder wl.v matches 6.. if score #copper_wire wl.v matches 2.. run return run function wl:bench/make_76
data modify storage wl:ui d.msg set value "Not enough. Nitro needs 4 Steel Ingot, 2 Battery Acid, 6 Gunpowder, 2 Copper Wire"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_11
