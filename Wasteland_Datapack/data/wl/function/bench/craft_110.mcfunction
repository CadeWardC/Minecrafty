function wl:bench/count_16
execute if score #steel wl.v matches 10.. if score #motor wl.v matches 2.. if score #circuit wl.v matches 1.. if score #rubber wl.v matches 2.. run return run function wl:bench/make_110
data modify storage wl:ui d.msg set value "Not enough. Garage Lift needs 10 Steel Ingot, 2 Electric Motor, 1 Circuit Board, 2 Rubber"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_16
