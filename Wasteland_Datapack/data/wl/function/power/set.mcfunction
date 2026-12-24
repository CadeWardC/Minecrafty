execute if entity @s[tag=wl.d_bank] run return run function wl:power/set_bank
execute if entity @s[tag=!wl.d_turret,tag=!wl.d_lamp,tag=!wl.d_spotlight,tag=!wl.d_fence] run return 0
execute if score #live wl.v matches 1 run return run function wl:power/on
function wl:power/off
