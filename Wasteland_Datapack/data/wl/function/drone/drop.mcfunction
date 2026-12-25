scoreboard players set @s wl.gw 20
execute unless score @s wl.gm matches 1 unless items entity @s container.* minecraft:music_disc_5[minecraft:custom_data~{wl:"grenade"}] run return run title @s actionbar {"text": "No grenades in your bag", "color": "red"}
execute unless score @s wl.gm matches 1 run clear @s minecraft:music_disc_5[minecraft:custom_data~{wl:"grenade"}] 1
execute at @e[type=minecraft:item_display,tag=wl.my,limit=1] positioned ~ ~-.5 ~ run summon minecraft:item_display ~ ~ ~ {Tags:["wl.bomb","wl.b_grenade","wl.gnew"],teleport_duration:1,item:{id:"minecraft:music_disc_5",count:1,components:{"minecraft:item_model":"wl:grenade"}},transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[.4f,.4f,.4f]}}
execute as @e[type=minecraft:item_display,tag=wl.gnew] at @s run tp @s ~ ~ ~ ~ 88
scoreboard players set @e[type=minecraft:item_display,tag=wl.gnew] wl.age 100
scoreboard players operation @e[type=minecraft:item_display,tag=wl.gnew] wl.pid = @s wl.pid
tag @e[type=minecraft:item_display,tag=wl.gnew] remove wl.gnew
execute at @e[type=minecraft:item_display,tag=wl.my,limit=1] run playsound minecraft:entity.snowball.throw player @a ~ ~ ~ .8 .6
