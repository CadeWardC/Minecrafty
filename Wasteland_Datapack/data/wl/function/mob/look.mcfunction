scoreboard players set #sight wl.v 0
scoreboard players set #left wl.v 120
execute anchored eyes positioned ^ ^ ^ facing entity @a[tag=wl.prey,limit=1] eyes run function wl:mob/sight
execute if score #sight wl.v matches 1 run scoreboard players set @s wl.chase 90
