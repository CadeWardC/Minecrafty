scoreboard players operation #g wl.v = @s wl.gid
execute positioned ^ ^ ^0.5 run kill @e[type=minecraft:item_display,tag=wl.gwx,distance=..1.9]
execute as @e[type=minecraft:item_display,tag=wl.gwg] if score @s wl.gid = #g wl.v run kill @s
