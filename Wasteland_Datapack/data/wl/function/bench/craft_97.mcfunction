function wl:bench/count_14
execute if score #copper wl.v matches 1.. run return run function wl:bench/make_97
data modify storage wl:ui d.msg set value "Not enough. Copper Wire x4 needs 1 Copper Ingot"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_14
