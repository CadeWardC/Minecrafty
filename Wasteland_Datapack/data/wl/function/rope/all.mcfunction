execute as @e[type=minecraft:zombie,tag=wl.roping] run function wl:rope/hold
execute as @a[tag=wl.roped] run function wl:rope/hold
execute as @e[type=minecraft:item_display,tag=wl.rope] at @s run function wl:rope/tick
