function wl:bench/count_6
execute if score #steel wl.v matches 5.. if score #circuit wl.v matches 1.. if score #copper_wire wl.v matches 3.. run return run function wl:bench/make_41
data modify storage wl:ui d.msg set value "Not enough. Electric Gate x3 needs 5 Steel Ingot, 1 Circuit Board, 3 Copper Wire"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_6
