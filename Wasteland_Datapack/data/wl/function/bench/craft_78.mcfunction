function wl:bench/count_12
execute if score #chassis wl.v matches 1.. if score #engine wl.v matches 1.. if score #propeller wl.v matches 1.. if score #wing wl.v matches 2.. if score #control_panel wl.v matches 1.. if score #landing_gear wl.v matches 1.. if score #battery wl.v matches 1.. run return run function wl:bench/make_78
data modify storage wl:ui d.msg set value "Not enough. Scrap Plane needs 1 Chassis, 1 Engine, 1 Propeller, 2 Wing Panel, 1 Control Panel, 1 Landing Gear, 1 Car Battery"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_12
