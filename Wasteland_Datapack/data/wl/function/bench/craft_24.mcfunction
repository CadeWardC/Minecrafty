function wl:bench/count_4
execute if score #coal wl.v matches 1.. if score #bone_meal wl.v matches 2.. if score #flint wl.v matches 1.. run return run function wl:bench/make_24
data modify storage wl:ui d.msg set value "Not enough. Gunpowder x3 needs 1 Coal, 2 Bone Meal, 1 Flint"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_4
