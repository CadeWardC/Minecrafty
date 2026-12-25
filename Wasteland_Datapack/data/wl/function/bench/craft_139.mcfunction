function wl:bench/count_chem
execute if score #acid wl.v matches 1.. if score #redstone wl.v matches 2.. if score #plastic wl.v matches 1.. run return run function wl:bench/make_139
data modify storage wl:ui d.msg set value "Not enough. Adrenaline needs 1 Battery Acid, 2 Redstone, 1 Plastic"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_chem
