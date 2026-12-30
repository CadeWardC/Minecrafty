scoreboard players set #ride wl.v 0
execute on vehicle run scoreboard players set #ride wl.v 1
execute if score #ride wl.v matches 0 run return run kill @s
execute on vehicle unless data entity @s {DeathTime:0s} run scoreboard players set #ride wl.v 2
execute if score #ride wl.v matches 2 run return run function wl:boss/died
execute if score #foe wl.v matches 6 on vehicle at @s run function wl:boss/second
execute if score #foe wl.v matches 16 on vehicle at @s run function wl:boss/show
