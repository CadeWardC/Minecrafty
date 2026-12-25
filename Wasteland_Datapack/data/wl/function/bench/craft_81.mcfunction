function wl:bench/count_12
execute if score #chassis wl.v matches 2.. if score #turbine wl.v matches 2.. if score #rotor wl.v matches 2.. if score #control_panel wl.v matches 1.. if score #battery wl.v matches 2.. if score #titanium wl.v matches 10.. if score #steel wl.v matches 6.. run return run function wl:bench/make_81
data modify storage wl:ui d.msg set value "Not enough. Transport Helicopter needs 2 Chassis, 2 Turbine, 2 Rotor Blades, 1 Control Panel, 2 Car Battery, 10 Titanium, 6 Steel Ingot"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_12
