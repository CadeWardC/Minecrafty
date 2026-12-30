execute positioned ^.3 ^.42 ^0.62 run summon minecraft:item_display ~ ~ ~ {Tags:["wl.gwx","wl.gwh","wl.new"],item:{id:"minecraft:music_disc_5",count:1,components:{"minecraft:item_model":"wl:gun_hammer"}},item_display:"fixed",teleport_duration:1,brightness:{sky:15,block:12},transformation:{left_rotation:[0f,0f,0.3007f,0.9537f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[0.7f,0.7f,0.7f]}}
execute as @e[type=minecraft:item_display,tag=wl.new,distance=..4] positioned as @s run tp @s ~ ~ ~ ~ ~
tag @e[type=minecraft:item_display,tag=wl.new,distance=..4] remove wl.new
