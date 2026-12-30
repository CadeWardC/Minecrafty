execute unless entity @a[tag=wl.prey,distance=4..22] run return 0
$scoreboard players set @s wl.pw $(wait)
execute store result score #h wl.v run data get entity @s Health
execute store result score #m wl.v run attribute @s minecraft:max_health get .5
execute if score #h wl.v < #m wl.v run scoreboard players remove @s wl.pw 2
attribute @s minecraft:movement_speed modifier remove wl:busy
attribute @s minecraft:movement_speed modifier add wl:busy -1 add_multiplied_total
tag @s add wl.busy
tag @s add wl.m_charge
scoreboard players set @s wl.mt 26
playsound wl:roar hostile @a ~ ~ ~ 3 1.1
rotate @s facing entity @a[tag=wl.prey,limit=1] feet
