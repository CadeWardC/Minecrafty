function wl:bench/count_13
execute if score #wheel wl.v matches 2.. if score #steel wl.v matches 3.. run return run function wl:bench/make_86
data modify storage wl:ui d.msg set value "Not enough. Landing Gear needs 2 Wheel, 3 Steel Ingot"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_13
