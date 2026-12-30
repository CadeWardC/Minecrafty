execute if score @s wl.gt matches 1 run function wl:gw/hands
execute if score @s wl.gt matches 2 run function wl:gw/hands_up
execute if score @s wl.gt matches 6 run execute positioned ^0.600 ^0.440 ^0.260 as @e[type=minecraft:item_display,tag=wl.gw_r,distance=..3] if score @s wl.gid = #g wl.v run tp @s ~ ~ ~
execute if score @s wl.gt matches 10 run function wl:gw/anim_91_receiver
execute if score @s wl.gt matches 11 run execute positioned ^0.000 ^0.200 ^0.500 as @e[type=minecraft:item_display,tag=wl.gx_receiver,distance=..3] if score @s wl.gid = #g wl.v run tp @s ~ ~ ~
execute if score @s wl.gt matches 11 run execute positioned ^0.100 ^0.140 ^0.640 as @e[type=minecraft:item_display,tag=wl.gw_r,distance=..3] if score @s wl.gid = #g wl.v run tp @s ~ ~ ~
execute if score @s wl.gt matches 15 run execute positioned ^0.000 ^0.000 ^0.500 as @e[type=minecraft:item_display,tag=wl.gx_receiver,distance=..3] if score @s wl.gid = #g wl.v run tp @s ~ ~ ~
execute if score @s wl.gt matches 15 run execute positioned ^0.100 ^-0.060 ^0.640 as @e[type=minecraft:item_display,tag=wl.gw_r,distance=..3] if score @s wl.gid = #g wl.v run tp @s ~ ~ ~
execute if score @s wl.gt matches 15 run execute positioned ^ ^ ^0.5 as @e[type=minecraft:item_display,tag=wl.gw_r,distance=..3] if score @s wl.gid = #g wl.v run data merge entity @s {start_interpolation:0,interpolation_duration:4,transformation:{left_rotation:[0.2860f,0.1988f,-0.0608f,0.9354f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[0.8f,0.8f,0.8f]}}
execute if score @s wl.gt matches 15 run execute positioned ^-0.200 ^-0.160 ^0.660 as @e[type=minecraft:item_display,tag=wl.gw_l,distance=..3] if score @s wl.gid = #g wl.v run tp @s ~ ~ ~
execute if score @s wl.gt matches 19 run function wl:gw/anim_91_receiver_in
execute if score @s wl.gt matches 19 run execute positioned ^-1.400 ^0.440 ^0.260 as @e[type=minecraft:item_display,tag=wl.gw_r,distance=..3] if score @s wl.gid = #g wl.v run tp @s ~ ~ ~
execute if score @s wl.gt matches 23 run function wl:gw/anim_91_barrel
execute if score @s wl.gt matches 24 run execute positioned ^-0.640 ^0.076 ^0.520 as @e[type=minecraft:item_display,tag=wl.gx_barrel,distance=..3] if score @s wl.gid = #g wl.v run tp @s ~ ~ ~
execute if score @s wl.gt matches 24 run execute positioned ^-0.540 ^0.016 ^0.640 as @e[type=minecraft:item_display,tag=wl.gw_r,distance=..3] if score @s wl.gid = #g wl.v run tp @s ~ ~ ~
execute if score @s wl.gt matches 24 run execute positioned ^ ^ ^0.5 as @e[type=minecraft:item_display,tag=wl.gx_barrel,distance=..3] if score @s wl.gid = #g wl.v run data merge entity @s {start_interpolation:0,interpolation_duration:4,transformation:{left_rotation:[0f,0f,-0.3827f,0.9239f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[0.56f,0.56f,0.56f]}}
execute if score @s wl.gt matches 28 run execute positioned ^-0.420 ^0.050 ^0.512 as @e[type=minecraft:item_display,tag=wl.gx_barrel,distance=..3] if score @s wl.gid = #g wl.v run tp @s ~ ~ ~
execute if score @s wl.gt matches 28 run execute positioned ^-0.320 ^-0.010 ^0.640 as @e[type=minecraft:item_display,tag=wl.gw_r,distance=..3] if score @s wl.gid = #g wl.v run tp @s ~ ~ ~
execute if score @s wl.gt matches 28 run execute positioned ^ ^ ^0.5 as @e[type=minecraft:item_display,tag=wl.gw_r,distance=..3] if score @s wl.gid = #g wl.v run data merge entity @s {start_interpolation:0,interpolation_duration:4,transformation:{left_rotation:[0.2860f,0.1988f,-0.0608f,0.9354f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[0.8f,0.8f,0.8f]}}
execute if score @s wl.gt matches 32 run function wl:gw/anim_91_barrel_in
execute if score @s wl.gt matches 32 run execute positioned ^-0.400 ^0.440 ^0.260 as @e[type=minecraft:item_display,tag=wl.gw_r,distance=..3] if score @s wl.gid = #g wl.v run tp @s ~ ~ ~
execute if score @s wl.gt matches 36 run function wl:gw/anim_91_bolt
execute if score @s wl.gt matches 37 run execute positioned ^-0.162 ^0.350 ^0.540 as @e[type=minecraft:item_display,tag=wl.gx_bolt,distance=..3] if score @s wl.gid = #g wl.v run tp @s ~ ~ ~
execute if score @s wl.gt matches 37 run execute positioned ^-0.062 ^0.290 ^0.640 as @e[type=minecraft:item_display,tag=wl.gw_r,distance=..3] if score @s wl.gid = #g wl.v run tp @s ~ ~ ~
execute if score @s wl.gt matches 41 run execute positioned ^-0.060 ^0.130 ^0.524 as @e[type=minecraft:item_display,tag=wl.gx_bolt,distance=..3] if score @s wl.gid = #g wl.v run tp @s ~ ~ ~
execute if score @s wl.gt matches 41 run execute positioned ^0.040 ^0.070 ^0.640 as @e[type=minecraft:item_display,tag=wl.gw_r,distance=..3] if score @s wl.gid = #g wl.v run tp @s ~ ~ ~
execute if score @s wl.gt matches 41 run execute positioned ^ ^ ^0.5 as @e[type=minecraft:item_display,tag=wl.gw_r,distance=..3] if score @s wl.gid = #g wl.v run data merge entity @s {start_interpolation:0,interpolation_duration:4,transformation:{left_rotation:[0.2860f,0.1988f,-0.0608f,0.9354f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[0.8f,0.8f,0.8f]}}
execute if score @s wl.gt matches 45 run function wl:gw/anim_91_bolt_in
execute if score @s wl.gt matches 45 run execute positioned ^0.600 ^-0.560 ^0.260 as @e[type=minecraft:item_display,tag=wl.gw_r,distance=..3] if score @s wl.gid = #g wl.v run tp @s ~ ~ ~
execute if score @s wl.gt matches 49 run function wl:gw/anim_91_trigger
execute if score @s wl.gt matches 50 run execute positioned ^0.273 ^-0.420 ^0.560 as @e[type=minecraft:item_display,tag=wl.gx_trigger,distance=..3] if score @s wl.gid = #g wl.v run tp @s ~ ~ ~
execute if score @s wl.gt matches 50 run execute positioned ^0.373 ^-0.480 ^0.640 as @e[type=minecraft:item_display,tag=wl.gw_r,distance=..3] if score @s wl.gid = #g wl.v run tp @s ~ ~ ~
execute if score @s wl.gt matches 54 run execute positioned ^0.130 ^-0.200 ^0.536 as @e[type=minecraft:item_display,tag=wl.gx_trigger,distance=..3] if score @s wl.gid = #g wl.v run tp @s ~ ~ ~
execute if score @s wl.gt matches 54 run execute positioned ^0.230 ^-0.260 ^0.640 as @e[type=minecraft:item_display,tag=wl.gw_r,distance=..3] if score @s wl.gid = #g wl.v run tp @s ~ ~ ~
execute if score @s wl.gt matches 54 run execute positioned ^ ^ ^0.5 as @e[type=minecraft:item_display,tag=wl.gw_r,distance=..3] if score @s wl.gid = #g wl.v run data merge entity @s {start_interpolation:0,interpolation_duration:4,transformation:{left_rotation:[0.2860f,0.1988f,-0.0608f,0.9354f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[0.8f,0.8f,0.8f]}}
execute if score @s wl.gt matches 58 run function wl:gw/anim_91_trigger_in
execute if score @s wl.gt matches 58 run execute positioned ^-0.400 ^-0.560 ^0.260 as @e[type=minecraft:item_display,tag=wl.gw_r,distance=..3] if score @s wl.gid = #g wl.v run tp @s ~ ~ ~
execute if score @s wl.gt matches 62 run function wl:gw/anim_91_magazine
execute if score @s wl.gt matches 63 run execute positioned ^-0.188 ^-0.470 ^0.580 as @e[type=minecraft:item_display,tag=wl.gx_magazine,distance=..3] if score @s wl.gid = #g wl.v run tp @s ~ ~ ~
execute if score @s wl.gt matches 63 run execute positioned ^-0.088 ^-0.530 ^0.640 as @e[type=minecraft:item_display,tag=wl.gw_r,distance=..3] if score @s wl.gid = #g wl.v run tp @s ~ ~ ~
execute if score @s wl.gt matches 67 run execute positioned ^-0.100 ^-0.250 ^0.548 as @e[type=minecraft:item_display,tag=wl.gx_magazine,distance=..3] if score @s wl.gid = #g wl.v run tp @s ~ ~ ~
execute if score @s wl.gt matches 67 run execute positioned ^0.000 ^-0.310 ^0.640 as @e[type=minecraft:item_display,tag=wl.gw_r,distance=..3] if score @s wl.gid = #g wl.v run tp @s ~ ~ ~
execute if score @s wl.gt matches 67 run execute positioned ^ ^ ^0.5 as @e[type=minecraft:item_display,tag=wl.gw_r,distance=..3] if score @s wl.gid = #g wl.v run data merge entity @s {start_interpolation:0,interpolation_duration:4,transformation:{left_rotation:[0.2860f,0.1988f,-0.0608f,0.9354f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[0.8f,0.8f,0.8f]}}
execute if score @s wl.gt matches 71 run function wl:gw/anim_91_magazine_in
execute if score @s wl.gt matches 71 run execute positioned ^1.600 ^0.440 ^0.260 as @e[type=minecraft:item_display,tag=wl.gw_r,distance=..3] if score @s wl.gid = #g wl.v run tp @s ~ ~ ~
execute if score @s wl.gt matches 75 run function wl:gw/anim_91_stock
execute if score @s wl.gt matches 76 run execute positioned ^0.640 ^-0.046 ^0.600 as @e[type=minecraft:item_display,tag=wl.gx_stock,distance=..3] if score @s wl.gid = #g wl.v run tp @s ~ ~ ~
execute if score @s wl.gt matches 76 run execute positioned ^0.740 ^-0.106 ^0.640 as @e[type=minecraft:item_display,tag=wl.gw_r,distance=..3] if score @s wl.gid = #g wl.v run tp @s ~ ~ ~
execute if score @s wl.gt matches 80 run execute positioned ^0.420 ^-0.030 ^0.560 as @e[type=minecraft:item_display,tag=wl.gx_stock,distance=..3] if score @s wl.gid = #g wl.v run tp @s ~ ~ ~
execute if score @s wl.gt matches 80 run execute positioned ^0.520 ^-0.090 ^0.640 as @e[type=minecraft:item_display,tag=wl.gw_r,distance=..3] if score @s wl.gid = #g wl.v run tp @s ~ ~ ~
execute if score @s wl.gt matches 80 run execute positioned ^ ^ ^0.5 as @e[type=minecraft:item_display,tag=wl.gw_r,distance=..3] if score @s wl.gid = #g wl.v run data merge entity @s {start_interpolation:0,interpolation_duration:4,transformation:{left_rotation:[0.2860f,0.1988f,-0.0608f,0.9354f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[0.8f,0.8f,0.8f]}}
execute if score @s wl.gt matches 84 run function wl:gw/anim_91_stock_in
execute if score @s wl.gt matches 84 run execute positioned ^-1.400 ^-0.560 ^0.260 as @e[type=minecraft:item_display,tag=wl.gw_r,distance=..3] if score @s wl.gid = #g wl.v run tp @s ~ ~ ~
execute if score @s wl.gt matches 88 run function wl:gw/anim_91_extra
execute if score @s wl.gt matches 89 run execute positioned ^-0.460 ^-0.134 ^0.620 as @e[type=minecraft:item_display,tag=wl.gx_extra,distance=..3] if score @s wl.gid = #g wl.v run tp @s ~ ~ ~
execute if score @s wl.gt matches 89 run execute positioned ^-0.360 ^-0.194 ^0.640 as @e[type=minecraft:item_display,tag=wl.gw_r,distance=..3] if score @s wl.gid = #g wl.v run tp @s ~ ~ ~
execute if score @s wl.gt matches 93 run execute positioned ^-0.240 ^-0.070 ^0.572 as @e[type=minecraft:item_display,tag=wl.gx_extra,distance=..3] if score @s wl.gid = #g wl.v run tp @s ~ ~ ~
execute if score @s wl.gt matches 93 run execute positioned ^-0.140 ^-0.130 ^0.640 as @e[type=minecraft:item_display,tag=wl.gw_r,distance=..3] if score @s wl.gid = #g wl.v run tp @s ~ ~ ~
execute if score @s wl.gt matches 93 run execute positioned ^ ^ ^0.5 as @e[type=minecraft:item_display,tag=wl.gw_r,distance=..3] if score @s wl.gid = #g wl.v run data merge entity @s {start_interpolation:0,interpolation_duration:4,transformation:{left_rotation:[0.2860f,0.1988f,-0.0608f,0.9354f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[0.8f,0.8f,0.8f]}}
execute if score @s wl.gt matches 97 run function wl:gw/anim_91_extra_in
execute if score @s wl.gt matches 97 run execute positioned ^0.170 ^-0.140 ^0.660 as @e[type=minecraft:item_display,tag=wl.gw_r,distance=..3] if score @s wl.gid = #g wl.v run tp @s ~ ~ ~
execute if score @s wl.gt matches 101 run function wl:gw/anim_91_gun
execute if score @s wl.gt matches 105 run function wl:gw/rack
execute if score @s wl.gt matches 110 run function wl:gw/shut
execute if score @s wl.gt matches 114 run function wl:gw/raise
execute if score @s wl.gt matches 128 run function wl:gw/fly
execute if score @s wl.gt matches 133.. run function wl:gw/done
