execute positioned ^ ^ ^-.46 run summon minecraft:item_display ~ ~ ~ {Tags:["wl.gwb","wl.new"],item:{id:"minecraft:music_disc_5",count:1,components:{"minecraft:item_model":"wl:gun_board"}},item_display:"none",transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[4f,2f,1f]}}
execute positioned ^-1.5 ^0.5 ^-0.41000000000000003 run summon minecraft:item_display ~ ~ ~ {Tags:["wl.gws","wl.gs_barrel","wl.new"],item_display:"fixed",transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[.56f,.56f,.56f]}}
execute positioned ^-0.5 ^0.5 ^-0.41000000000000003 run summon minecraft:item_display ~ ~ ~ {Tags:["wl.gws","wl.gs_bolt","wl.new"],item_display:"fixed",transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[.56f,.56f,.56f]}}
execute positioned ^0.5 ^0.5 ^-0.41000000000000003 run summon minecraft:item_display ~ ~ ~ {Tags:["wl.gws","wl.gs_receiver","wl.new"],item_display:"fixed",transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[.56f,.56f,.56f]}}
execute positioned ^-0.5 ^-0.5 ^-0.41000000000000003 run summon minecraft:item_display ~ ~ ~ {Tags:["wl.gws","wl.gs_magazine","wl.new"],item_display:"fixed",transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[.56f,.56f,.56f]}}
execute positioned ^0.5 ^-0.5 ^-0.41000000000000003 run summon minecraft:item_display ~ ~ ~ {Tags:["wl.gws","wl.gs_trigger","wl.new"],item_display:"fixed",transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[.56f,.56f,.56f]}}
execute positioned ^1.5 ^0.5 ^-0.41000000000000003 run summon minecraft:item_display ~ ~ ~ {Tags:["wl.gws","wl.gs_stock","wl.new"],item_display:"fixed",transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[.56f,.56f,.56f]}}
execute positioned ^-1.5 ^-0.5 ^-0.41000000000000003 run summon minecraft:item_display ~ ~ ~ {Tags:["wl.gws","wl.gs_extra","wl.new"],item_display:"fixed",transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[.56f,.56f,.56f]}}
execute positioned ^1.5 ^-0.5 ^-0.41000000000000003 run summon minecraft:item_display ~ ~ ~ {Tags:["wl.gws","wl.gs_result","wl.new"],item_display:"fixed",transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[.62f,.62f,.62f]}}
execute positioned ^-1.5 ^0.04999999999999999 ^-.3 run summon minecraft:interaction ~ ~ ~ {width:.9f,height:.9f,response:true,Tags:["wl.gwi","wl.gi_barrel","wl.new"]}
execute positioned ^-0.5 ^0.04999999999999999 ^-.3 run summon minecraft:interaction ~ ~ ~ {width:.9f,height:.9f,response:true,Tags:["wl.gwi","wl.gi_bolt","wl.new"]}
execute positioned ^0.5 ^0.04999999999999999 ^-.3 run summon minecraft:interaction ~ ~ ~ {width:.9f,height:.9f,response:true,Tags:["wl.gwi","wl.gi_receiver","wl.new"]}
execute positioned ^1.5 ^0.04999999999999999 ^-.3 run summon minecraft:interaction ~ ~ ~ {width:.9f,height:.9f,response:true,Tags:["wl.gwi","wl.gi_stock","wl.new"]}
execute positioned ^-1.5 ^-0.95 ^-.3 run summon minecraft:interaction ~ ~ ~ {width:.9f,height:.9f,response:true,Tags:["wl.gwi","wl.gi_extra","wl.new"]}
execute positioned ^-0.5 ^-0.95 ^-.3 run summon minecraft:interaction ~ ~ ~ {width:.9f,height:.9f,response:true,Tags:["wl.gwi","wl.gi_magazine","wl.new"]}
execute positioned ^0.5 ^-0.95 ^-.3 run summon minecraft:interaction ~ ~ ~ {width:.9f,height:.9f,response:true,Tags:["wl.gwi","wl.gi_trigger","wl.new"]}
execute positioned ^1.5 ^-0.95 ^-.3 run summon minecraft:interaction ~ ~ ~ {width:.9f,height:.9f,response:true,Tags:["wl.gwi","wl.gi_result","wl.new"]}
execute positioned ^ ^-.08 ^-.4 run summon minecraft:text_display ~ ~ ~ {Tags:["wl.gwt","wl.new"],line_width:480,background:0,transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[.3f,.3f,.3f]}}
tag @e[tag=wl.new,distance=..4] add wl.gw2
execute as @e[tag=wl.new,distance=..4] positioned as @s run tp @s ~ ~ ~ ~ ~
scoreboard players set @e[type=minecraft:item_display,tag=wl.gwb,tag=wl.new,distance=..1] wl.made -1
scoreboard players set @e[type=minecraft:item_display,tag=wl.gwb,tag=wl.new,distance=..1] wl.want -1
tag @e[tag=wl.new,distance=..4] remove wl.new
scoreboard players set #walls wl.v 1
title @p[distance=..12] actionbar {"text": "Put gun parts into the frames. The last frame has the list", "color": "yellow"}
playsound minecraft:block.anvil.place block @a ~ ~ ~ .5 1.4
