function wl:bench/count_11
execute if score #steel wl.v matches 8.. if score #barrel wl.v matches 2.. if score #receiver wl.v matches 1.. if score #trigger wl.v matches 1.. if score #circuit wl.v matches 1.. run return run function wl:bench/make_77
data modify storage wl:ui d.msg set value "Not enough. Roof Gun needs 8 Steel Ingot, 2 Gun Barrel, 1 Gun Receiver, 1 Trigger Group, 1 Circuit Board"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_11
