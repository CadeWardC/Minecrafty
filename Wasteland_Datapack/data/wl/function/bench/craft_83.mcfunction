function wl:bench/count_11
execute if score #chassis wl.v matches 2.. if score #engine wl.v matches 3.. if score #rotor wl.v matches 2.. if score #battery wl.v matches 2.. if score #steel wl.v matches 30.. run return run function wl:bench/make_83
data modify storage wl:ui d.msg set value "Not enough. Transport Helicopter needs 2 Chassis, 3 Engine, 2 Rotor Blades, 2 Car Battery, 30 Steel Ingot"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_11
