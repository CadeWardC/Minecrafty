function wl:bench/count_16
execute if score #steel wl.v matches 2.. if score #lens wl.v matches 1.. if score #circuit wl.v matches 1.. if score #copper_wire wl.v matches 2.. run return run function wl:bench/make_125
data modify storage wl:ui d.msg set value "Not enough. Security Camera x2 needs 2 Steel Ingot, 1 Optic Lens, 1 Circuit Board, 2 Copper Wire"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_16
