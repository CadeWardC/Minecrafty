scoreboard players operation #g wl.v = @s wl.gid
execute as @e[type=minecraft:item_display,tag=wl.gwx] if score @s wl.gid = #g wl.v run kill @s
