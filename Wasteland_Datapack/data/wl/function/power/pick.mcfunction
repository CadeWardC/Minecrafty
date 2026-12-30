execute if entity @s[tag=wl.d_gas_pump] run return run title @a[tag=wl.who] actionbar {"text": "It is bolted to the ground", "color": "yellow"}
execute if entity @s[tag=wl.d_vault_lock] run return run title @a[tag=wl.who] actionbar {"text": "It is bolted to the ground", "color": "yellow"}
execute if entity @s[tag=wl.d_grid] run return run title @a[tag=wl.who] actionbar {"text": "It is bolted to the ground", "color": "yellow"}
execute if entity @s[tag=wl.d_keypad] run return run title @a[tag=wl.who] actionbar {"text": "It is bolted to the ground", "color": "yellow"}
execute if entity @s[tag=wl.d_oil_pump] run return run title @a[tag=wl.who] actionbar {"text": "It is bolted to the ground", "color": "yellow"}
execute if entity @s[tag=wl.d_reactor,tag=wl.on] run return run title @a[tag=wl.who] actionbar {"text": "It is running. Tap it to switch it off first", "color": "red"}
setblock ~ ~ ~ minecraft:air
execute if entity @s[tag=wl.d_generator] run return run function wl:dev/mined_generator
execute if entity @s[tag=wl.d_solar] run return run function wl:dev/mined_solar
execute if entity @s[tag=wl.d_bank] run return run function wl:dev/mined_bank
execute if entity @s[tag=wl.d_pole] run return run function wl:dev/mined_pole
execute if entity @s[tag=wl.d_switch] run return run function wl:dev/mined_switch
execute if entity @s[tag=wl.d_lamp] run return run function wl:dev/mined_lamp
execute if entity @s[tag=wl.d_spotlight] run return run function wl:dev/mined_spotlight
execute if entity @s[tag=wl.d_fence] run return run function wl:dev/mined_fence
execute if entity @s[tag=wl.d_treadmill] run return run function wl:dev/mined_treadmill
execute if entity @s[tag=wl.d_fusebox] run return run function wl:dev/mined_fusebox
execute if entity @s[tag=wl.d_gate] run return run function wl:dev/mined_gate
execute if entity @s[tag=wl.d_alarm] run return run function wl:dev/mined_alarm
execute if entity @s[tag=wl.d_power_bench] run return run function wl:dev/mined_power_bench
execute if entity @s[tag=wl.d_lift] run return run function wl:dev/mined_lift
execute if entity @s[tag=wl.d_crusher] run return run function wl:dev/mined_crusher
execute if entity @s[tag=wl.d_charger] run return run function wl:dev/mined_charger
execute if entity @s[tag=wl.d_gas_pump] run return run function wl:dev/mined_gas_pump
execute if entity @s[tag=wl.d_refinery] run return run function wl:dev/mined_refinery
execute if entity @s[tag=wl.d_chem] run return run function wl:dev/mined_chem
execute if entity @s[tag=wl.d_medstation] run return run function wl:dev/mined_medstation
execute if entity @s[tag=wl.d_tripwire] run return run function wl:dev/mined_tripwire
execute if entity @s[tag=wl.d_motion] run return run function wl:dev/mined_motion
execute if entity @s[tag=wl.d_vault_lock] run return run function wl:dev/mined_vault_lock
execute if entity @s[tag=wl.d_reactor] run return run function wl:dev/mined_reactor
execute if entity @s[tag=wl.d_grid] run return run function wl:dev/mined_grid
execute if entity @s[tag=wl.d_radio] run return run function wl:dev/mined_radio
execute if entity @s[tag=wl.d_camera] run return run function wl:dev/mined_camera
execute if entity @s[tag=wl.d_monitor] run return run function wl:dev/mined_monitor
execute if entity @s[tag=wl.d_oil_pump] run return run function wl:dev/mined_oil_pump
execute if entity @s[tag=wl.d_altar] run return run function wl:dev/mined_altar
execute if entity @s[tag=wl.d_conveyor] run return run function wl:dev/mined_conveyor
execute if entity @s[tag=wl.d_elevator] run return run function wl:dev/mined_elevator
execute if entity @s[tag=wl.d_sorter] run return run function wl:dev/mined_sorter
execute if entity @s[tag=wl.d_sorter_pro] run return run function wl:dev/mined_sorter_pro
execute if entity @s[tag=wl.d_unloader] run return run function wl:dev/mined_unloader
execute if entity @s[tag=wl.d_keypad] run return run function wl:dev/mined_keypad
