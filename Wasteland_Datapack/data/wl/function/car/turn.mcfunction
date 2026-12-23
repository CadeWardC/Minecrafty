execute if score #turn wl.v matches 0 if score #driver wl.v matches 1 run function wl:car/steer_look
execute unless score #turn wl.v matches 0 run function wl:car/turn_keys
scoreboard players operation @s wl.yaw += #by wl.v
scoreboard players operation @s wl.yaw %= #3600 wl.v
