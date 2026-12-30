execute store result score #near wl.v if entity @e[type=#wl:diggers,distance=..32]
execute if score #near wl.v matches 14.. run return 0
execute unless entity @a[tag=wl.prey,distance=0..30] run return 0
$scoreboard players set @s wl.pw $(wait)
execute store result score #h wl.v run data get entity @s Health
execute store result score #m wl.v run attribute @s minecraft:max_health get .5
execute if score #h wl.v < #m wl.v run scoreboard players remove @s wl.pw 2
playsound minecraft:entity.zombie_villager.converted hostile @a ~ ~ ~ 2 .6
particle minecraft:item_slime ~ ~1 ~ .8 .8 .8 .1 60
execute positioned ~1.6 ~.2 ~0 if block ~ ~ ~ #wl:walk_through run function wl:boss/birth
execute positioned ~-1.6 ~.2 ~0 if block ~ ~ ~ #wl:walk_through run function wl:boss/birth
execute positioned ~0 ~.2 ~1.6 if block ~ ~ ~ #wl:walk_through run function wl:boss/birth
execute positioned ~0 ~.2 ~-1.6 if block ~ ~ ~ #wl:walk_through run function wl:boss/birth
