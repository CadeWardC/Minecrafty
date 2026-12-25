tag @s add wl.m
scoreboard players add #next wl.v 1
scoreboard players operation @s wl.id = #next wl.v
scoreboard players operation @s wl.net = #next wl.v
scoreboard players set @s wl.tank 0
scoreboard players set @s wl.store 0
scoreboard players set #dirty wl.v 1
scoreboard players add #machines wl.v 1
summon minecraft:interaction ~ ~-.51 ~ {width:1.02f,height:1.75f,response:true,Tags:["wl.tap"]}
function wl:power/face_2
scoreboard players set @s wl.mode 0
scoreboard players set @s wl.job 0
scoreboard players set @s wl.many 0
scoreboard players set @s wl.busy 0
scoreboard players set @s wl.hold 0
execute store result score @s wl.tank run random value 2..5
scoreboard players set #k wl.v 600
scoreboard players operation @s wl.tank *= #k wl.v
execute if block ~ ~ ~1 minecraft:polished_andesite run rotate @s 180 0
execute if block ~ ~ ~-1 minecraft:polished_andesite run rotate @s 0 0
execute if block ~1 ~ ~ minecraft:polished_andesite run rotate @s 90 0
execute if block ~-1 ~ ~ minecraft:polished_andesite run rotate @s 270 0
function wl:dev/look_gas_pump
