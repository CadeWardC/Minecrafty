function wl:bench/count_8
execute if score #lens wl.v matches 2.. if score #circuit wl.v matches 1.. if score #copper_wire wl.v matches 2.. if score #plastic wl.v matches 1.. run return run function wl:bench/make_59
data modify storage wl:ui d.msg set value "Not enough. Laser needs 2 Optic Lens, 1 Circuit Board, 2 Copper Wire, 1 Plastic"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_8
