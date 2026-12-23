scoreboard players remove @s wl.age 1
execute if score @s wl.age matches ..0 run kill @s
execute if block ~ ~ ~ #wl:walk_through run kill @s
