scoreboard players operation #id wl.v = @s wl.id
execute as @e[type=minecraft:item_display,tag=wl.jack,distance=..6] if score @s wl.id = #id wl.v run kill @s
