function wl:bench/count_chem
execute if score #glass wl.v matches 2.. if score #fat wl.v matches 3.. if score #paper wl.v matches 1.. run return run function wl:bench/make_135
data modify storage wl:ui d.msg set value "Not enough. Firebomb x2 needs 2 Glass, 3 Animal Fat, 1 Paper"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_chem
