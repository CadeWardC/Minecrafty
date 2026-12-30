execute if score @s wl.bt = #beat wl.v run return 0
execute if entity @s[gamemode=spectator] run return 0
execute align xyz positioned ~.5 ~.5 ~.5 rotated as @e[type=minecraft:item_display,tag=wl.d_conveyor,distance=..0.1,limit=1] positioned as @s run return run function wl:belt/ride
execute align xyz positioned ~.5 ~.5 ~.5 rotated as @e[type=minecraft:item_display,tag=wl.d_elevator,distance=..0.1,limit=1] positioned as @s run function wl:belt/lift
