function wl:bench/count_1
execute if score #scrap wl.v matches 12.. if score #leather wl.v matches 3.. run return run function wl:bench/make_6
data modify storage wl:ui d.msg set value "Not enough. Scrap Chestplate needs 12 Scrap Metal, 3 Leather"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_1
