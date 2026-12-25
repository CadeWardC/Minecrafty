execute unless block ~ ~ ~ #wl:bullet_pass positioned ^ ^ ^-.4 run return run function wl:gun/dot_here
execute positioned ~ ~-.9 ~ if entity @e[type=#wl:hostile,tag=!wl.pet,distance=..0.9] positioned ~ ~.9 ~ run return run function wl:gun/dot_here
scoreboard players remove #left wl.v 1
execute if score #left wl.v matches 1.. positioned ^ ^ ^.5 run function wl:gun/dot
