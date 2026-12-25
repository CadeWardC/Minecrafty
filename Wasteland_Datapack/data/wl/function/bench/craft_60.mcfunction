function wl:bench/count_10
execute if score #steel wl.v matches 1.. if score #leather wl.v matches 2.. run return run function wl:bench/make_60
data modify storage wl:ui d.msg set value "Not enough. Wheel needs 1 Steel Ingot, 2 Leather"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_10
