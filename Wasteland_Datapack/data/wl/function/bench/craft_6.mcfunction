function wl:bench/count_0
execute if score #barrel wl.v matches 3.. if score #receiver wl.v matches 1.. if score #trigger wl.v matches 1.. if score #stock wl.v matches 1.. if score #magazine wl.v matches 1.. run return run function wl:bench/make_6
data modify storage wl:ui d.msg set value "Not enough. Hunting Rifle needs 3 Gun Barrel, 1 Gun Receiver, 1 Trigger Group, 1 Gun Stock, 1 Magazine"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_0
