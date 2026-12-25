function wl:bench/count_chem
execute if score #bone_meal wl.v matches 2.. if score #redstone wl.v matches 1.. if score #plastic wl.v matches 1.. run return run function wl:bench/make_142
data modify storage wl:ui d.msg set value "Not enough. Painkillers x2 needs 2 Bone Meal, 1 Redstone, 1 Plastic"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_chem
