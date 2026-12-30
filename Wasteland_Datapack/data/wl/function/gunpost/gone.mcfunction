particle minecraft:explosion ~ ~ ~
particle minecraft:large_smoke ~ ~ ~ .3 .3 .3 .02 20
playsound minecraft:entity.generic.explode block @a ~ ~ ~ 1 1.4
kill @e[type=minecraft:item_display,tag=wl.postshell,distance=..1.2]
kill @s
