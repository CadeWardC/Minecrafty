setblock ~ ~ ~ minecraft:air
execute if entity @s[tag=wl.d_generator] run return run function wl:dev/mined_generator
execute if entity @s[tag=wl.d_solar] run return run function wl:dev/mined_solar
execute if entity @s[tag=wl.d_bank] run return run function wl:dev/mined_bank
execute if entity @s[tag=wl.d_pole] run return run function wl:dev/mined_pole
execute if entity @s[tag=wl.d_switch] run return run function wl:dev/mined_switch
execute if entity @s[tag=wl.d_lamp] run return run function wl:dev/mined_lamp
execute if entity @s[tag=wl.d_spotlight] run return run function wl:dev/mined_spotlight
execute if entity @s[tag=wl.d_fence] run return run function wl:dev/mined_fence
