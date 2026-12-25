function wl:bench/count_16
execute if score #steel wl.v matches 6.. if score #glass wl.v matches 6.. if score #circuit wl.v matches 1.. if score #transformer wl.v matches 1.. run return run function wl:bench/make_114
data modify storage wl:ui d.msg set value "Not enough. Chemistry Station needs 6 Steel Ingot, 6 Glass, 1 Circuit Board, 1 Transformer"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_16
