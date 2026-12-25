execute if entity @s[tag=wl.d_gas_pump] run return run title @a[tag=wl.who] actionbar {"text": "It is bolted to the ground", "color": "yellow"}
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
