function wl:bench/count_0
execute if score #steel wl.v matches 12.. if score #scrap wl.v matches 8.. if score #circuit wl.v matches 1.. run return run function wl:bench/make_4
data modify storage wl:ui d.msg set value "Not enough. Aircraft Bench needs 12 Steel Ingot, 8 Scrap Metal, 1 Circuit Board"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_0
