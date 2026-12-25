function wl:bench/count_16
execute if score #steel wl.v matches 1.. if score #copper_wire wl.v matches 3.. run return run function wl:bench/make_107
data modify storage wl:ui d.msg set value "Not enough. Tripwire x4 needs 1 Steel Ingot, 3 Copper Wire"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_16
