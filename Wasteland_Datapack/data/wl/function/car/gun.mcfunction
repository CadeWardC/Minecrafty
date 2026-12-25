scoreboard players set #shot wl.v 0
execute if score #in wl.v matches 1.. if score @s wl.hp matches 1.. if score @s wl.rounds matches 1.. at @e[tag=wl.me,tag=wl.roof,distance=..12,limit=1] positioned ~ ~.35 ~ as @e[type=#wl:hostile,tag=!wl.pet,tag=!wl.tread,distance=..24,sort=nearest,limit=6] facing entity @s eyes run function wl:car/gun_aim
execute if score #shot wl.v matches 0 run return run tag @e[tag=wl.me,tag=wl.roof,distance=..12] remove wl.aimed
scoreboard players remove @s wl.rounds 1
tag @e[tag=wl.me,tag=wl.roof,distance=..12] add wl.aimed
execute as @e[tag=wl.me,tag=wl.roof,distance=..12,limit=1] at @s run rotate @s facing entity @e[tag=wl.tgt,limit=1] eyes
playsound wl:turret block @a ~ ~ ~ 2
execute as @e[tag=wl.tgt,limit=1] at @s run particle minecraft:damage_indicator ~ ~1.2 ~ .1 .1 .1 .1 2
damage @e[tag=wl.tgt,limit=1] 8 wl:bullet
tag @e[tag=wl.tgt] remove wl.tgt
