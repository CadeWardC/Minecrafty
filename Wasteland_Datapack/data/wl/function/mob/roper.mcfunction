execute if entity @s[tag=wl.roping] run return 0
execute if entity @s[tag=wl.swing] run return run function wl:rope/throw
execute if score @s wl.pw matches 1.. run return 0
execute unless entity @a[tag=wl.prey,tag=!wl.roped,distance=4..16] run return 0
scoreboard players set #sight wl.v 0
execute as @a[tag=wl.prey,limit=1] on vehicle run scoreboard players set #sight wl.v 2
execute if score #sight wl.v matches 2 run return 0
scoreboard players set #left wl.v 32
execute anchored eyes positioned ^ ^ ^ facing entity @a[tag=wl.prey,limit=1] eyes run function wl:mob/sight
execute if score #sight wl.v matches 0 run return 0
# half a second to get behind something
tag @s add wl.swing
playsound minecraft:entity.fishing_bobber.throw hostile @a ~ ~ ~ 1.5 .5
particle minecraft:sweep_attack ~ ~2.2 ~ .2 0 .2 0 2
