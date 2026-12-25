function wl:bench/count_4
execute if score #scrap wl.v matches 2.. if score #gunpowder wl.v matches 2.. if score #paper wl.v matches 2.. run return run function wl:bench/make_27
data modify storage wl:ui d.msg set value "Not enough. Shotgun Shells x8 needs 2 Scrap Metal, 2 Gunpowder, 2 Paper"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_4
