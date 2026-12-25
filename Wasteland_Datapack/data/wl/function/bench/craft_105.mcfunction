function wl:bench/count_15
execute if score #battery wl.v matches 2.. if score #acid wl.v matches 3.. if score #copper_wire wl.v matches 4.. if score #steel wl.v matches 4.. run return run function wl:bench/make_105
data modify storage wl:ui d.msg set value "Not enough. Battery Bank needs 2 Car Battery, 3 Battery Acid, 4 Copper Wire, 4 Steel Ingot"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_15
