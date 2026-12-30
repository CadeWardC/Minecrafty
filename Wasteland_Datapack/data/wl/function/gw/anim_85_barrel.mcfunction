execute positioned ^-1.5 ^0.5 ^0.05 positioned ^ ^ ^.07 run summon minecraft:item_display ~ ~ ~ {Tags:["wl.gwx","wl.gx_barrel","wl.new"],item:{id:"minecraft:music_disc_13",count:1,components:{"minecraft:item_name": {"text": "Gun Barrel"}, "minecraft:item_model": "wl:barrel", "minecraft:lore": [{"text": "Gun part", "color": "gray", "italic": false}], "minecraft:custom_data": {"wl": "barrel"}, "minecraft:max_stack_size": 64, "minecraft:rarity": "common", "!minecraft:jukebox_playable": {}}},item_display:"fixed",teleport_duration:4,brightness:{sky:15,block:12},transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[0.56f,0.56f,0.56f]}}
scoreboard players operation @e[type=minecraft:item_display,tag=wl.new,distance=..4] wl.gid = #g wl.v
execute as @e[type=minecraft:item_display,tag=wl.new,distance=..4] positioned as @s run tp @s ~ ~ ~ ~ ~
tag @e[type=minecraft:item_display,tag=wl.new,distance=..4] remove wl.new
execute positioned ^-1.5 ^0.5 ^0.05 as @e[type=minecraft:item_display,tag=wl.gs_barrel,distance=..0.3,limit=1] run data modify entity @s view_range set value 0f
playsound minecraft:entity.item_frame.remove_item block @a ~ ~ ~ .7 1.2
