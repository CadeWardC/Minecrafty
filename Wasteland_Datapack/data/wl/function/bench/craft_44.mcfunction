function wl:bench/count_6
execute if score #chassis wl.v matches 3.. if score #engine wl.v matches 3.. if score #wheel wl.v matches 6.. if score #battery wl.v matches 2.. if score #steel wl.v matches 48.. run return run function wl:bench/make_44
data modify storage wl:ui d.msg set value "Not enough. Armored Truck needs 3 Chassis, 3 Engine, 6 Wheel, 2 Car Battery, 48 Steel Ingot"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_6
