function wl:bench/count_chem
execute if score #bandage wl.v matches 3.. if score #acid wl.v matches 1.. if score #plastic wl.v matches 1.. run return run function wl:bench/make_141
data modify storage wl:ui d.msg set value "Not enough. First Aid Kit needs 3 Bandage, 1 Battery Acid, 1 Plastic"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_chem
