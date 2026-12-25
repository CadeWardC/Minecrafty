execute unless block ~ ~ ~ #wl:bullet_pass run return run function wl:gun/hit_block
execute positioned ~-.99 ~-.99 ~-.99 as @e[type=!minecraft:player,type=!#wl:bullet_ignore,tag=!wl.hit,dx=0,dy=0,dz=0] positioned ~.99 ~.99 ~.99 if entity @s[dx=0,dy=0,dz=0] run function wl:gun/hit_mob
execute if score #bodies wl.v matches ..0 run return 0
scoreboard players remove #left wl.v 1
scoreboard players operation #d wl.v = #left wl.v
scoreboard players operation #d wl.v %= #4 wl.v
execute if score #d wl.v matches 0 unless score #own wl.v matches 3.. run particle minecraft:crit ~ ~-.08 ~ 0 0 0 0 1
execute if score #own wl.v matches 3 run particle minecraft:flame ~ ~-.25 ~ .12 .12 .12 .015 2
execute if score #own wl.v matches 4 run particle minecraft:electric_spark ~ ~-.12 ~ 0 0 0 0 2
execute if score #left wl.v matches 1.. positioned ^ ^ ^.5 run function wl:gun/step
