execute if score @s wl.pw matches 1.. run return 0
execute unless entity @a[tag=wl.prey,distance=7..24] run return 0
scoreboard players set #sight wl.v 0
scoreboard players set #left wl.v 48
execute anchored eyes positioned ^ ^ ^ facing entity @a[tag=wl.prey,limit=1] eyes run function wl:mob/sight
execute if score #sight wl.v matches 0 run return 0
scoreboard players set @s wl.pw 14
playsound minecraft:entity.iron_golem.attack hostile @a ~ ~ ~ 1.5 .6
execute anchored eyes positioned ^ ^ ^ run summon minecraft:item_display ~ ~ ~ {Tags:["wl.shot","wl.shot_tank","wl.new"],item:{id:"minecraft:cobblestone",count:1},teleport_duration:1,transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[1.1f,1.1f,1.1f]}}
execute as @e[type=minecraft:item_display,tag=wl.new,distance=..4] at @s run rotate @s facing entity @a[tag=wl.prey,limit=1] eyes
scoreboard players set @e[type=minecraft:item_display,tag=wl.new,distance=..4] wl.age 40
tag @e[type=minecraft:item_display,tag=wl.new,distance=..4] remove wl.new
