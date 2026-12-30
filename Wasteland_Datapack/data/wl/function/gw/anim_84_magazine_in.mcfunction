execute as @a[distance=..12] if score @s wl.gid = #g wl.v run swing @s mainhand
execute positioned ^ ^ ^0.5 as @e[type=minecraft:item_display,tag=wl.gw_r,distance=..3] if score @s wl.gid = #g wl.v run data merge entity @s {start_interpolation:0,interpolation_duration:4,transformation:{left_rotation:[0.4288f,0.1869f,-0.0911f,0.8792f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[0.8f,0.8f,0.8f]}}
playsound minecraft:item.armor.equip_iron block @a ~ ~ ~ .8 1.24
playsound minecraft:block.iron_trapdoor.close block @a ~ ~ ~ .35 1.68
execute positioned ^-0.100 ^-0.250 ^0.550 run particle minecraft:crit ~ ~ ~ .05 .05 .05 .15 5
