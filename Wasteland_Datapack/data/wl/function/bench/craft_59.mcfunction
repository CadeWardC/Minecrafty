function wl:bench/count_8
execute if score #steel wl.v matches 14.. if score #engine wl.v matches 1.. if score #circuit wl.v matches 2.. if score #copper_wire wl.v matches 6.. if score #glass wl.v matches 2.. run return run function wl:bench/make_59
data modify storage wl:ui d.msg set value "Not enough. Refinery needs 14 Steel Ingot, 1 Engine, 2 Circuit Board, 6 Copper Wire, 2 Glass"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_8
