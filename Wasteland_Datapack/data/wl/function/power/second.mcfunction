execute unless score #m wl.v matches 1.. run return 0
scoreboard players add #beat wl.v 1
execute if score #beat wl.v matches 10.. run scoreboard players set #beat wl.v 0
execute as @e[type=minecraft:item_display,tag=wl.m,tag=wl.d_generator,tag=wl.on] at @s run function wl:power/run
execute as @e[type=minecraft:item_display,tag=wl.m,tag=wl.d_treadmill,tag=wl.on] at @s run function wl:power/wear
execute as @e[type=minecraft:item_display,tag=wl.m,tag=wl.d_lift,tag=wl.on] at @s run function wl:power/lift
execute as @e[type=minecraft:item_display,tag=wl.m,tag=wl.d_crusher,tag=wl.on] if score @s wl.many matches 1.. at @s run function wl:power/crush
execute as @e[type=minecraft:item_display,tag=wl.m,tag=wl.d_refinery,tag=wl.on] if score @s wl.many matches 1.. at @s run function wl:power/refine
execute as @e[type=minecraft:item_display,tag=wl.m,tag=wl.d_medstation,tag=wl.on] at @s run function wl:power/heal
execute as @e[type=minecraft:item_display,tag=wl.m,tag=wl.d_charger,tag=wl.on] at @s run function wl:power/charge
execute as @e[type=minecraft:item_display,tag=wl.m,tag=wl.d_gas_pump,tag=wl.on] at @s run function wl:power/serve
execute as @e[type=minecraft:item_display,tag=wl.m,tag=wl.d_reactor,tag=wl.on] at @s run function wl:reactor/run
tag @e[type=minecraft:item_display,tag=wl.jack,tag=wl.going] remove wl.going
execute as @e[type=minecraft:item_display,tag=wl.m,tag=wl.d_oil_pump,tag=wl.on] at @s run function wl:oil/run
execute as @e[type=minecraft:item_display,tag=wl.m,tag=wl.d_vault_lock,tag=wl.on] unless score @s wl.mode matches 1 at @s run function wl:bunker/vault
execute as @e[type=minecraft:item_display,tag=wl.m,tag=wl.d_grid,tag=wl.on] at @s run function wl:grid/lights
execute if score #beat wl.v matches 0 run function wl:power/alarms
execute if score #beat wl.v matches 5 run function wl:power/alarms
scoreboard players set #real wl.v 1
function wl:power/solve
scoreboard players operation #odd wl.v = #beat wl.v
scoreboard players operation #odd wl.v %= #2 wl.v
execute if score #odd wl.v matches 0 run function wl:power/chew
