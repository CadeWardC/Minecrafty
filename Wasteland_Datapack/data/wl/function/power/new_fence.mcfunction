tag @s add wl.m
scoreboard players add #next wl.v 1
scoreboard players operation @s wl.id = #next wl.v
scoreboard players operation @s wl.net = #next wl.v
scoreboard players set @s wl.tank 0
scoreboard players set @s wl.store 0
scoreboard players set #dirty wl.v 1
scoreboard players add #machines wl.v 1
summon minecraft:interaction ~ ~-.51 ~ {width:1.02f,height:1.02f,response:true,Tags:["wl.tap"]}
function wl:power/face_2
execute positioned ~ ~-1 ~ as @e[type=minecraft:item_display,tag=wl.d_fence,distance=..0.4] run tag @s add wl.under
execute if entity @e[type=minecraft:item_display,tag=wl.under,distance=..2] run data modify entity @s Rotation set from entity @e[type=minecraft:item_display,tag=wl.under,distance=..2,limit=1] Rotation
tag @e[type=minecraft:item_display,tag=wl.under,distance=..2] remove wl.under
scoreboard players set @s wl.mode 0
scoreboard players set @s wl.job 0
scoreboard players set @s wl.many 0
scoreboard players set @s wl.busy 0
scoreboard players set @s wl.hold 0
function wl:dev/look_fence
