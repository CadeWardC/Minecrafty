function wl:bench/count_15
execute if score #steel wl.v matches 1.. if score #copper_wire wl.v matches 2.. if score #redstone wl.v matches 1.. run return run function wl:bench/make_107
data modify storage wl:ui d.msg set value "Not enough. Power Switch needs 1 Steel Ingot, 2 Copper Wire, 1 Redstone"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_15
