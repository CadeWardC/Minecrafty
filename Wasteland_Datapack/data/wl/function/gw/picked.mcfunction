tag @s add wl.who
execute as @e[type=minecraft:item_display,tag=wl.gwb,distance=..8,limit=1,sort=nearest] at @s run function wl:gw/fill
tag @s remove wl.who
