function wl:bench/count_1
execute if score #plastic wl.v matches 2.. if score #rubber wl.v matches 3.. run return run function wl:bench/make_20
data modify storage wl:ui d.msg set value "Not enough. Hazard Boots needs 2 Plastic, 3 Rubber"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_1
