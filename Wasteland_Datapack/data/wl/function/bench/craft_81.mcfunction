function wl:bench/count_14
execute if score #silicon wl.v matches 1.. if score #copper_wire wl.v matches 3.. if score #redstone wl.v matches 1.. run return run function wl:bench/make_81
data modify storage wl:ui d.msg set value "Not enough. Circuit Board needs 1 Silicon, 3 Copper Wire, 1 Redstone"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_14
