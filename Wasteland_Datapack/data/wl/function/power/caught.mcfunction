function wl:power/own
tag @s add wl.tread
data modify entity @s PersistenceRequired set value 1b
playsound minecraft:block.lever.click block @a ~ ~ ~ .8 .7
