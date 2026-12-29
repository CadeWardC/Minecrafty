scoreboard players set #ok wl.v 1
summon minecraft:item_display ~ ~ ~ {Tags:["wl.crashed","wl.new"],view_range:4f,brightness:{sky:12,block:3},item:{id:"minecraft:music_disc_5",count:1,components:{"minecraft:item_model":"wl:crash_cargo"}},item_display:"none",transformation:{left_rotation:[0.0609f,0.0048f,-0.0783f,0.9951f],right_rotation:[0f,0f,0f,1f],translation:[0f,2.00f,0f],scale:[4.6f,4.6f,4.6f]}}
tp @e[type=minecraft:item_display,tag=wl.new,distance=..1] ~ ~ ~ ~ 0
tag @e[type=minecraft:item_display,tag=wl.new,distance=..1] remove wl.new
particle minecraft:explosion_emitter ~ ~1 ~ 0 0 0 0 1 force
playsound wl:boom ambient @a ~ ~ ~ 4 .8
