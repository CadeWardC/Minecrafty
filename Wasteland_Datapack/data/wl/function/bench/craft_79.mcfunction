function wl:bench/count_12
execute if score #chassis wl.v matches 1.. if score #turbine wl.v matches 1.. if score #rotor wl.v matches 1.. if score #control_panel wl.v matches 1.. if score #battery wl.v matches 1.. if score #steel wl.v matches 4.. run return run function wl:bench/make_79
data modify storage wl:ui d.msg set value "Not enough. Scout Helicopter needs 1 Chassis, 1 Turbine, 1 Rotor Blades, 1 Control Panel, 1 Car Battery, 4 Steel Ingot"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_12
