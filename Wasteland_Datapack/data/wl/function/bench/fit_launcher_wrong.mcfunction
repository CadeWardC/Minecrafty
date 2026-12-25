data modify storage wl:ui d.msg set value "The Grenade Launcher does not fit this gun"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/fit
