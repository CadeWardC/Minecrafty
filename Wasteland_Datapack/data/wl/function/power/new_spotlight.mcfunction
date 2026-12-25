tag @s add wl.m
scoreboard players add #next wl.v 1
scoreboard players operation @s wl.id = #next wl.v
scoreboard players operation @s wl.net = #next wl.v
scoreboard players set @s wl.tank 0
scoreboard players set @s wl.store 0
scoreboard players set #dirty wl.v 1
scoreboard players add #machines wl.v 1
summon minecraft:interaction ~ ~-.51 ~ {width:1.02f,height:1.02f,response:true,Tags:["wl.tap"]}
function wl:power/face_4
data modify entity @s brightness set value {sky:15,block:6}
scoreboard players set @s wl.mode 0
scoreboard players set @s wl.job 0
scoreboard players set @s wl.many 0
scoreboard players set @s wl.busy 0
scoreboard players set @s wl.hold 0
function wl:dev/look_spotlight
