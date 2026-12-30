execute if entity @s[tag=!wl.d_power_bench,tag=!wl.d_lift,tag=!wl.d_crusher,tag=!wl.d_charger,tag=!wl.d_gas_pump,tag=!wl.d_refinery,tag=!wl.d_chem,tag=!wl.d_medstation,tag=!wl.d_vault_lock,tag=!wl.d_radio,tag=!wl.d_camera,tag=!wl.d_monitor,tag=!wl.d_oil_pump,tag=!wl.d_sorter,tag=!wl.d_sorter_pro,tag=!wl.d_unloader] run return 0
scoreboard players set #fed wl.v 2
function wl:power/on
