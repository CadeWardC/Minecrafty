function wl:bench/count_12
execute if score #chassis wl.v matches 3.. if score #engine wl.v matches 2.. if score #propeller wl.v matches 2.. if score #wing wl.v matches 4.. if score #control_panel wl.v matches 1.. if score #landing_gear wl.v matches 2.. if score #battery wl.v matches 2.. if score #titanium wl.v matches 8.. if score #steel wl.v matches 6.. run return run function wl:bench/make_89
data modify storage wl:ui d.msg set value "Not enough. Cargo Plane needs 3 Chassis, 2 Engine, 2 Propeller, 4 Wing Panel, 1 Control Panel, 2 Landing Gear, 2 Car Battery, 8 Titanium, 6 Steel Ingot"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_12
