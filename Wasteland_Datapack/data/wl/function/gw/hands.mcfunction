# they come up from where the player stands
execute positioned ^0.600 ^-1.000 ^1.000 run summon minecraft:item_display ~ ~ ~ {Tags:["wl.gwx","wl.gw_r","wl.new"],item:{id:"minecraft:music_disc_5",count:1,components:{"minecraft:item_model":"wl:gun_arm_r"}},item_display:"fixed",teleport_duration:4,brightness:{sky:15,block:12},transformation:{left_rotation:[0.4288f,0.1869f,-0.0911f,0.8792f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[0.1f,0.1f,0.1f]}}
execute positioned ^-0.600 ^-1.000 ^1.000 run summon minecraft:item_display ~ ~ ~ {Tags:["wl.gwx","wl.gw_l","wl.new"],item:{id:"minecraft:music_disc_5",count:1,components:{"minecraft:item_model":"wl:gun_arm_l"}},item_display:"fixed",teleport_duration:4,brightness:{sky:15,block:12},transformation:{left_rotation:[0.4288f,-0.1869f,0.0911f,0.8792f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[0.1f,0.1f,0.1f]}}
scoreboard players operation @e[type=minecraft:item_display,tag=wl.new,distance=..4] wl.gid = #g wl.v
execute as @e[type=minecraft:item_display,tag=wl.new,distance=..4] positioned as @s run tp @s ~ ~ ~ ~ ~
tag @e[type=minecraft:item_display,tag=wl.new,distance=..4] remove wl.new
