function wl:bench/count_5
execute if score #glass wl.v matches 2.. if score #copper wl.v matches 1.. run return run function wl:bench/make_34
data modify storage wl:ui d.msg set value "Not enough. Optic Lens needs 2 Glass, 1 Copper Ingot"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_5
