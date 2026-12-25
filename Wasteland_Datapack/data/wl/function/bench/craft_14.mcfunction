function wl:bench/count_1
execute if score #titanium wl.v matches 8.. if score #plastic wl.v matches 4.. run return run function wl:bench/make_14
data modify storage wl:ui d.msg set value "Not enough. Titanium Chestplate needs 8 Titanium, 4 Plastic"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_1
