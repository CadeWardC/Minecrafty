function wl:bench/count_11
execute if score #chassis wl.v matches 1.. if score #engine wl.v matches 1.. if score #propeller wl.v matches 1.. if score #wing wl.v matches 2.. if score #wheel wl.v matches 2.. if score #battery wl.v matches 1.. run return run function wl:bench/make_80
data modify storage wl:ui d.msg set value "Not enough. Scrap Plane needs 1 Chassis, 1 Engine, 1 Propeller, 2 Wing Panel, 2 Wheel, 1 Car Battery"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_11
