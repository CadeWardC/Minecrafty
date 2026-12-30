execute positioned ^ ^ ^0.5 as @e[type=minecraft:item_display,tag=wl.gwh,distance=..1.9] run data merge entity @s {start_interpolation:0,interpolation_duration:3,transformation:{left_rotation:[0f,0f,0.3007f,0.9537f],scale:[0.7f,0.7f,0.7f]}}
playsound minecraft:block.anvil.use block @a ~ ~ ~ .35 1.3
execute positioned ^ ^ ^0.5 run particle minecraft:lava ~ ~.05 ~ .1 .05 .1 0 2
execute positioned ^ ^ ^0.5 run particle minecraft:electric_spark ~ ~.05 ~ .15 .08 .15 .4 9
execute positioned ^ ^ ^0.5 positioned ^-0.375 ^0.030 ^0.01 run tp @e[type=minecraft:item_display,tag=wl.gx_barrel,distance=..1] ~ ~ ~
execute positioned ^ ^ ^0.5 positioned ^-0.090 ^0.120 ^0.02 run tp @e[type=minecraft:item_display,tag=wl.gx_bolt,distance=..1] ~ ~ ~
execute positioned ^ ^ ^0.5 positioned ^0.000 ^0.000 ^0.00 run tp @e[type=minecraft:item_display,tag=wl.gx_receiver,distance=..1] ~ ~ ~
execute positioned ^ ^ ^0.5 positioned ^-0.090 ^-0.225 ^0.04 run tp @e[type=minecraft:item_display,tag=wl.gx_magazine,distance=..1] ~ ~ ~
execute positioned ^ ^ ^0.5 positioned ^0.120 ^-0.180 ^0.03 run tp @e[type=minecraft:item_display,tag=wl.gx_trigger,distance=..1] ~ ~ ~
execute positioned ^ ^ ^0.5 positioned ^0.375 ^-0.015 ^0.05 run tp @e[type=minecraft:item_display,tag=wl.gx_stock,distance=..1] ~ ~ ~
execute positioned ^ ^ ^0.5 positioned ^-0.225 ^-0.075 ^0.06 run tp @e[type=minecraft:item_display,tag=wl.gx_extra,distance=..1] ~ ~ ~
