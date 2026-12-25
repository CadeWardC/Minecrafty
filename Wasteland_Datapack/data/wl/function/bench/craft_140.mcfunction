function wl:bench/count_chem
execute if score #steel wl.v matches 3.. if score #gunpowder wl.v matches 6.. if score #plastic wl.v matches 1.. run return run function wl:bench/make_140
data modify storage wl:ui d.msg set value "Not enough. Grenade x3 needs 3 Steel Ingot, 6 Gunpowder, 1 Plastic"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_chem
