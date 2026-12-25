execute unless entity @a[distance=..80] run return run function wl:beast/gone
scoreboard players set #t wl.v 0
execute on target run scoreboard players set #t wl.v 1
execute if score #t wl.v matches 1 run return 0
damage @s 0.01 wl:nudge by @p[distance=..48,gamemode=!creative,gamemode=!spectator,tag=!wl.safe]
