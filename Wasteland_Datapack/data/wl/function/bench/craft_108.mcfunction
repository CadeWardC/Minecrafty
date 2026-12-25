function wl:bench/count_16
execute if score #steel wl.v matches 2.. if score #circuit wl.v matches 1.. if score #lens wl.v matches 1.. if score #copper_wire wl.v matches 2.. run return run function wl:bench/make_108
data modify storage wl:ui d.msg set value "Not enough. Motion Sensor needs 2 Steel Ingot, 1 Circuit Board, 1 Optic Lens, 2 Copper Wire"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_16
