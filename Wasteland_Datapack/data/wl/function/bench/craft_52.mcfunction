function wl:bench/count_7
execute if score #chassis wl.v matches 2.. if score #engine wl.v matches 2.. if score #wheel wl.v matches 4.. if score #battery wl.v matches 1.. if score #steel wl.v matches 16.. run return run function wl:bench/make_52
data modify storage wl:ui d.msg set value "Not enough. Pickup Truck needs 2 Chassis, 2 Engine, 4 Wheel, 1 Car Battery, 16 Steel Ingot"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_7
