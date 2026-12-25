# benches from before 0.9 were a block that only opened a menu
data merge entity @s {width:0f,height:0f,response:false}
data remove entity @s interaction
data remove entity @s attack
execute if entity @s[tag=wl.b_workbench] run setblock ~ ~.5 ~ minecraft:crafting_table
execute if entity @s[tag=!wl.b] run setblock ~ ~.5 ~ minecraft:barrel[facing=up]{CustomName:[{"text": "\ue000\ue010\ue001", "font": "wl:bench", "color": "white"}, {"text": "Gunsmithing Bench", "font": "minecraft:default", "color": "white"}]}
execute if entity @s[tag=wl.b_attach_bench] run setblock ~ ~.5 ~ minecraft:barrel[facing=up]{CustomName:[{"text": "\ue000\ue014\ue001", "font": "wl:bench", "color": "white"}, {"text": "Attachment Bench", "font": "minecraft:default", "color": "white"}]}
execute if entity @s[tag=wl.b_garage_bench] run setblock ~ ~.5 ~ minecraft:barrel[facing=up]{CustomName:[{"text": "\ue000\ue011\ue001", "font": "wl:bench", "color": "white"}, {"text": "Garage Bench", "font": "minecraft:default", "color": "white"}]}
execute if entity @s[tag=wl.b_air_bench] run setblock ~ ~.5 ~ minecraft:barrel[facing=up]{CustomName:[{"text": "\ue000\ue012\ue001", "font": "wl:bench", "color": "white"}, {"text": "Aircraft Bench", "font": "minecraft:default", "color": "white"}]}
execute if entity @s[tag=wl.b_elec_bench] run setblock ~ ~.5 ~ minecraft:barrel[facing=up]{CustomName:[{"text": "\ue000\ue013\ue001", "font": "wl:bench", "color": "white"}, {"text": "Electrical Bench", "font": "minecraft:default", "color": "white"}]}
