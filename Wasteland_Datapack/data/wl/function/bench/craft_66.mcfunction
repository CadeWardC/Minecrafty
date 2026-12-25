function wl:bench/count_8
execute if score #magazine wl.v matches 1.. if score #plastic wl.v matches 2.. if score #rubber wl.v matches 1.. run return run function wl:bench/make_66
data modify storage wl:ui d.msg set value "Not enough. Quick Mag needs 1 Magazine, 2 Plastic, 1 Rubber"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_8
