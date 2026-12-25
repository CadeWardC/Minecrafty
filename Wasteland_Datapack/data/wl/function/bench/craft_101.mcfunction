function wl:bench/count_16
execute if score #steel wl.v matches 12.. if score #motor wl.v matches 2.. if score #circuit wl.v matches 1.. run return run function wl:bench/make_101
data modify storage wl:ui d.msg set value "Not enough. Crusher needs 12 Steel Ingot, 2 Electric Motor, 1 Circuit Board"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_16
