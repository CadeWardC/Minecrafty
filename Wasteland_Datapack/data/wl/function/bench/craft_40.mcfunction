function wl:bench/count_6
execute if score #steel wl.v matches 1.. if score #gunpowder wl.v matches 2.. run return run function wl:bench/make_40
data modify storage wl:ui d.msg set value "Not enough. Pistol Ammo x24 needs 1 Steel Ingot, 2 Gunpowder"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_6
