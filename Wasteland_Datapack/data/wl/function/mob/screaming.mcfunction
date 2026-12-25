particle minecraft:sonic_boom ~ ~1.7 ~
execute if score @s wl.pw matches 1.. run return 0
tag @s remove wl.screaming
scoreboard players set @s wl.pw 80
execute as @e[type=#wl:diggers,tag=wl.z,tag=!wl.asleep,distance=..48] run scoreboard players set @s wl.chase 90
scoreboard players set #n wl.v 6
execute as @a[tag=wl.prey,limit=1] at @s run function wl:horde/call
