function wl:bench/count_chem
execute if score #steel wl.v matches 5.. if score #gunpowder wl.v matches 4.. run return run function wl:bench/make_136
data modify storage wl:ui d.msg set value "Not enough. Piercing Rounds x20 needs 5 Steel Ingot, 4 Gunpowder"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_chem
