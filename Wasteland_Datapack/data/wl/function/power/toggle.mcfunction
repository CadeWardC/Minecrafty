playsound minecraft:block.lever.click block @a ~ ~ ~ .6 1
execute if entity @s[tag=wl.on] run return run function wl:power/off
function wl:power/on
