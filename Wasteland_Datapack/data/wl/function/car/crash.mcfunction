scoreboard players operation #a wl.v = @s wl.spd
execute if score #a wl.v matches ..-1 run scoreboard players operation #a wl.v *= #-1 wl.v
scoreboard players set @s wl.spd 0
scoreboard players set @s wl.hs 0
execute if score #a wl.v < #hurts wl.v run return 0
scoreboard players operation #a wl.v -= #free wl.v
scoreboard players operation #a wl.v /= #soft wl.v
scoreboard players set #m wl.v -10
scoreboard players operation #m wl.v *= #lv wl.v
scoreboard players add #m wl.v 1000
scoreboard players operation #a wl.v *= #m wl.v
scoreboard players operation #a wl.v /= #1000 wl.v
scoreboard players operation @s wl.hp -= #a wl.v
playsound wl:crash block @a ~ ~ ~ 1.5
particle minecraft:crit ~ ~1 ~ .8 .4 .8 .3 20
execute if entity @s[tag=wl.up] if score @s wl.hp matches ..0 run function wl:car/boom
