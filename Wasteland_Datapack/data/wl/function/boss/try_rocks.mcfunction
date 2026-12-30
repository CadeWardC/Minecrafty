scoreboard players set #sight wl.v 0
scoreboard players set #left wl.v 80
execute anchored eyes positioned ^ ^ ^ facing entity @a[tag=wl.prey,limit=1] eyes run function wl:mob/sight
execute if score #sight wl.v matches 0 run return 0
execute unless entity @a[tag=wl.prey,distance=5..30] run return 0
$scoreboard players set @s wl.pw $(wait)
execute store result score #h wl.v run data get entity @s Health
execute store result score #m wl.v run attribute @s minecraft:max_health get .5
execute if score #h wl.v < #m wl.v run scoreboard players remove @s wl.pw 2
playsound minecraft:entity.iron_golem.attack hostile @a ~ ~ ~ 2 .5
execute anchored eyes positioned ^ ^ ^ facing entity @a[tag=wl.prey,limit=1] eyes rotated ~-14 ~ run summon minecraft:item_display ~ ~ ~ {Tags:["wl.shot","wl.shot_tank","wl.new"],item:{id:"minecraft:cobblestone",count:1},teleport_duration:1,transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[1.5f,1.5f,1.5f]}}
execute anchored eyes positioned ^ ^ ^ facing entity @a[tag=wl.prey,limit=1] eyes rotated ~-14 ~ run rotate @e[type=minecraft:item_display,tag=wl.shot,tag=wl.new,distance=..1,limit=1] ~ ~
scoreboard players set @e[type=minecraft:item_display,tag=wl.new,distance=..8] wl.age 44
tag @e[type=minecraft:item_display,tag=wl.new,distance=..8] remove wl.new
execute anchored eyes positioned ^ ^ ^ facing entity @a[tag=wl.prey,limit=1] eyes rotated ~0 ~ run summon minecraft:item_display ~ ~ ~ {Tags:["wl.shot","wl.shot_tank","wl.new"],item:{id:"minecraft:cobblestone",count:1},teleport_duration:1,transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[1.5f,1.5f,1.5f]}}
execute anchored eyes positioned ^ ^ ^ facing entity @a[tag=wl.prey,limit=1] eyes rotated ~0 ~ run rotate @e[type=minecraft:item_display,tag=wl.shot,tag=wl.new,distance=..1,limit=1] ~ ~
scoreboard players set @e[type=minecraft:item_display,tag=wl.new,distance=..8] wl.age 44
tag @e[type=minecraft:item_display,tag=wl.new,distance=..8] remove wl.new
execute anchored eyes positioned ^ ^ ^ facing entity @a[tag=wl.prey,limit=1] eyes rotated ~14 ~ run summon minecraft:item_display ~ ~ ~ {Tags:["wl.shot","wl.shot_tank","wl.new"],item:{id:"minecraft:cobblestone",count:1},teleport_duration:1,transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[1.5f,1.5f,1.5f]}}
execute anchored eyes positioned ^ ^ ^ facing entity @a[tag=wl.prey,limit=1] eyes rotated ~14 ~ run rotate @e[type=minecraft:item_display,tag=wl.shot,tag=wl.new,distance=..1,limit=1] ~ ~
scoreboard players set @e[type=minecraft:item_display,tag=wl.new,distance=..8] wl.age 44
tag @e[type=minecraft:item_display,tag=wl.new,distance=..8] remove wl.new
