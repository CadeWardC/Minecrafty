function wl:bench/count_14
execute if score #steel wl.v matches 2.. if score #copper_wire wl.v matches 6.. if score #redstone wl.v matches 2.. run return run function wl:bench/make_99
data modify storage wl:ui d.msg set value "Not enough. Electric Motor needs 2 Steel Ingot, 6 Copper Wire, 2 Redstone"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_14
