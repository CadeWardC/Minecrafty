execute unless entity @s[tag=wl.on] run return 0
execute if entity @s[tag=wl.d_turret] at @s run function wl:power/turret_off
execute if entity @s[tag=wl.d_gas_pump] at @s if entity @e[type=minecraft:item_display,tag=wl.m,tag=wl.d_grid,tag=wl.on,distance=..100] run return 0
tag @s remove wl.on
execute if entity @s[tag=wl.d_lamp] at @s run setblock ~ ~ ~ minecraft:waxed_copper_bulb[lit=false]
execute if entity @s[tag=wl.d_lamp] run data modify entity @s brightness set value {sky:15,block:6}
execute if entity @s[tag=wl.d_spotlight] at @s run setblock ~ ~ ~ minecraft:waxed_copper_bulb[lit=false]
execute if entity @s[tag=wl.d_spotlight] run data modify entity @s brightness set value {sky:15,block:6}
execute if entity @s[tag=wl.d_generator] run function wl:dev/look_generator
execute if entity @s[tag=wl.d_solar] run function wl:dev/look_solar
execute if entity @s[tag=wl.d_bank] run function wl:dev/look_bank
execute if entity @s[tag=wl.d_pole] run function wl:dev/look_pole
execute if entity @s[tag=wl.d_switch] run function wl:dev/look_switch
execute if entity @s[tag=wl.d_lamp] run function wl:dev/look_lamp
execute if entity @s[tag=wl.d_spotlight] run function wl:dev/look_spotlight
execute if entity @s[tag=wl.d_fence] run function wl:dev/look_fence
execute if entity @s[tag=wl.d_treadmill] run function wl:dev/look_treadmill
execute if entity @s[tag=wl.d_fusebox] run function wl:dev/look_fusebox
execute if entity @s[tag=wl.d_gate] run function wl:dev/look_gate
execute if entity @s[tag=wl.d_alarm] run function wl:dev/look_alarm
execute if entity @s[tag=wl.d_power_bench] run function wl:dev/look_power_bench
execute if entity @s[tag=wl.d_lift] run function wl:dev/look_lift
execute if entity @s[tag=wl.d_crusher] run function wl:dev/look_crusher
execute if entity @s[tag=wl.d_charger] run function wl:dev/look_charger
execute if entity @s[tag=wl.d_gas_pump] run function wl:dev/look_gas_pump
execute if entity @s[tag=wl.d_refinery] run function wl:dev/look_refinery
execute if entity @s[tag=wl.d_chem] run function wl:dev/look_chem
execute if entity @s[tag=wl.d_medstation] run function wl:dev/look_medstation
execute if entity @s[tag=wl.d_tripwire] run function wl:dev/look_tripwire
execute if entity @s[tag=wl.d_motion] run function wl:dev/look_motion
execute if entity @s[tag=wl.d_vault_lock] run function wl:dev/look_vault_lock
execute if entity @s[tag=wl.d_reactor] run function wl:dev/look_reactor
execute if entity @s[tag=wl.d_grid] run function wl:dev/look_grid
execute if entity @s[tag=wl.d_radio] run function wl:dev/look_radio
execute if entity @s[tag=wl.d_camera] run function wl:dev/look_camera
execute if entity @s[tag=wl.d_monitor] run function wl:dev/look_monitor
execute if entity @s[tag=wl.d_oil_pump] run function wl:dev/look_oil_pump
execute if entity @s[tag=wl.d_altar] run function wl:dev/look_altar
execute if entity @s[tag=wl.d_conveyor] run function wl:dev/look_conveyor
execute if entity @s[tag=wl.d_elevator] run function wl:dev/look_elevator
execute if entity @s[tag=wl.d_sorter] run function wl:dev/look_sorter
execute if entity @s[tag=wl.d_sorter_pro] run function wl:dev/look_sorter_pro
execute if entity @s[tag=wl.d_unloader] run function wl:dev/look_unloader
execute if entity @s[tag=wl.d_keypad] run function wl:dev/look_keypad
