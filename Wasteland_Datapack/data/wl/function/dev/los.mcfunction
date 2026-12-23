execute unless block ~ ~ ~ #wl:bullet_pass run return 0
execute positioned ~-.99 ~-.99 ~-.99 if entity @s[dx=0,dy=0,dz=0] positioned ~.99 ~.99 ~.99 if entity @s[dx=0,dy=0,dz=0] run return run function wl:dev/found
scoreboard players remove #left wl.v 1
execute if score #left wl.v matches 1.. positioned ^ ^ ^.5 run function wl:dev/los
