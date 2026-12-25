function wl:bench/count_16
execute if score #steel wl.v matches 3.. if score #circuit wl.v matches 1.. if score #copper_wire wl.v matches 4.. run return run function wl:bench/make_113
data modify storage wl:ui d.msg set value "Not enough. Fuse Box needs 3 Steel Ingot, 1 Circuit Board, 4 Copper Wire"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_16
