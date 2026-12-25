function wl:bench/count_16
execute if score #steel wl.v matches 12.. if score #motor wl.v matches 1.. if score #transformer wl.v matches 1.. if score #circuit wl.v matches 1.. if score #glass wl.v matches 2.. run return run function wl:bench/make_113
data modify storage wl:ui d.msg set value "Not enough. Refinery needs 12 Steel Ingot, 1 Electric Motor, 1 Transformer, 1 Circuit Board, 2 Glass"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_16
