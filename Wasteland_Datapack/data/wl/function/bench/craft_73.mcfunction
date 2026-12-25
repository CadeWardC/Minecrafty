function wl:bench/count_10
execute if score #iron_door wl.v matches 1.. run return run function wl:bench/make_73
data modify storage wl:ui d.msg set value "Not enough. Scrap Metal needs 1 Iron Door"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_10
