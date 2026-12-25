function wl:bench/count_16
execute if score #steel wl.v matches 5.. if score #plastic wl.v matches 4.. if score #medkit wl.v matches 1.. if score #circuit wl.v matches 1.. if score #transformer wl.v matches 1.. run return run function wl:bench/make_116
data modify storage wl:ui d.msg set value "Not enough. Medical Station needs 5 Steel Ingot, 4 Plastic, 1 First Aid Kit, 1 Circuit Board, 1 Transformer"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_16
