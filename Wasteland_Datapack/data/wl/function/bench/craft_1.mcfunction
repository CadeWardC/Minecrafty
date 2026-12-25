function wl:bench/count_0
execute if score #steel wl.v matches 4.. if score #lens wl.v matches 1.. if score #stick wl.v matches 8.. run return run function wl:bench/make_1
data modify storage wl:ui d.msg set value "Not enough. Attachment Bench needs 4 Steel Ingot, 1 Optic Lens, 8 Stick"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_0
