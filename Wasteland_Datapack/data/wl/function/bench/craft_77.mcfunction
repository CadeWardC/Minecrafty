function wl:bench/count_13
execute if score #engine wl.v matches 1.. if score #steel wl.v matches 8.. if score #copper wl.v matches 4.. run return run function wl:bench/make_77
data modify storage wl:ui d.msg set value "Not enough. Turbine needs 1 Engine, 8 Steel Ingot, 4 Copper Ingot"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_13
