function wl:bench/count_13
execute if score #steel wl.v matches 12.. if score #copper wl.v matches 4.. run return run function wl:bench/make_84
data modify storage wl:ui d.msg set value "Not enough. Rotor Blades needs 12 Steel Ingot, 4 Copper Ingot"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_13
