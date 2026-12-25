execute as @e[type=minecraft:item_display,tag=wl.m,tag=wl.d_solar] at @s run function wl:power/sun
execute if score #dirty wl.v matches 1 run function wl:power/map
tag @e[type=minecraft:item_display,tag=wl.sum] remove wl.sum
execute as @e[type=minecraft:item_display,tag=wl.m,tag=wl.on,tag=wl.d_generator] run function wl:power/net
execute as @e[type=minecraft:item_display,tag=wl.m,tag=wl.on,tag=wl.d_solar] run function wl:power/net
execute as @e[type=minecraft:item_display,tag=wl.m,tag=wl.on,tag=wl.d_treadmill] run function wl:power/net
execute as @e[type=minecraft:item_display,tag=wl.m,tag=wl.d_bank] run function wl:power/net
# whoever is on no network with anything that makes power
execute as @e[type=minecraft:item_display,tag=wl.m,tag=wl.on,tag=!wl.sum] if entity @s[tag=!wl.d_generator,tag=!wl.d_solar,tag=!wl.d_treadmill,tag=!wl.d_switch,tag=!wl.d_pole,tag=!wl.d_tripwire,tag=!wl.d_motion] run function wl:power/off
