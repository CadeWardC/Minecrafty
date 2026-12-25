function wl:bench/count_8
execute if score #magazine wl.v matches 1.. if score #steel wl.v matches 1.. if score #plastic wl.v matches 2.. run return run function wl:bench/make_57
data modify storage wl:ui d.msg set value "Not enough. Extended Mag needs 1 Magazine, 1 Steel Ingot, 2 Plastic"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_8
