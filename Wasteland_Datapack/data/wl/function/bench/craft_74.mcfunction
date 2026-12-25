function wl:bench/count_13
execute if score #steel wl.v matches 6.. if score #leather wl.v matches 2.. if score #stick wl.v matches 4.. run return run function wl:bench/make_74
data modify storage wl:ui d.msg set value "Not enough. Wing Panel needs 6 Steel Ingot, 2 Leather, 4 Stick"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_13
