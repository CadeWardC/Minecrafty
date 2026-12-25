function wl:bench/count_2
execute if score #steel wl.v matches 3.. if score #plastic wl.v matches 2.. run return run function wl:bench/make_11
data modify storage wl:ui d.msg set value "Not enough. Silencer needs 3 Steel Ingot, 2 Plastic"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_2
