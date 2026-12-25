scoreboard players set #blocked wl.v 0
execute if data entity @s active_effects[{id:"minecraft:slowness",amplifier:5b}] run return 0
execute store result score #yaw wl.v run data get entity @s Rotation[0]
scoreboard players operation #yaw wl.v -= #from wl.v
scoreboard players add #yaw wl.v 900
scoreboard players set #w wl.v 360
scoreboard players operation #yaw wl.v %= #w wl.v
# 0 = shot in the face, 180 = in the back
execute if score #yaw wl.v matches ..70 run scoreboard players set #blocked wl.v 1
execute if score #yaw wl.v matches 290.. run scoreboard players set #blocked wl.v 1
