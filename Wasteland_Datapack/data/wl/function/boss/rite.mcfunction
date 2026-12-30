execute as @e[type=minecraft:marker,tag=wl.rite] at @s run function wl:boss/riting
execute if entity @e[type=minecraft:marker,tag=wl.rite] run schedule function wl:boss/rite 2t replace
