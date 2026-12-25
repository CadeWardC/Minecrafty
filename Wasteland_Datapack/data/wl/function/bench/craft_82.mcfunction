function wl:bench/count_11
execute if score #chassis wl.v matches 3.. if score #engine wl.v matches 2.. if score #propeller wl.v matches 2.. if score #wing wl.v matches 4.. if score #wheel wl.v matches 3.. if score #battery wl.v matches 2.. if score #steel wl.v matches 24.. run return run function wl:bench/make_82
data modify storage wl:ui d.msg set value "Not enough. Cargo Plane needs 3 Chassis, 2 Engine, 2 Propeller, 4 Wing Panel, 3 Wheel, 2 Car Battery, 24 Steel Ingot"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_11
