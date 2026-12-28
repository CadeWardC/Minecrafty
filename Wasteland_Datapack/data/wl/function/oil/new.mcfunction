execute rotated as @s positioned ^ ^2.75 ^-3 run function wl:oil/jack
scoreboard players operation @e[type=minecraft:item_display,tag=wl.j_new,distance=..6] wl.id = @s wl.id
tag @e[type=minecraft:item_display,tag=wl.j_new,distance=..6] remove wl.j_new
