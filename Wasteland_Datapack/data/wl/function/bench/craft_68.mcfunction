function wl:bench/count_8
execute if score #trigger wl.v matches 2.. if score #steel wl.v matches 1.. run return run function wl:bench/make_68
data modify storage wl:ui d.msg set value "Not enough. Rapid Trigger needs 2 Trigger Group, 1 Steel Ingot"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_8
