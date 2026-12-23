summon minecraft:item_display ~ ~ ~ {Tags:["wl.crack","wl.new"],item:{id:"minecraft:music_disc_5",count:1,components:{"minecraft:item_model":"wl:crack_0"}},item_display:"none"}
execute as @e[type=minecraft:item_display,tag=wl.new,distance=..0.4] run function wl:mob/crack_max
tag @e[type=minecraft:item_display,tag=wl.new,distance=..0.4] remove wl.new
