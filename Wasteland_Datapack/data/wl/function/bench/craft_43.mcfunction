function wl:bench/count_6
execute if score #steel wl.v matches 8.. if score #scrap wl.v matches 8.. if score #circuit wl.v matches 2.. if score #copper_wire wl.v matches 6.. run return run function wl:bench/make_43
data modify storage wl:ui d.msg set value "Not enough. Powered Bench needs 8 Steel Ingot, 8 Scrap Metal, 2 Circuit Board, 6 Copper Wire"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_6
