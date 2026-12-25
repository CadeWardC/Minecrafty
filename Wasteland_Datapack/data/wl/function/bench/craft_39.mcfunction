function wl:bench/count_6
execute if score #steel wl.v matches 1.. if score #gunpowder wl.v matches 4.. if score #redstone wl.v matches 1.. run return run function wl:bench/make_39
data modify storage wl:ui d.msg set value "Not enough. Land Mine x2 needs 1 Steel Ingot, 4 Gunpowder, 1 Redstone"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_6
