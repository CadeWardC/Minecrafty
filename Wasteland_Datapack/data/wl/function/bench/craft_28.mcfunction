function wl:bench/count_4
execute if score #steel wl.v matches 2.. if score #gunpowder wl.v matches 3.. run return run function wl:bench/make_28
data modify storage wl:ui d.msg set value "Not enough. Rifle Ammo x20 needs 2 Steel Ingot, 3 Gunpowder"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_4
