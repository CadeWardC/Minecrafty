scoreboard players operation @s wl.bt = #beat wl.v
execute if entity @s[type=minecraft:player] run return run function wl:belt/walk
execute align xyz positioned ~.5 ~.5 ~.5 store result score #d wl.v run scoreboard players get @e[type=minecraft:item_display,tag=wl.d_conveyor,distance=..0.1,limit=1] wl.face
data modify storage wl:belt m set value [0d,0d,0d]
execute if entity @s[type=minecraft:item] run function wl:belt/queue
execute unless entity @s[tag=wl.stuck] run function wl:belt/ahead
execute if score #d wl.v matches 0 run function wl:belt/mid_x
execute if score #d wl.v matches 2 run function wl:belt/mid_x
execute if score #d wl.v matches 1 run function wl:belt/mid_z
execute if score #d wl.v matches 3 run function wl:belt/mid_z
data modify entity @s Motion set from storage wl:belt m
