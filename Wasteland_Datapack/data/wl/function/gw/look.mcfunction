scoreboard players set #k_barrel wl.v 0
scoreboard players set #n_barrel wl.v 0
execute positioned ^-1.5 ^0.5 ^0.05 if items entity @e[type=minecraft:item_display,tag=wl.gs_barrel,distance=..0.3,limit=1] contents *[minecraft:custom_data~{wl:"barrel"}] run scoreboard players set #k_barrel wl.v 1
execute positioned ^-1.5 ^0.5 ^0.05 if items entity @e[type=minecraft:item_display,tag=wl.gs_barrel,distance=..0.3,limit=1] contents *[minecraft:custom_data~{wl:"rifled_barrel"}] run scoreboard players set #k_barrel wl.v 2
execute positioned ^-1.5 ^0.5 ^0.05 store result score #n_barrel wl.v if items entity @e[type=minecraft:item_display,tag=wl.gs_barrel,distance=..0.3,limit=1] contents *
scoreboard players set #k_bolt wl.v 0
scoreboard players set #n_bolt wl.v 0
execute positioned ^-0.5 ^0.5 ^0.05 if items entity @e[type=minecraft:item_display,tag=wl.gs_bolt,distance=..0.3,limit=1] contents *[minecraft:custom_data~{wl:"bolt"}] run scoreboard players set #k_bolt wl.v 1
execute positioned ^-0.5 ^0.5 ^0.05 store result score #n_bolt wl.v if items entity @e[type=minecraft:item_display,tag=wl.gs_bolt,distance=..0.3,limit=1] contents *
scoreboard players set #k_receiver wl.v 0
scoreboard players set #n_receiver wl.v 0
execute positioned ^0.5 ^0.5 ^0.05 if items entity @e[type=minecraft:item_display,tag=wl.gs_receiver,distance=..0.3,limit=1] contents *[minecraft:custom_data~{wl:"receiver"}] run scoreboard players set #k_receiver wl.v 1
execute positioned ^0.5 ^0.5 ^0.05 store result score #n_receiver wl.v if items entity @e[type=minecraft:item_display,tag=wl.gs_receiver,distance=..0.3,limit=1] contents *
scoreboard players set #k_magazine wl.v 0
scoreboard players set #n_magazine wl.v 0
execute positioned ^-0.5 ^-0.5 ^0.05 if items entity @e[type=minecraft:item_display,tag=wl.gs_magazine,distance=..0.3,limit=1] contents *[minecraft:custom_data~{wl:"magazine"}] run scoreboard players set #k_magazine wl.v 1
execute positioned ^-0.5 ^-0.5 ^0.05 store result score #n_magazine wl.v if items entity @e[type=minecraft:item_display,tag=wl.gs_magazine,distance=..0.3,limit=1] contents *
scoreboard players set #k_trigger wl.v 0
scoreboard players set #n_trigger wl.v 0
execute positioned ^0.5 ^-0.5 ^0.05 if items entity @e[type=minecraft:item_display,tag=wl.gs_trigger,distance=..0.3,limit=1] contents *[minecraft:custom_data~{wl:"trigger"}] run scoreboard players set #k_trigger wl.v 1
execute positioned ^0.5 ^-0.5 ^0.05 store result score #n_trigger wl.v if items entity @e[type=minecraft:item_display,tag=wl.gs_trigger,distance=..0.3,limit=1] contents *
scoreboard players set #k_stock wl.v 0
scoreboard players set #n_stock wl.v 0
execute positioned ^1.5 ^0.5 ^0.05 if items entity @e[type=minecraft:item_display,tag=wl.gs_stock,distance=..0.3,limit=1] contents *[minecraft:custom_data~{wl:"stock"}] run scoreboard players set #k_stock wl.v 1
execute positioned ^1.5 ^0.5 ^0.05 store result score #n_stock wl.v if items entity @e[type=minecraft:item_display,tag=wl.gs_stock,distance=..0.3,limit=1] contents *
scoreboard players set #k_extra wl.v 0
scoreboard players set #n_extra wl.v 0
execute positioned ^-1.5 ^-0.5 ^0.05 if items entity @e[type=minecraft:item_display,tag=wl.gs_extra,distance=..0.3,limit=1] contents *[minecraft:custom_data~{wl:"steel"}] run scoreboard players set #k_extra wl.v 1
execute positioned ^-1.5 ^-0.5 ^0.05 if items entity @e[type=minecraft:item_display,tag=wl.gs_extra,distance=..0.3,limit=1] contents *[minecraft:custom_data~{wl:"scrap"}] run scoreboard players set #k_extra wl.v 2
execute positioned ^-1.5 ^-0.5 ^0.05 store result score #n_extra wl.v if items entity @e[type=minecraft:item_display,tag=wl.gs_extra,distance=..0.3,limit=1] contents *
scoreboard players set #r wl.v -1
execute if score @s wl.want matches 0.. run scoreboard players set #r wl.v -2
execute if score @s wl.want matches 0.. run scoreboard players operation #r wl.v -= @s wl.want
execute if score #k_barrel wl.v matches 1 if score #k_bolt wl.v matches 0 if score #k_receiver wl.v matches 1 if score #k_magazine wl.v matches 1 if score #k_trigger wl.v matches 1 if score #k_stock wl.v matches 0 if score #k_extra wl.v matches 0 run function wl:ui/gun_bench/fits_84
execute if score #k_barrel wl.v matches 1 if score #k_bolt wl.v matches 0 if score #k_receiver wl.v matches 1 if score #k_magazine wl.v matches 0 if score #k_trigger wl.v matches 1 if score #k_stock wl.v matches 0 if score #k_extra wl.v matches 1 run function wl:ui/gun_bench/fits_85
execute if score #k_barrel wl.v matches 1 if score #k_bolt wl.v matches 0 if score #k_receiver wl.v matches 1 if score #k_magazine wl.v matches 1 if score #k_trigger wl.v matches 1 if score #k_stock wl.v matches 0 if score #k_extra wl.v matches 2 run function wl:ui/gun_bench/fits_86
execute if score #k_barrel wl.v matches 1 if score #k_bolt wl.v matches 0 if score #k_receiver wl.v matches 1 if score #k_magazine wl.v matches 0 if score #k_trigger wl.v matches 1 if score #k_stock wl.v matches 1 if score #k_extra wl.v matches 0 run function wl:ui/gun_bench/fits_87
execute if score #k_barrel wl.v matches 1 if score #k_bolt wl.v matches 1 if score #k_receiver wl.v matches 1 if score #k_magazine wl.v matches 1 if score #k_trigger wl.v matches 1 if score #k_stock wl.v matches 1 if score #k_extra wl.v matches 0 run function wl:ui/gun_bench/fits_88
execute if score #k_barrel wl.v matches 2 if score #k_bolt wl.v matches 1 if score #k_receiver wl.v matches 1 if score #k_magazine wl.v matches 1 if score #k_trigger wl.v matches 1 if score #k_stock wl.v matches 1 if score #k_extra wl.v matches 0 run function wl:ui/gun_bench/fits_89
execute if score #k_barrel wl.v matches 2 if score #k_bolt wl.v matches 1 if score #k_receiver wl.v matches 1 if score #k_magazine wl.v matches 1 if score #k_trigger wl.v matches 1 if score #k_stock wl.v matches 1 if score #k_extra wl.v matches 1 run function wl:ui/gun_bench/fits_90
execute if score #k_barrel wl.v matches 2 if score #k_bolt wl.v matches 1 if score #k_receiver wl.v matches 1 if score #k_magazine wl.v matches 1 if score #k_trigger wl.v matches 1 if score #k_stock wl.v matches 1 if score #k_extra wl.v matches 2 run function wl:ui/gun_bench/fits_91
execute unless score @s wl.made = #r wl.v run function wl:gw/show
