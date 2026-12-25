execute if entity @s[tag=!wl.d_power_bench,tag=!wl.d_lift,tag=!wl.d_crusher,tag=!wl.d_charger,tag=!wl.d_gas_pump] run return 0
scoreboard players set #fed wl.v 2
function wl:power/on
