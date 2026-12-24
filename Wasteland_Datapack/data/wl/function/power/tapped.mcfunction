execute on target run tag @s add wl.who
data remove entity @s interaction
execute positioned ~ ~.51 ~ as @e[type=minecraft:item_display,tag=wl.dev,distance=..0.45,limit=1,sort=nearest] at @s run function wl:power/use
tag @a[tag=wl.who] remove wl.who
