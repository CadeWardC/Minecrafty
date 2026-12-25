function wl:bench/count_4
execute if score #steel wl.v matches 1.. if score #gunpowder wl.v matches 3.. run return run function wl:bench/make_26
data modify storage wl:ui d.msg set value "Not enough. Magnum Ammo x12 needs 1 Steel Ingot, 3 Gunpowder"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_4
