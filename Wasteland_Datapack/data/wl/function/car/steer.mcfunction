scoreboard players operation #a wl.v = @s wl.spd
execute if score #a wl.v matches ..-1 run scoreboard players operation #a wl.v *= #-1 wl.v
scoreboard players operation #a wl.v /= #6 wl.v
execute if score #a wl.v < #rate wl.v run scoreboard players operation #rate wl.v = #a wl.v
scoreboard players set #by wl.v 0
execute unless score #turn wl.v matches 0 run function wl:car/steer_keys
execute if score #turn wl.v matches 0 unless score #gas wl.v matches 0 run function wl:car/steer_look
scoreboard players operation @s wl.yaw += #by wl.v
scoreboard players operation @s wl.yaw %= #3600 wl.v
