execute unless block ^ ^ ^0.4 #wl:bullet_pass positioned ^ ^ ^0.0 run return run function wl:bomb/land_missile
execute unless block ^ ^ ^0.8 #wl:bullet_pass positioned ^ ^ ^0.4 run return run function wl:bomb/land_missile
execute unless block ^ ^ ^1.2 #wl:bullet_pass positioned ^ ^ ^0.8 run return run function wl:bomb/land_missile
execute unless block ^ ^ ^1.6 #wl:bullet_pass positioned ^ ^ ^1.2 run return run function wl:bomb/land_missile
execute unless block ^ ^ ^2.0 #wl:bullet_pass positioned ^ ^ ^1.6 run return run function wl:bomb/land_missile
execute unless block ^ ^ ^2.4 #wl:bullet_pass positioned ^ ^ ^2.0 run return run function wl:bomb/land_missile
execute positioned ^ ^ ^1.2 positioned ~ ~-.9 ~ if entity @e[type=#wl:hostile,tag=!wl.pet,distance=..1.2] positioned ~ ~.9 ~ run return run function wl:bomb/land_missile
execute positioned ^ ^ ^2.4 positioned ~ ~-.9 ~ if entity @e[type=#wl:hostile,tag=!wl.pet,distance=..1.2] positioned ~ ~.9 ~ run return run function wl:bomb/land_missile
execute store result score #p wl.v run data get entity @s Rotation[1]
execute if score #p wl.v matches ..87 run return run tp @s ^ ^ ^2.4 ~ ~0.1
tp @s ^ ^ ^2.4
