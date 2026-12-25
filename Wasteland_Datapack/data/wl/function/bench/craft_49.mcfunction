function wl:bench/count_7
execute if score #engine wl.v matches 1.. if score #wheel wl.v matches 2.. if score #battery wl.v matches 1.. if score #steel wl.v matches 3.. run return run function wl:bench/make_49
data modify storage wl:ui d.msg set value "Not enough. Dirt Bike needs 1 Engine, 2 Wheel, 1 Car Battery, 3 Steel Ingot"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_7
