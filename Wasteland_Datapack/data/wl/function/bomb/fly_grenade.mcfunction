execute unless block ^ ^ ^0.4 #wl:bullet_pass positioned ^ ^ ^0.0 run return run function wl:bomb/land_grenade
execute unless block ^ ^ ^0.8 #wl:bullet_pass positioned ^ ^ ^0.4 run return run function wl:bomb/land_grenade
execute unless block ^ ^ ^1.2 #wl:bullet_pass positioned ^ ^ ^0.8 run return run function wl:bomb/land_grenade
execute unless block ^ ^ ^1.6 #wl:bullet_pass positioned ^ ^ ^1.2 run return run function wl:bomb/land_grenade
execute unless block ^ ^ ^1.7 #wl:bullet_pass positioned ^ ^ ^1.3 run return run function wl:bomb/land_grenade
execute positioned ^ ^ ^0.85 positioned ~ ~-.9 ~ if entity @e[type=#wl:hostile,tag=!wl.pet,distance=..1.2] positioned ~ ~.9 ~ run return run function wl:bomb/land_grenade
execute positioned ^ ^ ^1.7 positioned ~ ~-.9 ~ if entity @e[type=#wl:hostile,tag=!wl.pet,distance=..1.2] positioned ~ ~.9 ~ run return run function wl:bomb/land_grenade
execute store result score #p wl.v run data get entity @s Rotation[1]
execute if score #p wl.v matches ..87 run return run tp @s ^ ^ ^1.7 ~ ~1
tp @s ^ ^ ^1.7
