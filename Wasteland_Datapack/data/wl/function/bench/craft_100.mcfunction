function wl:bench/count_15
execute if score #lens wl.v matches 1.. if score #circuit wl.v matches 1.. if score #glass wl.v matches 2.. if score #steel wl.v matches 3.. run return run function wl:bench/make_100
data modify storage wl:ui d.msg set value "Not enough. Spotlight needs 1 Optic Lens, 1 Circuit Board, 2 Glass, 3 Steel Ingot"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_15
