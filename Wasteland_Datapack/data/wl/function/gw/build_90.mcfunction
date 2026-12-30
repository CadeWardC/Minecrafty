execute as @a[tag=wl.who,limit=1] at @s run function wl:ui/gun_bench/give_90
execute if score #lucky wl.v matches 1 run return 0
scoreboard players set @s wl.want -1
scoreboard players remove #n_barrel wl.v 2
execute if score #n_barrel wl.v matches ..0 positioned ^-1.5 ^0.5 ^0.05 run item replace entity @e[type=minecraft:item_display,tag=wl.gs_barrel,distance=..0.3,limit=1] contents with minecraft:air
execute if score #n_barrel wl.v matches 1.. positioned ^-1.5 ^0.5 ^0.05 store result entity @e[type=minecraft:item_display,tag=wl.gs_barrel,distance=..0.3,limit=1] item.count int 1 run scoreboard players get #n_barrel wl.v
scoreboard players remove #n_bolt wl.v 1
execute if score #n_bolt wl.v matches ..0 positioned ^-0.5 ^0.5 ^0.05 run item replace entity @e[type=minecraft:item_display,tag=wl.gs_bolt,distance=..0.3,limit=1] contents with minecraft:air
execute if score #n_bolt wl.v matches 1.. positioned ^-0.5 ^0.5 ^0.05 store result entity @e[type=minecraft:item_display,tag=wl.gs_bolt,distance=..0.3,limit=1] item.count int 1 run scoreboard players get #n_bolt wl.v
scoreboard players remove #n_receiver wl.v 1
execute if score #n_receiver wl.v matches ..0 positioned ^0.5 ^0.5 ^0.05 run item replace entity @e[type=minecraft:item_display,tag=wl.gs_receiver,distance=..0.3,limit=1] contents with minecraft:air
execute if score #n_receiver wl.v matches 1.. positioned ^0.5 ^0.5 ^0.05 store result entity @e[type=minecraft:item_display,tag=wl.gs_receiver,distance=..0.3,limit=1] item.count int 1 run scoreboard players get #n_receiver wl.v
scoreboard players remove #n_magazine wl.v 1
execute if score #n_magazine wl.v matches ..0 positioned ^-0.5 ^-0.5 ^0.05 run item replace entity @e[type=minecraft:item_display,tag=wl.gs_magazine,distance=..0.3,limit=1] contents with minecraft:air
execute if score #n_magazine wl.v matches 1.. positioned ^-0.5 ^-0.5 ^0.05 store result entity @e[type=minecraft:item_display,tag=wl.gs_magazine,distance=..0.3,limit=1] item.count int 1 run scoreboard players get #n_magazine wl.v
scoreboard players remove #n_trigger wl.v 1
execute if score #n_trigger wl.v matches ..0 positioned ^0.5 ^-0.5 ^0.05 run item replace entity @e[type=minecraft:item_display,tag=wl.gs_trigger,distance=..0.3,limit=1] contents with minecraft:air
execute if score #n_trigger wl.v matches 1.. positioned ^0.5 ^-0.5 ^0.05 store result entity @e[type=minecraft:item_display,tag=wl.gs_trigger,distance=..0.3,limit=1] item.count int 1 run scoreboard players get #n_trigger wl.v
scoreboard players remove #n_stock wl.v 1
execute if score #n_stock wl.v matches ..0 positioned ^1.5 ^0.5 ^0.05 run item replace entity @e[type=minecraft:item_display,tag=wl.gs_stock,distance=..0.3,limit=1] contents with minecraft:air
execute if score #n_stock wl.v matches 1.. positioned ^1.5 ^0.5 ^0.05 store result entity @e[type=minecraft:item_display,tag=wl.gs_stock,distance=..0.3,limit=1] item.count int 1 run scoreboard players get #n_stock wl.v
scoreboard players remove #n_extra wl.v 2
execute if score #n_extra wl.v matches ..0 positioned ^-1.5 ^-0.5 ^0.05 run item replace entity @e[type=minecraft:item_display,tag=wl.gs_extra,distance=..0.3,limit=1] contents with minecraft:air
execute if score #n_extra wl.v matches 1.. positioned ^-1.5 ^-0.5 ^0.05 store result entity @e[type=minecraft:item_display,tag=wl.gs_extra,distance=..0.3,limit=1] item.count int 1 run scoreboard players get #n_extra wl.v
