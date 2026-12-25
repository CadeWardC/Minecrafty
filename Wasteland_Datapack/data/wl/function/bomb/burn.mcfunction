scoreboard players remove @s wl.age 1
execute if score @s wl.age matches ..0 run return run kill @s
execute if block ~ ~-1 ~ #wl:walk_through run tp @s ~ ~-1 ~
execute align y run particle minecraft:flame ~ ~.2 ~ 1.2 .1 1.2 .02 40
execute align y run particle minecraft:smoke ~ ~.8 ~ 1.2 .3 1.2 .01 12
playsound minecraft:block.fire.ambient player @a ~ ~ ~ 1 1
scoreboard players operation #pid wl.v = @s wl.pid
execute as @a if score @s wl.pid = #pid wl.v run tag @s add wl.shooter
execute positioned ~ ~-.5 ~ as @e[type=#wl:hostile,tag=!wl.pet,distance=..2.8] run function wl:bomb/scorch
execute positioned ~ ~-.5 ~ as @a[distance=..2.8,gamemode=!creative,gamemode=!spectator,tag=!wl.safe] run damage @s 2 minecraft:on_fire
tag @a[tag=wl.shooter] remove wl.shooter
