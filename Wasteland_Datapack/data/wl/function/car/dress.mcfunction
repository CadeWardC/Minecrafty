data modify storage wl:car u set value [0b,0b,0b,0b]
execute if entity @s[tag=wl.u_spiked_ram] run data modify storage wl:car u[0] set value 1b
execute if entity @s[tag=wl.u_armor_plates] run data modify storage wl:car u[1] set value 1b
execute if entity @s[tag=wl.u_nitro] run data modify storage wl:car u[2] set value 1b
execute if entity @s[tag=wl.u_roof_gun] run data modify storage wl:car u[3] set value 1b
data modify entity @e[tag=wl.me,tag=wl.body,distance=..12,limit=1] item.components."minecraft:custom_model_data" set value {flags:[0b,0b,0b,0b]}
data modify entity @e[tag=wl.me,tag=wl.body,distance=..12,limit=1] item.components."minecraft:custom_model_data".flags set from storage wl:car u
