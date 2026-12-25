function wl:bench/count_chem
execute if score #steel wl.v matches 2.. if score #gunpowder wl.v matches 3.. if score #fat wl.v matches 2.. run return run function wl:bench/make_134
data modify storage wl:ui d.msg set value "Not enough. Fire Rounds x20 needs 2 Steel Ingot, 3 Gunpowder, 2 Animal Fat"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_chem
