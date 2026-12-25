execute if score #hunter wl.v matches 3 run return run function wl:hunter/fall
execute unless entity @e[type=minecraft:ravager,tag=wl.hunter,distance=..16,limit=1] run return run function wl:hunter/down
scoreboard players remove #h_sound wl.v 1
execute if score #h_sound wl.v matches ..0 run playsound wl:heli hostile @a ~ ~ ~ 4 .85
execute if score #h_sound wl.v matches ..0 run scoreboard players set #h_sound wl.v 14
execute if score #h_smoke wl.v matches 1 run particle minecraft:campfire_cosy_smoke ~ ~1.6 ~ .3 .1 .3 .01 1 force
execute if score #hunter wl.v matches 2 run return run function wl:hunter/climb
execute unless entity @e[type=minecraft:player,tag=wl.hprey,gamemode=!creative,gamemode=!spectator,tag=!wl.safe,distance=..90] unless entity @e[type=minecraft:player,tag=wl.hprey,tag=wl.htest,tag=!wl.safe,gamemode=creative,distance=..90] run function wl:hunter/switch
execute if score #hunter wl.v matches 2 run return 0
execute facing entity @e[type=minecraft:player,tag=wl.hprey,limit=1] feet rotated ~ 0 run function wl:hunter/move
scoreboard players remove #h_wait wl.v 1
execute if score #h_wait wl.v matches ..0 at @s positioned ~ ~.6 ~ run function wl:hunter/aim
