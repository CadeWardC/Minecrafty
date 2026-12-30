scoreboard players set #sight wl.v 0
scoreboard players set #left wl.v 80
execute anchored eyes positioned ^ ^ ^ facing entity @a[tag=wl.prey,limit=1] eyes run function wl:mob/sight
execute if score #sight wl.v matches 0 run return 0
execute unless entity @a[tag=wl.prey,distance=5..16] run return 0
$scoreboard players set @s wl.pw $(wait)
execute store result score #h wl.v run data get entity @s Health
execute store result score #m wl.v run attribute @s minecraft:max_health get .5
execute if score #h wl.v < #m wl.v run scoreboard players remove @s wl.pw 2
execute if entity @a[tag=wl.prey,tag=wl.roped] run return 0
tag @s add wl.swing
playsound minecraft:block.chain.place hostile @a ~ ~ ~ 2 .6
