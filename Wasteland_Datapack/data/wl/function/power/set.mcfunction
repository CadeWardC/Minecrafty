execute if entity @s[tag=wl.d_bank] run return run function wl:power/set_bank
execute if entity @s[tag=!wl.d_lamp,tag=!wl.d_spotlight,tag=!wl.d_fence,tag=!wl.d_gate,tag=!wl.d_alarm,tag=!wl.d_power_bench,tag=!wl.d_lift,tag=!wl.d_crusher,tag=!wl.d_charger,tag=!wl.d_gas_pump,tag=!wl.d_refinery,tag=!wl.d_chem,tag=!wl.d_medstation,tag=!wl.d_vault_lock,tag=!wl.d_radio,tag=!wl.d_camera,tag=!wl.d_monitor,tag=!wl.d_oil_pump,tag=!wl.d_sorter,tag=!wl.d_sorter_pro,tag=!wl.d_unloader,tag=!wl.d_turret,tag=!wl.d_fusebox] run return 0
execute if score #live wl.v matches 1 run return run function wl:power/on
execute if score #fed_guard wl.v matches 1 if entity @s[tag=!wl.d_fusebox] run function wl:power/set_guard
execute if score #fed_light wl.v matches 1 if entity @s[tag=!wl.d_fusebox] run function wl:power/set_light
execute if score #fed_work wl.v matches 1 if entity @s[tag=!wl.d_fusebox] run function wl:power/set_work
execute if score #fed wl.v matches 2 run return run scoreboard players set #fed wl.v 0
function wl:power/off
