execute anchored eyes positioned ^ ^-.1 ^.4 run summon minecraft:item_display ~ ~ ~ {Tags:["wl.bomb","wl.b_pipe_bomb","wl.new"],teleport_duration:1,item:{id:"minecraft:music_disc_5",count:1,components:{"minecraft:item_model":"wl:pipe_bomb"}},transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[.55f,.55f,.55f]}}
execute anchored eyes positioned ^ ^-.1 ^.4 run tp @e[type=minecraft:item_display,tag=wl.new,distance=..4,limit=1] ~ ~ ~ ~ ~
scoreboard players set @e[type=minecraft:item_display,tag=wl.new,distance=..4,limit=1] wl.age 100
scoreboard players operation @e[type=minecraft:item_display,tag=wl.new,distance=..4,limit=1] wl.pid = @s wl.pid
tag @e[type=minecraft:item_display,tag=wl.new,distance=..4,limit=1] remove wl.new
