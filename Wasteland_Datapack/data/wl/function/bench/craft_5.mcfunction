function wl:bench/count_0
execute if score #barrel wl.v matches 2.. if score #receiver wl.v matches 2.. if score #trigger wl.v matches 1.. if score #stock wl.v matches 1.. if score #magazine wl.v matches 2.. run return run function wl:bench/make_5
data modify storage wl:ui d.msg set value "Not enough. Assault Rifle needs 2 Gun Barrel, 2 Gun Receiver, 1 Trigger Group, 1 Gun Stock, 2 Magazine"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_0
