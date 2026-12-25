function wl:bench/count_14
execute if score #uranium wl.v matches 4.. if score #titanium wl.v matches 1.. if score #steel wl.v matches 2.. run return run function wl:bench/make_101
data modify storage wl:ui d.msg set value "Not enough. Fuel Rod needs 4 Uranium, 1 Titanium, 2 Steel Ingot"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_14
