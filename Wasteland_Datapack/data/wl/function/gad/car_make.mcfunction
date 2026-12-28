summon minecraft:pig ~ ~ ~ {Tags:["wl.gadget","wl.new"],Silent:1b,Invulnerable:1b,PersistenceRequired:1b,DeathLootTable:"minecraft:empty",active_effects:[{id:"minecraft:invisibility",amplifier:0,duration:-1,show_particles:0b}],attributes:[{id:"minecraft:scale",base:.45},{id:"minecraft:movement_speed",base:0},{id:"minecraft:step_height",base:1.1},{id:"minecraft:jump_strength",base:0},{id:"minecraft:knockback_resistance",base:1}]}
team join wl.car @e[type=minecraft:pig,tag=wl.new,distance=..1]
summon minecraft:item_display ~ ~0.45 ~ {Tags:["wl.gadget","wl.new","wl.eye"],teleport_duration:2,item:{id:"minecraft:music_disc_5",count:1,components:{"minecraft:item_model":"wl:rc_car_model"}},item_display:"none",transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,-0.05f,0f],scale:[.8f,.8f,.8f]}}
tp @e[type=minecraft:item_display,tag=wl.new,distance=..1] ~ ~0.45 ~ ~ 8
playsound minecraft:block.lever.click player @a ~ ~ ~ .8 1.6
