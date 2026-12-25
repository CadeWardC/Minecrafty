function wl:bench/count_8
execute if score #barrel wl.v matches 2.. if score #steel wl.v matches 2.. run return run function wl:bench/make_62
data modify storage wl:ui d.msg set value "Not enough. Long Barrel needs 2 Gun Barrel, 2 Steel Ingot"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_8
