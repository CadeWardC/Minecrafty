function wl:bench/count_8
execute if score #steel wl.v matches 4.. if score #stick wl.v matches 1.. run return run function wl:bench/make_63
data modify storage wl:ui d.msg set value "Not enough. Bayonet needs 4 Steel Ingot, 1 Stick"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_8
