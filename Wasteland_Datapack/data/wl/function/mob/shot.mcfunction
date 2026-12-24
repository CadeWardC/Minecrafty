scoreboard players remove @s wl.age 1
execute if score @s wl.age matches ..0 run return run kill @s
execute if entity @s[tag=wl.shot_spitter] run particle minecraft:item_slime ~ ~ ~ .1 .1 .1 0 2
execute unless block ^ ^ ^.45 #wl:bullet_pass positioned ^ ^ ^.45 run return run function wl:mob/shot_land
execute unless block ^ ^ ^.9 #wl:bullet_pass positioned ^ ^ ^.9 run return run function wl:mob/shot_land
execute positioned ~ ~-.9 ~ if entity @a[distance=..1.3,gamemode=!creative,gamemode=!spectator,tag=!wl.safe] positioned ~ ~.9 ~ run return run function wl:mob/shot_land
tp @s ^ ^ ^.9
