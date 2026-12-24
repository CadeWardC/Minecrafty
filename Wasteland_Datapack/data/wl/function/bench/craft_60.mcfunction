function wl:bench/count_8
execute if score #rail wl.v matches 4.. run return run function wl:bench/make_60
data modify storage wl:ui d.msg set value "Not enough. Scrap Metal needs 4 Rail"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_8
