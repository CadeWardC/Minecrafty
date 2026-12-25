function wl:bench/count_1
execute if score #titanium wl.v matches 4.. if score #plastic wl.v matches 2.. run return run function wl:bench/make_16
data modify storage wl:ui d.msg set value "Not enough. Titanium Boots needs 4 Titanium, 2 Plastic"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_1
