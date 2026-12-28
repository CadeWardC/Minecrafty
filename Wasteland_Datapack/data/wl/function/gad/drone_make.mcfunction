summon minecraft:item_display ~ ~ ~ {Tags:["wl.gadget","wl.new","wl.eye"],teleport_duration:2,item:{id:"minecraft:music_disc_5",count:1,components:{"minecraft:item_model":"wl:drone_model"}},item_display:"none",transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[.8f,.8f,.8f]}}
tp @e[type=minecraft:item_display,tag=wl.new,distance=..1] ~ ~ ~ ~ 25
playsound minecraft:block.beacon.activate player @a ~ ~ ~ .5 2
