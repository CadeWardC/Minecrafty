data modify storage wl:ui d.msg set value "Nothing is fitted to this gun"
data modify storage wl:ui d.col set value "red"
playsound minecraft:block.dispenser.fail block @s ~ ~ ~ .6 1
function wl:bench/fit
