function wl:bench/count_11
execute if score #chassis wl.v matches 1.. if score #engine wl.v matches 2.. if score #rotor wl.v matches 1.. if score #battery wl.v matches 1.. if score #steel wl.v matches 10.. run return run function wl:bench/make_81
data modify storage wl:ui d.msg set value "Not enough. Scout Helicopter needs 1 Chassis, 2 Engine, 1 Rotor Blades, 1 Car Battery, 10 Steel Ingot"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_11
