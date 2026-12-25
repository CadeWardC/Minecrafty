function wl:bench/count_15
execute if score #silicon wl.v matches 4.. if score #glass wl.v matches 3.. if score #circuit wl.v matches 1.. if score #steel wl.v matches 2.. run return run function wl:bench/make_104
data modify storage wl:ui d.msg set value "Not enough. Solar Panel needs 4 Silicon, 3 Glass, 1 Circuit Board, 2 Steel Ingot"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_15
