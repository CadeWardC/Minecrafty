function wl:bench/count_16
execute if score #steel wl.v matches 8.. if score #scrap wl.v matches 8.. if score #circuit wl.v matches 1.. if score #motor wl.v matches 1.. run return run function wl:bench/make_118
data modify storage wl:ui d.msg set value "Not enough. Powered Bench needs 8 Steel Ingot, 8 Scrap Metal, 1 Circuit Board, 1 Electric Motor"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_16
