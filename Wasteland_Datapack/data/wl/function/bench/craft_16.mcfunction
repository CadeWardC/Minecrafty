function wl:bench/count_3
execute if score #scrap wl.v matches 6.. if score #leather wl.v matches 1.. run return run function wl:bench/make_16
data modify storage wl:ui d.msg set value "Not enough. Scrap Helmet needs 6 Scrap Metal, 1 Leather"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_3
