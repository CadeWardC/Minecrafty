function wl:bench/count_8
execute if score #barrel wl.v matches 2.. if score #trigger wl.v matches 1.. if score #steel wl.v matches 6.. if score #plastic wl.v matches 3.. run return run function wl:bench/make_52
data modify storage wl:ui d.msg set value "Not enough. Grenade Launcher needs 2 Gun Barrel, 1 Trigger Group, 6 Steel Ingot, 3 Plastic"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_8
