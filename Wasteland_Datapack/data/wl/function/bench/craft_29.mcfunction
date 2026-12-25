function wl:bench/count_4
execute if score #rifled_barrel wl.v matches 1.. if score #receiver wl.v matches 1.. if score #bolt wl.v matches 1.. if score #trigger wl.v matches 1.. if score #stock wl.v matches 1.. if score #magazine wl.v matches 2.. run return run function wl:bench/make_29
data modify storage wl:ui d.msg set value "Not enough. Assault Rifle needs 1 Rifled Barrel, 1 Gun Receiver, 1 Bolt Assembly, 1 Trigger Group, 1 Gun Stock, 2 Magazine"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_4
