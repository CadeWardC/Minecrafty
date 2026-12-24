scoreboard players remove @s wl.age 1
execute if score @s wl.age matches ..0 run return run kill @s
execute if block ~ ~-1 ~ #wl:walk_through run tp @s ~ ~-1 ~
execute align y run particle minecraft:item_slime ~ ~.1 ~ 1 .05 1 0 30
playsound minecraft:block.lava.extinguish hostile @a ~ ~ ~ .15 1.6
execute positioned ~ ~-1 ~ as @a[distance=..2.6,gamemode=!creative,gamemode=!spectator,tag=!wl.safe] run damage @s 2 wl:acid
