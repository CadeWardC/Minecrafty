function wl:bench/count_13
execute if score #minecart wl.v matches 1.. run return run function wl:bench/make_98
data modify storage wl:ui d.msg set value "Not enough. Scrap Metal x4 needs 1 Minecart"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_13
