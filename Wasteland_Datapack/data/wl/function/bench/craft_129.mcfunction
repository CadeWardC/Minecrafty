function wl:bench/count_17
execute if score #titanium wl.v matches 2.. if score #plastic wl.v matches 4.. if score #motor wl.v matches 2.. if score #battery wl.v matches 1.. if score #circuit wl.v matches 2.. if score #lens wl.v matches 1.. run return run function wl:bench/make_129
data modify storage wl:ui d.msg set value "Not enough. Drone needs 2 Titanium, 4 Plastic, 2 Electric Motor, 1 Car Battery, 2 Circuit Board, 1 Optic Lens"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_17
