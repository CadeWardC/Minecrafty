execute store result score #time wl.v run time query minecraft:day
scoreboard players operation #time wl.v %= #24000 wl.v
scoreboard players set #part wl.v 0
execute if score #time wl.v matches 12000..12999 run scoreboard players set #part wl.v 1
execute if score #time wl.v matches 13000..22999 run scoreboard players set #part wl.v 2
scoreboard players set #night wl.v 0
execute if score #part wl.v matches 2 run scoreboard players set #night wl.v 1
execute unless score #part wl.v = #said wl.v run function wl:night/change
scoreboard players set #sly wl.v 0
execute if entity @a[scores={wl.stealth=1..}] run scoreboard players set #sly wl.v 1
execute if entity @a[tag=wl.hush] run scoreboard players set #sly wl.v 1
execute if score #sly wl.v matches 1 as @e[type=#wl:diggers,tag=wl.z,tag=!wl.horde,tag=!wl.asleep] at @s run function wl:mob/notice
execute if score #sly wl.v matches 0 as @e[type=#wl:diggers,tag=wl.z,scores={wl.quiet=1..}] at @s run function wl:mob/notice
execute if score #night wl.v matches 1 as @e[type=#wl:diggers,tag=wl.z,tag=!wl.night,tag=!wl.asleep] run function wl:night/on
execute if score #night wl.v matches 0 as @e[type=#wl:diggers,tag=wl.night] run function wl:night/off
