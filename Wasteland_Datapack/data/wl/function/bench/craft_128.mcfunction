function wl:bench/count_17
execute if score #steel wl.v matches 2.. if score #wheel wl.v matches 1.. if score #motor wl.v matches 1.. if score #battery wl.v matches 1.. if score #circuit wl.v matches 1.. if score #gunpowder wl.v matches 8.. run return run function wl:bench/make_128
data modify storage wl:ui d.msg set value "Not enough. RC Car Bomb needs 2 Steel Ingot, 1 Wheel, 1 Electric Motor, 1 Car Battery, 1 Circuit Board, 8 Gunpowder"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_17
