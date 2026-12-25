function wl:bench/count_11
execute if score #steel wl.v matches 10.. if score #scrap wl.v matches 6.. run return run function wl:bench/make_83
data modify storage wl:ui d.msg set value "Not enough. Spiked Ram needs 10 Steel Ingot, 6 Scrap Metal"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_11
