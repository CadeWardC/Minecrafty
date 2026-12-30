execute positioned ^0.000 ^0.160 ^0.600 as @e[type=minecraft:item_display,tag=wl.gwg,distance=..3] if score @s wl.gid = #g wl.v run tp @s ~ ~ ~
execute positioned ^-0.200 ^0.000 ^0.760 as @e[type=minecraft:item_display,tag=wl.gw_l,distance=..3] if score @s wl.gid = #g wl.v run tp @s ~ ~ ~
execute positioned ^0.170 ^0.020 ^0.760 as @e[type=minecraft:item_display,tag=wl.gw_r,distance=..3] if score @s wl.gid = #g wl.v run tp @s ~ ~ ~
execute positioned ^ ^ ^0.5 as @e[type=minecraft:item_display,tag=wl.gwg,distance=..1.9] if score @s wl.gid = #g wl.v run data merge entity @s {start_interpolation:0,interpolation_duration:4,transformation:{left_rotation:[0.0872f,0.9962f,0f,0f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[1.35f,1.35f,1.35f]}}
playsound minecraft:block.note_block.chime block @a ~ ~ ~ .7 1.5
execute positioned ^0.000 ^0.160 ^0.600 run particle minecraft:end_rod ~ ~ ~ .3 .15 .3 .03 12
