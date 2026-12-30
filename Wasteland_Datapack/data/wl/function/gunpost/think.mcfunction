execute unless entity @a[distance=..28,gamemode=!creative,gamemode=!spectator,tag=!wl.safe] run return 0
tag @p[distance=..28,gamemode=!creative,gamemode=!spectator,tag=!wl.safe] add wl.prey
scoreboard players set #sight wl.v 0
scoreboard players set #left wl.v 60
execute positioned ~ ~1.1 ~ facing entity @a[tag=wl.prey,limit=1] eyes run function wl:mob/sight
execute if score #sight wl.v matches 1 positioned ~ ~1 ~ facing entity @a[tag=wl.prey,limit=1] eyes run function wl:gunpost/shoot
tag @a[tag=wl.prey] remove wl.prey
