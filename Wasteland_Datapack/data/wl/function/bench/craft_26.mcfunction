function wl:bench/count_4
execute if score #barrel wl.v matches 1.. if score #receiver wl.v matches 1.. if score #trigger wl.v matches 1.. if score #magazine wl.v matches 2.. if score #scrap wl.v matches 4.. run return run function wl:bench/make_26
data modify storage wl:ui d.msg set value "Not enough. SMG needs 1 Gun Barrel, 1 Gun Receiver, 1 Trigger Group, 2 Magazine, 4 Scrap Metal"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_4
