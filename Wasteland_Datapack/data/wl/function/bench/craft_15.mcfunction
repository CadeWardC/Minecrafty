function wl:bench/count_1
execute if score #titanium wl.v matches 7.. if score #plastic wl.v matches 3.. run return run function wl:bench/make_15
data modify storage wl:ui d.msg set value "Not enough. Titanium Leggings needs 7 Titanium, 3 Plastic"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_1
