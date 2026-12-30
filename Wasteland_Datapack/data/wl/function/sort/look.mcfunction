data modify entity @s item.components."minecraft:custom_model_data" set value {strings:["0","0","0","0"]}
execute if score @s wl.s0 matches 1 run data modify entity @s item.components."minecraft:custom_model_data".strings[0] set value "1"
execute if score @s wl.s0 matches 2 run data modify entity @s item.components."minecraft:custom_model_data".strings[0] set value "2"
execute if score @s wl.s1 matches 1 run data modify entity @s item.components."minecraft:custom_model_data".strings[1] set value "1"
execute if score @s wl.s1 matches 2 run data modify entity @s item.components."minecraft:custom_model_data".strings[1] set value "2"
execute if score @s wl.s2 matches 1 run data modify entity @s item.components."minecraft:custom_model_data".strings[2] set value "1"
execute if score @s wl.s2 matches 2 run data modify entity @s item.components."minecraft:custom_model_data".strings[2] set value "2"
execute if score @s wl.s3 matches 1 run data modify entity @s item.components."minecraft:custom_model_data".strings[3] set value "1"
execute if score @s wl.s3 matches 2 run data modify entity @s item.components."minecraft:custom_model_data".strings[3] set value "2"
function wl:sort/no_icons
scoreboard players set #c0 wl.v 0
scoreboard players set #c1 wl.v 0
scoreboard players set #c2 wl.v 0
scoreboard players set #c3 wl.v 0
execute if data entity @e[type=minecraft:marker,tag=wl.sf,distance=..0.1,limit=1] data.f[0] run function wl:sort/icon {i:0}
execute if data entity @e[type=minecraft:marker,tag=wl.sf,distance=..0.1,limit=1] data.f[1] run function wl:sort/icon {i:1}
execute if data entity @e[type=minecraft:marker,tag=wl.sf,distance=..0.1,limit=1] data.f[2] run function wl:sort/icon {i:2}
execute if data entity @e[type=minecraft:marker,tag=wl.sf,distance=..0.1,limit=1] data.f[3] run function wl:sort/icon {i:3}
execute if data entity @e[type=minecraft:marker,tag=wl.sf,distance=..0.1,limit=1] data.f[4] run function wl:sort/icon {i:4}
execute if data entity @e[type=minecraft:marker,tag=wl.sf,distance=..0.1,limit=1] data.f[5] run function wl:sort/icon {i:5}
execute if data entity @e[type=minecraft:marker,tag=wl.sf,distance=..0.1,limit=1] data.f[6] run function wl:sort/icon {i:6}
execute if data entity @e[type=minecraft:marker,tag=wl.sf,distance=..0.1,limit=1] data.f[7] run function wl:sort/icon {i:7}
execute if data entity @e[type=minecraft:marker,tag=wl.sf,distance=..0.1,limit=1] data.f[8] run function wl:sort/icon {i:8}
