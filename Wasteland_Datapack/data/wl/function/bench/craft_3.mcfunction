function wl:bench/count_0
execute if score #steel wl.v matches 5.. if score #copper wl.v matches 6.. if score #redstone wl.v matches 4.. run return run function wl:bench/make_3
data modify storage wl:ui d.msg set value "Not enough. Electrical Bench needs 5 Steel Ingot, 6 Copper Ingot, 4 Redstone"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_0
