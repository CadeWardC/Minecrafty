scoreboard players operation @s wl.face = @e[type=minecraft:item_display,tag=wl.d_elevator,distance=..0.1,limit=1] wl.face
scoreboard players operation @s wl.mode = @e[type=minecraft:item_display,tag=wl.d_elevator,distance=..0.1,limit=1] wl.mode
execute if score @s wl.mode matches 1 run tag @s add wl.on
execute if score @s wl.face matches 0 run rotate @s 0 0
execute if score @s wl.face matches 1 run rotate @s 90 0
execute if score @s wl.face matches 2 run rotate @s 180 0
execute if score @s wl.face matches 3 run rotate @s 270 0
execute at @s run function wl:dev/look_elevator
