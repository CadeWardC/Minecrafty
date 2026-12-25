scoreboard players remove @s wl.age 1
execute if entity @s[tag=wl.armed,tag=wl.b_pipe_bomb] run return run function wl:bomb/fuse_pipe_bomb
execute if score @s wl.age matches ..0 run return run kill @s
particle minecraft:smoke ~ ~ ~ 0 0 0 .01 1
execute if entity @s[tag=wl.b_pipe_bomb] run return run function wl:bomb/fly_pipe_bomb
execute if entity @s[tag=wl.b_molotov] run return run function wl:bomb/fly_molotov
execute if entity @s[tag=wl.b_grenade] run return run function wl:bomb/fly_grenade
execute if entity @s[tag=wl.b_missile] run return run function wl:bomb/fly_missile
