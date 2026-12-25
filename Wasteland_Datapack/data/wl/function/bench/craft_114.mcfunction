function wl:bench/count_16
execute if score #steel wl.v matches 4.. if score #circuit wl.v matches 1.. if score #motor wl.v matches 1.. run return run function wl:bench/make_114
data modify storage wl:ui d.msg set value "Not enough. Electric Gate x3 needs 4 Steel Ingot, 1 Circuit Board, 1 Electric Motor"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_16
