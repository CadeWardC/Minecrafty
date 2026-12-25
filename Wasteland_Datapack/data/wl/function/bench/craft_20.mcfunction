function wl:bench/count_3
execute if score #plastic wl.v matches 5.. if score #steel wl.v matches 1.. if score #leather wl.v matches 1.. run return run function wl:bench/make_20
data modify storage wl:ui d.msg set value "Not enough. Plastic Helmet needs 5 Plastic, 1 Steel Ingot, 1 Leather"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_3
