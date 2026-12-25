execute if entity @s[tag=wl.on] run return run function wl:dev/strong
execute unless items block ~ ~ ~ container.* minecraft:music_disc_5[minecraft:custom_data~{wl:"ammo_pistol"}] run return 0
scoreboard players set #shot wl.v 0
execute positioned ~ ~.85 ~ as @e[type=#wl:hostile,tag=!wl.tread,distance=..16,sort=nearest,limit=6] facing entity @s eyes run function wl:dev/aim_turret
execute if score #shot wl.v matches 0 run return 0
scoreboard players set @s wl.pw 2
function wl:dev/take_round
execute as @e[type=minecraft:item_display,tag=wl.head,tag=!wl.shell,distance=..1.1,limit=1,sort=nearest] at @s run rotate @s facing entity @e[tag=wl.tgt,limit=1] eyes
execute positioned ~ ~.85 ~ facing entity @e[tag=wl.tgt,limit=1] eyes run particle minecraft:smoke ^ ^ ^1 .03 .03 .03 .01 3
playsound wl:turret block @a ~ ~ ~ 2
execute as @e[tag=wl.tgt,limit=1] at @s run particle minecraft:damage_indicator ~ ~1.2 ~ .1 .1 .1 .1 2
damage @e[tag=wl.tgt,limit=1] 4 wl:bullet
tag @e[tag=wl.tgt] remove wl.tgt
