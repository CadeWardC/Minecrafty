# fuel and wear
scoreboard players set #m wl.v -8
scoreboard players operation #m wl.v *= #lv wl.v
scoreboard players add #m wl.v 1000
scoreboard players operation #b wl.v *= #m wl.v
scoreboard players operation #b wl.v /= #1000 wl.v
execute if score #nitro wl.v matches 1 run scoreboard players operation #b wl.v *= #3 wl.v
execute unless score #gas wl.v matches 0 run scoreboard players operation @s wl.fuel -= #b wl.v
execute if score #driver wl.v matches 1 run scoreboard players operation @s wl.trip += #a wl.v
execute if score @s wl.trip matches 20000.. run function wl:car/trip
execute if score @s wl.fuel matches ..-1 run scoreboard players set @s wl.fuel 0
scoreboard players operation @s wl.far += #a wl.v
execute if score @s wl.far matches 100000.. run scoreboard players remove @s wl.hp 1
execute if score @s wl.far matches 100000.. run scoreboard players set @s wl.far 0
