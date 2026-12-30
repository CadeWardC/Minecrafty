scoreboard players operation #sid wl.v = @s wl.id
execute as @e[type=minecraft:item_display,tag=wl.sicon,distance=..0.9] if score @s wl.id = #sid wl.v run kill @s
