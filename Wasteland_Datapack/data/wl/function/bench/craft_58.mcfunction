function wl:bench/count_9
execute if score #chassis wl.v matches 3.. if score #v8 wl.v matches 2.. if score #gearbox wl.v matches 2.. if score #suspension wl.v matches 2.. if score #wheel wl.v matches 6.. if score #battery wl.v matches 2.. if score #steel wl.v matches 26.. run return run function wl:bench/make_58
data modify storage wl:ui d.msg set value "Not enough. Armored Truck needs 3 Chassis, 2 V8 Engine, 2 Gearbox, 2 Suspension, 6 Wheel, 2 Car Battery, 26 Steel Ingot"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_9
