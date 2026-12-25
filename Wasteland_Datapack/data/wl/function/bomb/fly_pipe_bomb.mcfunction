execute unless block ^ ^ ^0.4 #wl:bullet_pass positioned ^ ^ ^0.0 run return run function wl:bomb/arm_pipe_bomb
execute unless block ^ ^ ^0.8 #wl:bullet_pass positioned ^ ^ ^0.4 run return run function wl:bomb/arm_pipe_bomb
execute unless block ^ ^ ^0.95 #wl:bullet_pass positioned ^ ^ ^0.55 run return run function wl:bomb/arm_pipe_bomb
execute positioned ^ ^ ^0.95 positioned ~ ~-.9 ~ if entity @e[type=#wl:hostile,tag=!wl.pet,distance=..1.2] positioned ~ ~.9 ~ run return run function wl:bomb/arm_pipe_bomb
execute store result score #p wl.v run data get entity @s Rotation[1]
execute if score #p wl.v matches ..85 run return run tp @s ^ ^ ^0.95 ~ ~2.6
tp @s ^ ^ ^0.95
