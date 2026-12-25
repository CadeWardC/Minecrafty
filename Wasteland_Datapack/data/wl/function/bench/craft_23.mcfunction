function wl:bench/count_2
execute if score #steel wl.v matches 1.. if score #scrap wl.v matches 4.. run return run function wl:bench/make_23
data modify storage wl:ui d.msg set value "Not enough. Spike Trap x2 needs 1 Steel Ingot, 4 Scrap Metal"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_2
