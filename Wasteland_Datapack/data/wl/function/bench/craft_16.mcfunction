function wl:bench/count_3
execute if score #steel wl.v matches 3.. run return run function wl:bench/make_16
data modify storage wl:ui d.msg set value "Not enough. Gun Barrel needs 3 Steel Ingot"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_3
