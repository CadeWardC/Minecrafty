function wl:bench/count_4
execute if score #steel wl.v matches 8.. if score #barrel wl.v matches 1.. if score #receiver wl.v matches 1.. if score #trigger wl.v matches 1.. if score #redstone wl.v matches 4.. run return run function wl:bench/make_27
data modify storage wl:ui d.msg set value "Not enough. Auto Turret needs 8 Steel Ingot, 1 Gun Barrel, 1 Gun Receiver, 1 Trigger Group, 4 Redstone"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_4
