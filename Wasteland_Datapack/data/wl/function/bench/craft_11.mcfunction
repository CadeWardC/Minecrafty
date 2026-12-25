function wl:bench/count_1
execute if score #plastic wl.v matches 7.. if score #steel wl.v matches 2.. if score #leather wl.v matches 1.. run return run function wl:bench/make_11
data modify storage wl:ui d.msg set value "Not enough. Plastic Leggings needs 7 Plastic, 2 Steel Ingot, 1 Leather"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_1
