execute if entity @s[tag=wl.d_barricade_wood] unless block ~ ~ ~ minecraft:mangrove_roots run return run function wl:dev/mined_barricade_wood
execute if entity @s[tag=wl.d_barricade_steel] unless block ~ ~ ~ minecraft:waxed_copper_grate run return run function wl:dev/mined_barricade_steel
execute if entity @s[tag=wl.d_spikes] unless block ~ ~ ~ minecraft:gray_carpet run return run function wl:dev/mined_spikes
execute if entity @s[tag=wl.d_wire] unless block ~ ~ ~ minecraft:gray_carpet run return run function wl:dev/mined_wire
execute if entity @s[tag=wl.d_mine] unless block ~ ~ ~ minecraft:gray_carpet run return run function wl:dev/mined_mine
execute if entity @s[tag=wl.d_turret] unless block ~ ~ ~ minecraft:barrel run return run function wl:dev/mined_turret
execute if entity @s[tag=wl.d_generator] unless block ~ ~ ~ minecraft:waxed_exposed_copper_grate run return run function wl:dev/mined_generator
execute if entity @s[tag=wl.d_solar] unless block ~ ~ ~ minecraft:daylight_detector run return run function wl:dev/mined_solar
execute if entity @s[tag=wl.d_bank] unless block ~ ~ ~ minecraft:waxed_weathered_copper_grate run return run function wl:dev/mined_bank
execute if entity @s[tag=wl.d_pole] unless block ~ ~ ~ minecraft:waxed_lightning_rod run return run function wl:dev/mined_pole
execute if entity @s[tag=wl.d_switch] unless block ~ ~ ~ minecraft:waxed_oxidized_copper_grate run return run function wl:dev/mined_switch
execute if entity @s[tag=wl.d_lamp] unless block ~ ~ ~ minecraft:waxed_copper_bulb run return run function wl:dev/mined_lamp
execute if entity @s[tag=wl.d_spotlight] unless block ~ ~ ~ minecraft:waxed_copper_bulb run return run function wl:dev/mined_spotlight
execute if entity @s[tag=wl.d_fence] unless block ~ ~ ~ minecraft:barrier run return run function wl:dev/mined_fence
execute if entity @s[tag=wl.d_treadmill] unless block ~ ~ ~ minecraft:daylight_detector run return run function wl:dev/mined_treadmill
execute if entity @s[tag=wl.d_fusebox] unless block ~ ~ ~ minecraft:waxed_copper_grate run return run function wl:dev/mined_fusebox
execute if entity @s[tag=wl.d_gate] unless block ~ ~ ~ minecraft:barrier unless block ~ ~ ~ minecraft:light run return run function wl:dev/mined_gate
execute if entity @s[tag=wl.d_alarm] unless block ~ ~ ~ minecraft:waxed_copper_grate run return run function wl:dev/mined_alarm
execute if entity @s[tag=wl.d_power_bench] unless block ~ ~ ~ minecraft:waxed_copper_grate run return run function wl:dev/mined_power_bench
execute if entity @s[tag=wl.d_lift] unless block ~ ~ ~ minecraft:daylight_detector run return run function wl:dev/mined_lift
execute if entity @s[tag=wl.d_crusher] unless block ~ ~ ~ minecraft:waxed_copper_grate run return run function wl:dev/mined_crusher
execute if entity @s[tag=wl.d_charger] unless block ~ ~ ~ minecraft:waxed_copper_grate run return run function wl:dev/mined_charger
execute if entity @s[tag=wl.d_gas_pump] unless block ~ ~ ~ minecraft:red_concrete run return run function wl:dev/mined_gas_pump
execute if entity @s[tag=wl.d_refinery] unless block ~ ~ ~ minecraft:waxed_copper_grate run return run function wl:dev/mined_refinery
execute if entity @s[tag=wl.d_chem] unless block ~ ~ ~ minecraft:waxed_copper_grate run return run function wl:dev/mined_chem
execute if entity @s[tag=wl.d_medstation] unless block ~ ~ ~ minecraft:waxed_copper_grate run return run function wl:dev/mined_medstation
execute if entity @s[tag=wl.d_tripwire] unless block ~ ~ ~ minecraft:light[level=0] run return run function wl:dev/mined_tripwire
execute if entity @s[tag=wl.d_motion] unless block ~ ~ ~ minecraft:waxed_lightning_rod run return run function wl:dev/mined_motion
execute if entity @s[tag=wl.d_vault_lock] unless block ~ ~ ~ minecraft:bedrock run return run function wl:dev/mined_vault_lock
execute if entity @s[tag=wl.d_reactor] unless block ~ ~ ~ minecraft:waxed_copper_grate run return run function wl:dev/mined_reactor
execute if entity @s[tag=wl.d_grid] unless block ~ ~ ~ minecraft:bedrock run return run function wl:dev/mined_grid
execute if entity @s[tag=wl.d_radio] unless block ~ ~ ~ minecraft:waxed_copper_grate run return run function wl:dev/mined_radio
execute if entity @s[tag=wl.d_camera] unless block ~ ~ ~ minecraft:waxed_lightning_rod run return run function wl:dev/mined_camera
execute if entity @s[tag=wl.d_monitor] unless block ~ ~ ~ minecraft:waxed_copper_grate run return run function wl:dev/mined_monitor
execute if entity @s[tag=wl.d_oil_pump] unless block ~ ~ ~ minecraft:bedrock run return run function wl:dev/mined_oil_pump
execute if entity @s[tag=wl.d_altar] unless block ~ ~ ~ minecraft:waxed_copper_grate run return run function wl:dev/mined_altar
execute if entity @s[tag=wl.d_conveyor] unless block ~ ~ ~ minecraft:petrified_oak_slab run return run function wl:dev/mined_conveyor
execute if entity @s[tag=wl.d_elevator] unless block ~ ~ ~ minecraft:light[level=0] run return run function wl:dev/mined_elevator
execute if entity @s[tag=wl.d_keypad] unless block ~ ~ ~ minecraft:bedrock run return run function wl:dev/mined_keypad
scoreboard players remove @s[scores={wl.pw=1..}] wl.pw 1
execute if score @s wl.pw matches 1.. run return 0
execute if entity @s[tag=wl.d_spikes] run function wl:dev/spikes
execute if entity @s[tag=wl.d_wire] run function wl:dev/wire
execute if entity @s[tag=wl.d_mine] run function wl:dev/mine
execute if entity @s[tag=wl.d_turret] run function wl:dev/turret
execute if entity @s[tag=wl.d_treadmill] run function wl:dev/treadmill
execute if entity @s[tag=wl.d_fence] run function wl:dev/fence
execute if entity @s[tag=wl.d_spotlight] run function wl:dev/spotlight
