scoreboard players operation #to wl.v = #look wl.v
scoreboard players operation #to wl.v -= @s wl.yaw
scoreboard players operation #to wl.v %= #3600 wl.v
execute if score #to wl.v matches 1800.. run scoreboard players operation #to wl.v -= #3600 wl.v
execute unless score #to wl.v matches -1000..1000 run scoreboard players set #to wl.v 0
execute if entity @s[tag=wl.plane] run function wl:car/calm
