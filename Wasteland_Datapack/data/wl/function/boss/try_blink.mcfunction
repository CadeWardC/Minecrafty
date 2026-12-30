execute unless entity @a[tag=wl.prey,distance=7..34] run return 0
$scoreboard players set @s wl.pw $(wait)
execute store result score #h wl.v run data get entity @s Health
execute store result score #m wl.v run attribute @s minecraft:max_health get .5
execute if score #h wl.v < #m wl.v run scoreboard players remove @s wl.pw 2
particle minecraft:reverse_portal ~ ~1 ~ .5 1 .5 .1 60
playsound minecraft:entity.enderman.teleport hostile @a ~ ~ ~ 2 .6
execute at @a[tag=wl.prey,limit=1] rotated ~ 0 positioned ^ ^.1 ^-2.6 if block ~ ~ ~ #wl:walk_through if block ~ ~1 ~ #wl:walk_through if block ~ ~2 ~ #wl:walk_through run tp @s ~ ~ ~
execute at @s run particle minecraft:reverse_portal ~ ~1 ~ .5 1 .5 .1 60
execute at @s run playsound minecraft:entity.enderman.teleport hostile @a ~ ~ ~ 2 .8
