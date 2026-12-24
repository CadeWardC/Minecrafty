execute as @e[type=minecraft:item_display,tag=wl.cab] if score @s wl.id = #cid wl.v run kill @s
execute as @e[type=minecraft:marker,tag=wl.cab] if score @s wl.id = #cid wl.v run kill @s
scoreboard players set #dirty wl.v 1
