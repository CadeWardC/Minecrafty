execute if score @s wl.gt matches 2 run function wl:gw/anim_86_receiver
execute if score @s wl.gt matches 3 run execute positioned ^0 ^0 ^0.50 run tp @e[type=minecraft:item_display,tag=wl.gx_receiver,distance=..3] ~ ~ ~
execute if score @s wl.gt matches 8 run function wl:gw/anim_86_receiver_in
execute if score @s wl.gt matches 8 run function wl:gw/anim_86_barrel
execute if score @s wl.gt matches 9 run execute positioned ^-0.5 ^0.04 ^0.51 run tp @e[type=minecraft:item_display,tag=wl.gx_barrel,distance=..3] ~ ~ ~
execute if score @s wl.gt matches 14 run function wl:gw/anim_86_barrel_in
execute if score @s wl.gt matches 14 run function wl:gw/anim_86_trigger
execute if score @s wl.gt matches 15 run execute positioned ^0.16 ^-0.24 ^0.52 run tp @e[type=minecraft:item_display,tag=wl.gx_trigger,distance=..3] ~ ~ ~
execute if score @s wl.gt matches 20 run function wl:gw/anim_86_trigger_in
execute if score @s wl.gt matches 20 run function wl:gw/anim_86_magazine
execute if score @s wl.gt matches 21 run execute positioned ^-0.12 ^-0.3 ^0.53 run tp @e[type=minecraft:item_display,tag=wl.gx_magazine,distance=..3] ~ ~ ~
execute if score @s wl.gt matches 26 run function wl:gw/anim_86_magazine_in
execute if score @s wl.gt matches 26 run function wl:gw/anim_86_extra
execute if score @s wl.gt matches 27 run execute positioned ^-0.3 ^-0.1 ^0.54 run tp @e[type=minecraft:item_display,tag=wl.gx_extra,distance=..3] ~ ~ ~
execute if score @s wl.gt matches 32 run function wl:gw/anim_86_extra_in
execute if score @s wl.gt matches 30 run function wl:gw/anim_86_hammer
execute if score @s wl.gt matches 33 run function wl:gw/swing
execute if score @s wl.gt matches 35 run function wl:gw/hit_0
execute if score @s wl.gt matches 39 run function wl:gw/swing
execute if score @s wl.gt matches 41 run function wl:gw/hit_1
execute if score @s wl.gt matches 45 run function wl:gw/swing
execute if score @s wl.gt matches 47 run function wl:gw/hit_2
execute if score @s wl.gt matches 50 run function wl:gw/anim_86_gun
execute if score @s wl.gt matches 51 run execute positioned ^ ^ ^0.5 as @e[type=minecraft:item_display,tag=wl.gwg,distance=..1.9] run data merge entity @s {start_interpolation:0,interpolation_duration:5,transformation:{left_rotation:[0f,0f,0.0000f,1.0000f],scale:[1.3f,1.3f,1.3f]}}
execute if score @s wl.gt matches 56..71 run execute positioned ^ ^ ^0.5 as @e[type=minecraft:item_display,tag=wl.gwg,distance=..1.9] at @s run tp @s ~ ~ ~ ~22.5 ~
execute if score @s wl.gt matches 75 run function wl:gw/fly
execute if score @s wl.gt matches 80.. run function wl:gw/done
