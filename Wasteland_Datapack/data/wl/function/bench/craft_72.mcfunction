function wl:bench/count_9
execute if score #chassis wl.v matches 1.. if score #v8 wl.v matches 1.. if score #gearbox wl.v matches 1.. if score #suspension wl.v matches 1.. if score #wheel wl.v matches 4.. if score #battery wl.v matches 1.. if score #steel wl.v matches 4.. run return run function wl:bench/make_72
data modify storage wl:ui d.msg set value "Not enough. Muscle Car needs 1 Chassis, 1 V8 Engine, 1 Gearbox, 1 Suspension, 4 Wheel, 1 Car Battery, 4 Steel Ingot"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_9
