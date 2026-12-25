function wl:bench/count_7
execute if score #steel wl.v matches 1.. if score #lens wl.v matches 1.. if score #redstone wl.v matches 2.. run return run function wl:bench/make_52
data modify storage wl:ui d.msg set value "Not enough. Red Dot Sight needs 1 Steel Ingot, 1 Optic Lens, 2 Redstone"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_7
