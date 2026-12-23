tag @s remove wl.up
scoreboard players operation #a wl.v = @s wl.vy
scoreboard players set @s wl.vy -80
execute unless score #a wl.v matches ..-300 if score @s wl.hp matches 1.. run return run playsound minecraft:entity.iron_golem.step block @a ~ ~ ~ 1 .6
scoreboard players operation #a wl.v *= #-1 wl.v
scoreboard players remove #a wl.v 200
scoreboard players operation #a wl.v /= #5 wl.v
scoreboard players set #m wl.v -10
scoreboard players operation #m wl.v *= #lv wl.v
scoreboard players add #m wl.v 1000
scoreboard players operation #a wl.v *= #m wl.v
scoreboard players operation #a wl.v /= #1000 wl.v
execute if score #a wl.v matches 1.. run scoreboard players operation @s wl.hp -= #a wl.v
playsound wl:crash block @a ~ ~ ~ 1.5
scoreboard players operation @s wl.spd /= #2 wl.v
execute if score @s wl.hp matches ..0 run function wl:car/boom
