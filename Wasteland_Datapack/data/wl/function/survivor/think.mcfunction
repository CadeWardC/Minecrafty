scoreboard players remove @s[scores={wl.pw=1..}] wl.pw 1
tag @e[tag=wl.aimed] remove wl.aimed
tag @e[type=#wl:hostile,tag=!wl.pet,tag=!wl.nap,distance=..16,limit=1,sort=nearest] add wl.aimed
execute unless entity @e[tag=wl.aimed,distance=..17] run return run execute if entity @a[distance=..7] run rotate @s facing entity @p eyes
scoreboard players set #sight wl.v 0
scoreboard players set #left wl.v 36
execute positioned ~ ~1.6 ~ facing entity @e[tag=wl.aimed,limit=1] eyes run function wl:survivor/sight
execute if score #sight wl.v matches 0 run return 0
rotate @s facing entity @e[tag=wl.aimed,limit=1] eyes
execute unless score @s wl.pw matches 1.. at @s positioned ~ ~1.5 ~ facing entity @e[tag=wl.aimed,limit=1] eyes run function wl:survivor/shoot
