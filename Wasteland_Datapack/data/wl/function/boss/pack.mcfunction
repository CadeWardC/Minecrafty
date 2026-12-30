scoreboard players set @s wl.pack 0
playsound wl:horde hostile @a ~ ~ ~ 1 1.2
execute unless entity @a[distance=..40] run return 0
tag @p[distance=..40] add wl.prey
execute positioned ~2 ~.2 ~ run function wl:boss/runner
execute positioned ~-2 ~.2 ~ run function wl:boss/runner
execute positioned ~ ~.2 ~2 run function wl:boss/runner
tag @a[tag=wl.prey] remove wl.prey
