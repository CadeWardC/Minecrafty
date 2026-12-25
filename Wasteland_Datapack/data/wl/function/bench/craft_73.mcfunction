function wl:bench/count_10
execute if score #engine wl.v matches 2.. if score #steel wl.v matches 3.. run return run function wl:bench/make_73
data modify storage wl:ui d.msg set value "Not enough. V8 Engine needs 2 Engine, 3 Steel Ingot"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_10
