function wl:bench/count_8
execute if score #steel wl.v matches 6.. if score #rubber wl.v matches 4.. if score #wheel wl.v matches 2.. if score #copper_wire wl.v matches 4.. run return run function wl:bench/make_52
data modify storage wl:ui d.msg set value "Not enough. Zombie Treadmill needs 6 Steel Ingot, 4 Rubber, 2 Wheel, 4 Copper Wire"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_8
