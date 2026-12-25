function wl:bench/count_14
execute if score #steel wl.v matches 3.. if score #copper_wire wl.v matches 8.. if score #rubber wl.v matches 1.. run return run function wl:bench/make_100
data modify storage wl:ui d.msg set value "Not enough. Transformer needs 3 Steel Ingot, 8 Copper Wire, 1 Rubber"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_14
