function wl:bench/count_8
execute if score #leather wl.v matches 2.. if score #scrap wl.v matches 2.. run return run function wl:bench/make_67
data modify storage wl:ui d.msg set value "Not enough. Shell Holder needs 2 Leather, 2 Scrap Metal"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_8
