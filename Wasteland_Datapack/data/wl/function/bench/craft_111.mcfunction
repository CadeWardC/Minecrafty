function wl:bench/count_15
execute if score #titanium wl.v matches 6.. if score #steel wl.v matches 20.. if score #transformer wl.v matches 3.. if score #control_panel wl.v matches 1.. if score #motor wl.v matches 1.. run return run function wl:bench/make_111
data modify storage wl:ui d.msg set value "Not enough. Reactor needs 6 Titanium, 20 Steel Ingot, 3 Transformer, 1 Control Panel, 1 Electric Motor"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/tab_15
