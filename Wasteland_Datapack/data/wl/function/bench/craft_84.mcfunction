function wl:bench/count_11
execute if score #steel wl.v matches 16.. if score #rubber wl.v matches 2.. run return run function wl:bench/make_84
data modify storage wl:ui d.msg set value "Not enough. Armor Plates needs 16 Steel Ingot, 2 Rubber"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_11
