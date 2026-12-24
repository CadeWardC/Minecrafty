execute unless entity @s[tag=wl.on] run return 0
tag @s remove wl.on
execute if entity @s[tag=wl.d_lamp] at @s run setblock ~ ~ ~ minecraft:waxed_copper_bulb[lit=false]
execute if entity @s[tag=wl.d_lamp] run data modify entity @s brightness set value {sky:15,block:6}
execute if entity @s[tag=wl.d_spotlight] at @s run setblock ~ ~ ~ minecraft:waxed_copper_bulb[lit=false]
execute if entity @s[tag=wl.d_spotlight] run data modify entity @s brightness set value {sky:15,block:6}
execute if entity @s[tag=wl.d_generator] run function wl:dev/look_generator
execute if entity @s[tag=wl.d_solar] run function wl:dev/look_solar
execute if entity @s[tag=wl.d_bank] run function wl:dev/look_bank
execute if entity @s[tag=wl.d_pole] run function wl:dev/look_pole
execute if entity @s[tag=wl.d_switch] run function wl:dev/look_switch
execute if entity @s[tag=wl.d_lamp] run function wl:dev/look_lamp
execute if entity @s[tag=wl.d_spotlight] run function wl:dev/look_spotlight
execute if entity @s[tag=wl.d_fence] run function wl:dev/look_fence
