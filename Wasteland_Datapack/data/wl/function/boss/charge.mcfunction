execute if score @s wl.mt matches 16.. run particle minecraft:dust{color:[1,.1,.1],scale:2} ~ ~2.4 ~ .5 .5 .5 0 4
execute if score @s wl.mt matches 16.. facing entity @p[distance=..30,gamemode=!creative,gamemode=!spectator,tag=!wl.safe] feet run return run rotate @s ~ 0
particle minecraft:campfire_cosy_smoke ~ ~.2 ~ .3 .1 .3 .02 3
execute store result score #grief wl.v run gamerule mob_griefing
execute if score #grief wl.v matches 1 run function wl:boss/plough
execute rotated ~ 0 if block ^ ^ ^1.4 #wl:walk_through if block ^ ^1 ^1.4 #wl:walk_through run tp @s ^ ^ ^0.75
execute rotated ~ 0 unless block ^ ^ ^1.4 #wl:walk_through if block ^ ^1 ^1.4 #wl:walk_through if block ^ ^2 ^1.4 #wl:walk_through run tp @s ^ ^1.02 ^0.75
execute store result storage wl:boss d.n double 0.110 run scoreboard players get @s wl.max
execute at @s as @a[distance=..2.3,tag=!wl.rammed,gamemode=!creative,gamemode=!spectator,tag=!wl.safe] run function wl:boss/rammed
