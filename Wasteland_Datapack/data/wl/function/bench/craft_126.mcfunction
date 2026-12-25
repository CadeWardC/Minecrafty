function wl:bench/count_16
execute if score #steel wl.v matches 3.. if score #glass wl.v matches 2.. if score #circuit wl.v matches 2.. if score #plastic wl.v matches 1.. run return run function wl:bench/make_126
data modify storage wl:ui d.msg set value "Not enough. Security Monitor needs 3 Steel Ingot, 2 Glass, 2 Circuit Board, 1 Plastic"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_16
