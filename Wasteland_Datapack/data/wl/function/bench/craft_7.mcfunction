function wl:bench/count_1
execute if score #scrap wl.v matches 10.. if score #leather wl.v matches 2.. run return run function wl:bench/make_7
data modify storage wl:ui d.msg set value "Not enough. Scrap Leggings needs 10 Scrap Metal, 2 Leather"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_1
