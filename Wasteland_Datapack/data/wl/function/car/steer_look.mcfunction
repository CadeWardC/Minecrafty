scoreboard players operation #by wl.v = #look wl.v
scoreboard players operation #by wl.v -= @s wl.yaw
scoreboard players operation #by wl.v %= #3600 wl.v
execute if score #by wl.v matches 1800.. run scoreboard players operation #by wl.v -= #3600 wl.v
execute unless score #by wl.v matches -1000..1000 run return run scoreboard players set #by wl.v 0
execute if score #by wl.v > #rate wl.v run scoreboard players operation #by wl.v = #rate wl.v
scoreboard players operation #rate wl.v *= #-1 wl.v
execute if score #by wl.v < #rate wl.v run scoreboard players operation #by wl.v = #rate wl.v
