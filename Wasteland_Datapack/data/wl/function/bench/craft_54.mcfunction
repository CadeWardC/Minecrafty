function wl:bench/count_7
execute if score #steel wl.v matches 3.. if score #lens wl.v matches 4.. run return run function wl:bench/make_54
data modify storage wl:ui d.msg set value "Not enough. Sniper Scope needs 3 Steel Ingot, 4 Optic Lens"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_7
