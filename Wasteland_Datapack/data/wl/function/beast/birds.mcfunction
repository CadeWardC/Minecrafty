execute store result score #bx wl.v run data get entity @s Pos[0]
execute store result score #by wl.v run data get entity @s Pos[1]
execute store result score #bz wl.v run data get entity @s Pos[2]
scoreboard players add #by wl.v 18
execute store result score #n wl.v run random value 2..4
execute store result storage wl:mob b.yaw int 1 run random value 0..359
function wl:beast/birds_at with storage wl:mob b
execute at @s run playsound minecraft:entity.phantom.ambient hostile @s ~ ~ ~ 1 .6
