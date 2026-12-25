function wl:bench/count_15
execute if score #copper_wire wl.v matches 3.. if score #rubber wl.v matches 1.. run return run function wl:bench/make_102
data modify storage wl:ui d.msg set value "Not enough. Power Cable x2 needs 3 Copper Wire, 1 Rubber"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_15
