function wl:bench/count_8
execute if score #steel wl.v matches 12.. if score #engine wl.v matches 1.. if score #circuit wl.v matches 1.. if score #copper_wire wl.v matches 4.. run return run function wl:bench/make_62
data modify storage wl:ui d.msg set value "Not enough. Crusher needs 12 Steel Ingot, 1 Engine, 1 Circuit Board, 4 Copper Wire"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_8
