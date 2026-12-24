# it lost sight of its player but still knows where they went
scoreboard players remove @s wl.chase 1
execute unless entity @a[distance=..60,gamemode=!creative,gamemode=!spectator,tag=!wl.safe] run return run scoreboard players set @s wl.chase 0
damage @s 0.01 wl:nudge by @p[gamemode=!creative,gamemode=!spectator,tag=!wl.safe]
