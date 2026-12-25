function wl:bench/count_16
execute if score #steel wl.v matches 5.. if score #battery wl.v matches 1.. if score #circuit wl.v matches 1.. if score #transformer wl.v matches 1.. if score #rubber wl.v matches 2.. run return run function wl:bench/make_102
data modify storage wl:ui d.msg set value "Not enough. Charging Station needs 5 Steel Ingot, 1 Car Battery, 1 Circuit Board, 1 Transformer, 2 Rubber"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_16
