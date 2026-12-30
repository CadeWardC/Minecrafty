scoreboard players remove @s[scores={wl.pw=1..}] wl.pw 1
scoreboard players set #seen wl.v 0
execute on target if entity @s[type=minecraft:player,gamemode=!creative,gamemode=!spectator,tag=!wl.safe] run function wl:mob/prey
execute if score #seen wl.v matches 0 run return run execute unless entity @s[tag=wl.sentry] run attribute @s minecraft:movement_speed base set 0.25
scoreboard players set #sight wl.v 0
scoreboard players set #left wl.v 66
execute anchored eyes positioned ^ ^ ^ facing entity @a[tag=wl.prey,limit=1] eyes run function wl:mob/sight
# it stops at a distance and shoots from there
execute unless entity @s[tag=wl.sentry] run attribute @s minecraft:movement_speed base set 0.25
execute if score #sight wl.v matches 1 if entity @a[tag=wl.prey,distance=..13] run attribute @s minecraft:movement_speed base set 0
execute if score #sight wl.v matches 1 unless score @s wl.pw matches 1.. if entity @a[tag=wl.prey,distance=..30] anchored eyes positioned ^ ^ ^ facing entity @a[tag=wl.prey,limit=1] eyes run function wl:raider/shoot_warlord
tag @a[tag=wl.prey] remove wl.prey
