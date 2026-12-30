scoreboard players operation @s wl.face = #aim wl.v
scoreboard players remove @s wl.face 1
execute if score @s wl.face matches 0 run rotate @s 0 0
execute if score @s wl.face matches 1 run rotate @s 90 0
execute if score @s wl.face matches 2 run rotate @s 180 0
execute if score @s wl.face matches 3 run rotate @s 270 0
