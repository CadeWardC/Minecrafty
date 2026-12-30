execute positioned ^ ^ ^0.5 as @e[type=minecraft:item_display,tag=wl.gwg,distance=..1.9] if score @s wl.gid = #g wl.v run data merge entity @s {start_interpolation:0,interpolation_duration:4,transformation:{left_rotation:[0.0000f,1.0000f,0f,0f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[0.35f,0.35f,0.35f]}}
execute positioned ^ ^ ^0.5 as @e[type=minecraft:item_display,tag=wl.gw_r,distance=..3] if score @s wl.gid = #g wl.v run data merge entity @s {start_interpolation:0,interpolation_duration:4,transformation:{left_rotation:[0.4288f,0.1869f,-0.0911f,0.8792f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[0.1f,0.1f,0.1f]}}
execute positioned ^0.600 ^-1.000 ^1.000 as @e[type=minecraft:item_display,tag=wl.gw_r,distance=..3] if score @s wl.gid = #g wl.v run tp @s ~ ~ ~
execute positioned ^ ^ ^0.5 as @e[type=minecraft:item_display,tag=wl.gw_l,distance=..3] if score @s wl.gid = #g wl.v run data merge entity @s {start_interpolation:0,interpolation_duration:4,transformation:{left_rotation:[0.4288f,-0.1869f,0.0911f,0.8792f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[0.1f,0.1f,0.1f]}}
execute positioned ^-0.600 ^-1.000 ^1.000 as @e[type=minecraft:item_display,tag=wl.gw_l,distance=..3] if score @s wl.gid = #g wl.v run tp @s ~ ~ ~
execute as @a[distance=..12] if score @s wl.gid = #g wl.v run tag @s add wl.gwto
execute positioned ^ ^ ^0.5 as @e[type=minecraft:item_display,tag=wl.gwg,distance=..1.9] if score @s wl.gid = #g wl.v at @a[tag=wl.gwto,limit=1] anchored eyes positioned ^ ^-.35 ^.4 run tp @s ~ ~ ~
tag @a[tag=wl.gwto] remove wl.gwto
playsound minecraft:entity.item.pickup block @a ~ ~ ~ .6 .8
