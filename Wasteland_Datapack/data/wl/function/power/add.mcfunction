tag @s add wl.sum
execute if entity @s[tag=wl.d_generator,tag=wl.on] run return run scoreboard players add #make wl.v 100
execute if entity @s[tag=wl.d_solar,tag=wl.on] run return run scoreboard players add #make wl.v 20
execute if entity @s[tag=wl.d_bank] run return run function wl:power/add_bank
execute if entity @s[tag=wl.d_treadmill,tag=wl.on] run return run scoreboard players add #make wl.v 40
execute if entity @s[tag=wl.d_reactor,tag=wl.on] run return run scoreboard players add #make wl.v 500
execute if entity @s[tag=wl.d_grid,tag=wl.on] run return run scoreboard players add #make wl.v 300
execute if entity @s[tag=wl.d_fusebox] run return run function wl:power/add_box
execute if entity @s[tag=wl.d_oil_pump] unless score @s wl.mode matches 1 run return 0
execute if entity @s[tag=wl.d_lamp] run scoreboard players add #use wl.v 5
execute if entity @s[tag=wl.d_spotlight] run scoreboard players add #use wl.v 15
execute if entity @s[tag=wl.d_fence] run scoreboard players add #use wl.v 2
execute if entity @s[tag=wl.d_gate] run scoreboard players add #use wl.v 1
execute if entity @s[tag=wl.d_alarm] run scoreboard players add #use wl.v 3
execute if entity @s[tag=wl.d_power_bench] run scoreboard players add #use wl.v 20
execute if entity @s[tag=wl.d_lift] run scoreboard players add #use wl.v 15
execute if entity @s[tag=wl.d_crusher] run scoreboard players add #use wl.v 30
execute if entity @s[tag=wl.d_charger] run scoreboard players add #use wl.v 30
execute if entity @s[tag=wl.d_gas_pump] run scoreboard players add #use wl.v 10
execute if entity @s[tag=wl.d_refinery] run scoreboard players add #use wl.v 40
execute if entity @s[tag=wl.d_chem] run scoreboard players add #use wl.v 25
execute if entity @s[tag=wl.d_medstation] run scoreboard players add #use wl.v 15
execute if entity @s[tag=wl.d_vault_lock] run scoreboard players add #use wl.v 40
execute if entity @s[tag=wl.d_radio] run scoreboard players add #use wl.v 10
execute if entity @s[tag=wl.d_camera] run scoreboard players add #use wl.v 2
execute if entity @s[tag=wl.d_monitor] run scoreboard players add #use wl.v 5
execute if entity @s[tag=wl.d_oil_pump] run scoreboard players add #use wl.v 40
execute if entity @s[tag=wl.d_sorter] run scoreboard players add #use wl.v 10
execute if entity @s[tag=wl.d_sorter_pro] run scoreboard players add #use wl.v 20
execute if entity @s[tag=wl.d_unloader] run scoreboard players add #use wl.v 10
execute if entity @s[tag=wl.d_turret] run scoreboard players add #use wl.v 20
execute if entity @s[tag=wl.d_lamp] run return run scoreboard players add #light wl.v 5
execute if entity @s[tag=wl.d_spotlight] run return run scoreboard players add #guard wl.v 15
execute if entity @s[tag=wl.d_fence] run return run scoreboard players add #guard wl.v 2
execute if entity @s[tag=wl.d_gate] run return run scoreboard players add #guard wl.v 1
execute if entity @s[tag=wl.d_alarm] run return run scoreboard players add #guard wl.v 3
execute if entity @s[tag=wl.d_power_bench] run return run scoreboard players add #work wl.v 20
execute if entity @s[tag=wl.d_lift] run return run scoreboard players add #work wl.v 15
execute if entity @s[tag=wl.d_crusher] run return run scoreboard players add #work wl.v 30
execute if entity @s[tag=wl.d_charger] run return run scoreboard players add #work wl.v 30
execute if entity @s[tag=wl.d_gas_pump] run return run scoreboard players add #work wl.v 10
execute if entity @s[tag=wl.d_refinery] run return run scoreboard players add #work wl.v 40
execute if entity @s[tag=wl.d_chem] run return run scoreboard players add #work wl.v 25
execute if entity @s[tag=wl.d_medstation] run return run scoreboard players add #work wl.v 15
execute if entity @s[tag=wl.d_vault_lock] run return run scoreboard players add #work wl.v 40
execute if entity @s[tag=wl.d_radio] run return run scoreboard players add #work wl.v 10
execute if entity @s[tag=wl.d_camera] run return run scoreboard players add #work wl.v 2
execute if entity @s[tag=wl.d_monitor] run return run scoreboard players add #work wl.v 5
execute if entity @s[tag=wl.d_oil_pump] run return run scoreboard players add #work wl.v 40
execute if entity @s[tag=wl.d_sorter] run return run scoreboard players add #work wl.v 10
execute if entity @s[tag=wl.d_sorter_pro] run return run scoreboard players add #work wl.v 20
execute if entity @s[tag=wl.d_unloader] run return run scoreboard players add #work wl.v 10
execute if entity @s[tag=wl.d_turret] run return run scoreboard players add #guard wl.v 20
