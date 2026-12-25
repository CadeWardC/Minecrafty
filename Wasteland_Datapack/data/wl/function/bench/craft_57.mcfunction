function wl:bench/count_8
execute if score #steel wl.v matches 12.. if score #engine wl.v matches 1.. if score #circuit wl.v matches 1.. if score #rubber wl.v matches 2.. run return run function wl:bench/make_57
data modify storage wl:ui d.msg set value "Not enough. Garage Lift needs 12 Steel Ingot, 1 Engine, 1 Circuit Board, 2 Rubber"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_8
