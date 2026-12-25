scoreboard players add #cars wl.v 1
scoreboard players operation #id wl.v = #cars wl.v
summon minecraft:pig ~ ~ ~ {Tags:["wl.car","wl.carpart","wl.new","wl.t_van","wl.awake"],Silent:1b,Invulnerable:1b,PersistenceRequired:1b,DeathLootTable:"minecraft:empty",active_effects:[{id:"minecraft:invisibility",amplifier:0,duration:-1,show_particles:0b}],attributes:[{id:"minecraft:max_health",base:40},{id:"minecraft:movement_speed",base:0},{id:"minecraft:step_height",base:1.1},{id:"minecraft:knockback_resistance",base:1},{id:"minecraft:jump_strength",base:0},{id:"minecraft:scale",base:2.2}]}
execute store result score @e[type=minecraft:pig,tag=wl.new,distance=..1,limit=1] wl.hp run data get entity @s data.hp
execute store result score @e[type=minecraft:pig,tag=wl.new,distance=..1,limit=1] wl.fuel run data get entity @s data.fuel
execute if data entity @s data.broken run tag @e[type=minecraft:pig,tag=wl.new,distance=..1] add wl.broken
scoreboard players set #yaw wl.v 0
execute store result score #yaw wl.v run data get entity @p[distance=..12] Rotation[0] 10
scoreboard players operation #yaw wl.v %= #3600 wl.v
scoreboard players operation @e[type=minecraft:pig,tag=wl.new,distance=..1] wl.yaw = #yaw wl.v
scoreboard players set @e[type=minecraft:pig,tag=wl.new,distance=..1] wl.spd 0
scoreboard players set @e[type=minecraft:pig,tag=wl.new,distance=..1] wl.far 0
scoreboard players set @e[type=minecraft:pig,tag=wl.new,distance=..1] wl.snd 0
scoreboard players set @e[type=minecraft:pig,tag=wl.new,distance=..1] wl.vy 0
scoreboard players set @e[type=minecraft:pig,tag=wl.new,distance=..1] wl.hs 0
scoreboard players set @e[type=minecraft:pig,tag=wl.new,distance=..1] wl.pit 0
scoreboard players set @e[type=minecraft:pig,tag=wl.new,distance=..1] wl.rol 0
summon minecraft:item_display ~ ~ ~ {Tags:["wl.carpart","wl.new","wl.body"],teleport_duration:2,item:{id:"minecraft:music_disc_5",count:1,components:{"minecraft:item_model":"wl:van"}},item_display:"none",transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,1.0f,0f],scale:[2f,2f,2f]}}
summon minecraft:interaction ~ ~ ~ {Tags:["wl.carpart","wl.new","wl.carbox"],width:2.4f,height:2.7f,response:true}
summon minecraft:item_display ~ ~ ~ {Tags:["wl.carpart","wl.new","wl.seat","wl.seat0"],teleport_duration:2}
summon minecraft:item_display ~ ~ ~ {Tags:["wl.carpart","wl.new","wl.seat","wl.seat1"],teleport_duration:2}
summon minecraft:item_display ~ ~ ~ {Tags:["wl.carpart","wl.new","wl.seat","wl.seat2"],teleport_duration:2}
summon minecraft:item_display ~ ~ ~ {Tags:["wl.carpart","wl.new","wl.seat","wl.seat3"],teleport_duration:2}
summon minecraft:item_display ~ ~ ~ {Tags:["wl.carpart","wl.new","wl.hold0"],teleport_duration:2}
summon minecraft:chest_minecart ~ ~ ~ {Tags:["wl.carpart","wl.new","wl.trunk","wl.trunk0"],NoGravity:1b,Invulnerable:1b,CustomName:"Trunk",DisplayState:{Name:"minecraft:barrier",id:"minecraft:barrier"},CustomDisplayTile:1b}
summon minecraft:item_display ~ ~ ~ {Tags:["wl.carpart","wl.new","wl.hold1"],teleport_duration:2}
summon minecraft:chest_minecart ~ ~ ~ {Tags:["wl.carpart","wl.new","wl.trunk","wl.trunk1"],NoGravity:1b,Invulnerable:1b,CustomName:"Trunk",DisplayState:{Name:"minecraft:barrier",id:"minecraft:barrier"},CustomDisplayTile:1b}
summon minecraft:item_display ~ ~ ~ {Tags:["wl.carpart","wl.new","wl.hold2"],teleport_duration:2}
summon minecraft:chest_minecart ~ ~ ~ {Tags:["wl.carpart","wl.new","wl.trunk","wl.trunk2"],NoGravity:1b,Invulnerable:1b,CustomName:"Trunk",DisplayState:{Name:"minecraft:barrier",id:"minecraft:barrier"},CustomDisplayTile:1b}
summon minecraft:item_display ~ ~ ~ {Tags:["wl.carpart","wl.new","wl.hold3"],teleport_duration:2}
summon minecraft:chest_minecart ~ ~ ~ {Tags:["wl.carpart","wl.new","wl.trunk","wl.trunk3"],NoGravity:1b,Invulnerable:1b,CustomName:"Trunk",DisplayState:{Name:"minecraft:barrier",id:"minecraft:barrier"},CustomDisplayTile:1b}
execute if data entity @s data.ups.spiked_ram run tag @e[type=minecraft:pig,tag=wl.new,distance=..1] add wl.u_spiked_ram
execute if data entity @s data.ups.armor_plates run tag @e[type=minecraft:pig,tag=wl.new,distance=..1] add wl.u_armor_plates
execute if data entity @s data.ups.nitro run tag @e[type=minecraft:pig,tag=wl.new,distance=..1] add wl.u_nitro
execute if data entity @s data.ups.roof_gun run tag @e[type=minecraft:pig,tag=wl.new,distance=..1] add wl.u_roof_gun
execute store result score @e[type=minecraft:pig,tag=wl.new,distance=..1,limit=1] wl.rounds run data get entity @s data.rounds
scoreboard players set @e[type=minecraft:pig,tag=wl.new,distance=..1] wl.nit 0
execute if data entity @s data.ups.roof_gun run summon minecraft:item_display ~ ~ ~ {Tags:["wl.carpart","wl.new","wl.roof"],teleport_duration:2,item:{id:"minecraft:music_disc_5",count:1,components:{"minecraft:item_model":"wl:van_gun"}},item_display:"none",transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,1.0f,0f],scale:[2f,2f,2f]}}
scoreboard players operation @e[tag=wl.new,distance=..3] wl.id = #id wl.v
team join wl.car @e[tag=wl.new,distance=..3]
tag @e[tag=wl.new,distance=..3] add wl.me
tag @e[tag=wl.new,distance=..3] remove wl.new
execute as @e[type=minecraft:pig,tag=wl.me,distance=..1,limit=1] at @s run function wl:car/dress
execute as @e[tag=wl.me,tag=wl.trunk0,distance=..3,limit=1] run ride @s mount @e[tag=wl.me,tag=wl.hold0,distance=..3,limit=1]
execute as @e[tag=wl.me,tag=wl.trunk1,distance=..3,limit=1] run ride @s mount @e[tag=wl.me,tag=wl.hold1,distance=..3,limit=1]
execute as @e[tag=wl.me,tag=wl.trunk2,distance=..3,limit=1] run ride @s mount @e[tag=wl.me,tag=wl.hold2,distance=..3,limit=1]
execute as @e[tag=wl.me,tag=wl.trunk3,distance=..3,limit=1] run ride @s mount @e[tag=wl.me,tag=wl.hold3,distance=..3,limit=1]
playsound minecraft:block.anvil.place block @a ~ ~ ~ .6 .8
tag @e[tag=wl.me,distance=..12] remove wl.me
