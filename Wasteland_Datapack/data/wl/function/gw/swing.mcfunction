execute positioned ^ ^ ^0.5 as @e[type=minecraft:item_display,tag=wl.gwh,distance=..1.9] run data merge entity @s {start_interpolation:0,interpolation_duration:2,transformation:{left_rotation:[0f,0f,-0.3420f,0.9397f],scale:[0.7f,0.7f,0.7f]}}
execute as @a[distance=..12] if score @s wl.gid = #g wl.v run swing @s mainhand
