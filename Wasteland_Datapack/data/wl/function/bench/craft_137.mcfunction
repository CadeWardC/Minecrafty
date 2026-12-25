function wl:bench/count_chem
execute if score #fat wl.v matches 4.. if score #gunpowder wl.v matches 2.. if score #plastic wl.v matches 1.. run return run function wl:bench/make_137
data modify storage wl:ui d.msg set value "Not enough. Flame Fuel x40 needs 4 Animal Fat, 2 Gunpowder, 1 Plastic"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_chem
