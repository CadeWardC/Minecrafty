# the lowest of a few places, so it lands in the street and not on a skyscraper
kill @e[type=minecraft:marker,tag=wl.drop]
scoreboard players set #low wl.v 9999
execute positioned ~0 ~ ~0 positioned over motion_blocking_no_leaves run summon minecraft:marker ~ ~ ~ {Tags:["wl.dspot"]}
execute positioned ~9 ~ ~0 positioned over motion_blocking_no_leaves run summon minecraft:marker ~ ~ ~ {Tags:["wl.dspot"]}
execute positioned ~-9 ~ ~0 positioned over motion_blocking_no_leaves run summon minecraft:marker ~ ~ ~ {Tags:["wl.dspot"]}
execute positioned ~0 ~ ~9 positioned over motion_blocking_no_leaves run summon minecraft:marker ~ ~ ~ {Tags:["wl.dspot"]}
execute positioned ~0 ~ ~-9 positioned over motion_blocking_no_leaves run summon minecraft:marker ~ ~ ~ {Tags:["wl.dspot"]}
execute positioned ~7 ~ ~7 positioned over motion_blocking_no_leaves run summon minecraft:marker ~ ~ ~ {Tags:["wl.dspot"]}
execute positioned ~-7 ~ ~-7 positioned over motion_blocking_no_leaves run summon minecraft:marker ~ ~ ~ {Tags:["wl.dspot"]}
execute positioned ~7 ~ ~-7 positioned over motion_blocking_no_leaves run summon minecraft:marker ~ ~ ~ {Tags:["wl.dspot"]}
execute positioned ~-7 ~ ~7 positioned over motion_blocking_no_leaves run summon minecraft:marker ~ ~ ~ {Tags:["wl.dspot"]}
execute as @e[type=minecraft:marker,tag=wl.dspot] store result score @s wl.y run data get entity @s Pos[1]
execute as @e[type=minecraft:marker,tag=wl.dspot] run scoreboard players operation #low wl.v < @s wl.y
execute as @e[type=minecraft:marker,tag=wl.dspot] if score @s wl.y = #low wl.v run tag @s add wl.dlow
tag @e[type=minecraft:marker,tag=wl.dlow,limit=1] add wl.drop
tag @e[type=minecraft:marker,tag=wl.drop] remove wl.dspot
kill @e[type=minecraft:marker,tag=wl.dspot]
# not on top of a safe zone: then another one comes soon
execute at @e[type=minecraft:marker,tag=wl.drop] if entity @e[type=minecraft:marker,tag=wl.haven,distance=..60] run scoreboard players set #drop_t wl.v 15
execute at @e[type=minecraft:marker,tag=wl.drop] if entity @e[type=minecraft:marker,tag=wl.haven,distance=..60] run return run function wl:drop/clear
scoreboard players set #drop wl.v 2
execute store result score #drop_x wl.v run data get entity @e[type=minecraft:marker,tag=wl.drop,limit=1] Pos[0]
execute store result score #drop_z wl.v run data get entity @e[type=minecraft:marker,tag=wl.drop,limit=1] Pos[2]
execute at @e[type=minecraft:marker,tag=wl.drop] run function wl:drop/open
