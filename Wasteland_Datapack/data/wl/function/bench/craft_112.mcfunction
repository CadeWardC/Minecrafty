function wl:bench/count_16
execute if score #steel wl.v matches 5.. if score #rubber wl.v matches 4.. if score #wheel wl.v matches 2.. if score #motor wl.v matches 1.. run return run function wl:bench/make_112
data modify storage wl:ui d.msg set value "Not enough. Zombie Treadmill needs 5 Steel Ingot, 4 Rubber, 2 Wheel, 1 Electric Motor"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_16
