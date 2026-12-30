execute if score @s wl.gt matches 2 run function wl:gw/anim_90_receiver
execute if score @s wl.gt matches 3 run execute positioned ^0 ^0 ^0.50 run tp @e[type=minecraft:item_display,tag=wl.gx_receiver,distance=..3] ~ ~ ~
execute if score @s wl.gt matches 8 run function wl:gw/anim_90_receiver_in
execute if score @s wl.gt matches 8 run function wl:gw/anim_90_barrel
execute if score @s wl.gt matches 9 run execute positioned ^-0.5 ^0.04 ^0.51 run tp @e[type=minecraft:item_display,tag=wl.gx_barrel,distance=..3] ~ ~ ~
execute if score @s wl.gt matches 14 run function wl:gw/anim_90_barrel_in
execute if score @s wl.gt matches 14 run function wl:gw/anim_90_bolt
execute if score @s wl.gt matches 15 run execute positioned ^-0.12 ^0.16 ^0.52 run tp @e[type=minecraft:item_display,tag=wl.gx_bolt,distance=..3] ~ ~ ~
execute if score @s wl.gt matches 20 run function wl:gw/anim_90_bolt_in
execute if score @s wl.gt matches 20 run function wl:gw/anim_90_trigger
execute if score @s wl.gt matches 21 run execute positioned ^0.16 ^-0.24 ^0.53 run tp @e[type=minecraft:item_display,tag=wl.gx_trigger,distance=..3] ~ ~ ~
execute if score @s wl.gt matches 26 run function wl:gw/anim_90_trigger_in
execute if score @s wl.gt matches 26 run function wl:gw/anim_90_magazine
execute if score @s wl.gt matches 27 run execute positioned ^-0.12 ^-0.3 ^0.54 run tp @e[type=minecraft:item_display,tag=wl.gx_magazine,distance=..3] ~ ~ ~
execute if score @s wl.gt matches 32 run function wl:gw/anim_90_magazine_in
execute if score @s wl.gt matches 32 run function wl:gw/anim_90_stock
execute if score @s wl.gt matches 33 run execute positioned ^0.5 ^-0.02 ^0.55 run tp @e[type=minecraft:item_display,tag=wl.gx_stock,distance=..3] ~ ~ ~
execute if score @s wl.gt matches 38 run function wl:gw/anim_90_stock_in
execute if score @s wl.gt matches 38 run function wl:gw/anim_90_extra
execute if score @s wl.gt matches 39 run execute positioned ^-0.3 ^-0.1 ^0.56 run tp @e[type=minecraft:item_display,tag=wl.gx_extra,distance=..3] ~ ~ ~
execute if score @s wl.gt matches 44 run function wl:gw/anim_90_extra_in
execute if score @s wl.gt matches 42 run function wl:gw/anim_90_hammer
execute if score @s wl.gt matches 45 run function wl:gw/swing
execute if score @s wl.gt matches 47 run function wl:gw/hit_0
execute if score @s wl.gt matches 51 run function wl:gw/swing
execute if score @s wl.gt matches 53 run function wl:gw/hit_1
execute if score @s wl.gt matches 57 run function wl:gw/swing
execute if score @s wl.gt matches 59 run function wl:gw/hit_2
execute if score @s wl.gt matches 62 run function wl:gw/anim_90_gun
execute if score @s wl.gt matches 63 run execute positioned ^ ^ ^0.5 as @e[type=minecraft:item_display,tag=wl.gwg,distance=..1.9] run data merge entity @s {start_interpolation:0,interpolation_duration:5,transformation:{left_rotation:[0f,0f,0.0000f,1.0000f],scale:[1.3f,1.3f,1.3f]}}
execute if score @s wl.gt matches 68..83 run execute positioned ^ ^ ^0.5 as @e[type=minecraft:item_display,tag=wl.gwg,distance=..1.9] at @s run tp @s ~ ~ ~ ~22.5 ~
execute if score @s wl.gt matches 87 run function wl:gw/fly
execute if score @s wl.gt matches 92.. run function wl:gw/done
